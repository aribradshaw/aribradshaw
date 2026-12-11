"""Sync the profile's three most recent public development notes."""
from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime
from pathlib import Path
import re
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

FEED = "https://aribradshaw.bio/devlog/feed.xml"
README = Path(__file__).resolve().parents[2] / "README.md"
START, END = "<!-- devlog:start -->", "<!-- devlog:end -->"
PHOENIX = timezone(timedelta(hours=-7))
MAX_SIZE = 4 * 1024 * 1024


def recent_posts(data, now):
    if len(data) > MAX_SIZE or b"<!DOCTYPE" in data.upper():
        raise ValueError("Unexpected RSS payload")
    root = ET.fromstring(data)
    if root.tag != "rss" or root.findtext("channel/link") != FEED.rsplit("/", 1)[0]:
        raise ValueError("Unexpected feed")
    posts = {}
    for item in root.findall("channel/item"):
        title = " ".join((item.findtext("title") or "").split())
        url = item.findtext("link") or ""
        if not title or not re.fullmatch(r"https://aribradshaw\.bio/devlog/[a-z0-9-]+", url):
            raise ValueError("Invalid public post")
        date = parsedate_to_datetime(item.findtext("pubDate") or "")
        if date <= now and (url not in posts or date > posts[url][0]):
            posts[url] = (date, title)
    if not posts:
        raise ValueError("No published posts in the feed")
    lines = []
    for url, (date, title) in sorted(posts.items(), key=lambda item: item[1][0], reverse=True)[:3]:
        # Keep titles as plain text even if they contain Markdown or raw HTML.
        title = re.sub(r"([\\\[\]<>*_\x60~&|@!])", r"\\\1", title)
        day = date.astimezone(PHOENIX).strftime("%b %d, %Y").replace(" 0", " ")
        lines.append(f"- {day} · [{title}]({url})")
    return "\n".join(lines)


def render(original, posts):
    if original.count(START) != 1 or original.count(END) != 1 or original.index(START) > original.index(END):
        raise ValueError("Expected one marked devlog section")
    before, after = original.split(START)[0], original.split(END)[1]
    return f"{before}{START}\n{posts}\n{END}{after}"


if __name__ == "__main__":
    request = Request(FEED, headers={
        "User-Agent": "AriBradshawProfile/1.0 (+https://github.com/aribradshaw/aribradshaw)",
        "Accept": "application/rss+xml, application/xml",
    })
    with urlopen(request, timeout=20) as response:
        if response.url != FEED:
            raise ValueError("Unexpected feed redirect")
        items = recent_posts(response.read(MAX_SIZE + 1), datetime.now(timezone.utc))
    original = README.read_text(encoding="utf-8")
    updated = render(original, items)
    if updated != original:
        README.write_text(updated, encoding="utf-8", newline="\n")
        print("Updated the public development notes.")
    else:
        print("The public development notes are current.")
