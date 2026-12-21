"""Sync the profile's three newest checks from the Flygon Labs claims tracker."""
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
import re
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

FEED = "https://labs.flygonlc.com/feed.xml"
TRACKER = "https://labs.flygonlc.com/millennium"
README = Path(__file__).resolve().parents[2] / "README.md"
START, END = "<!-- claims:start -->", "<!-- claims:end -->"
MAX_SIZE = 4 * 1024 * 1024
MAX_CHECK = 260


def plain(text):
    # Keep feed text as plain text even if it contains Markdown or raw HTML.
    return re.sub(r"([\\\[\]<>*_\x60~&|@!])", r"\\\1", text)


def first_sentence(description):
    text = " ".join(re.split(r"\s+Sources?:\s", description, maxsplit=1)[0].split())
    # Split after a lowercase letter, digit or bracket, so initials like "J. S. Milne" stay whole.
    sentence = re.split(r"(?<=[a-z0-9)\]’”%])\.\s+(?=[A-Z0-9“])", text, maxsplit=1)[0].rstrip(".")
    if len(sentence) > MAX_CHECK:
        return sentence[:MAX_CHECK].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return sentence + "."


def recent_checks(data, now):
    if len(data) > MAX_SIZE or b"<!DOCTYPE" in data.upper():
        raise ValueError("Unexpected RSS payload")
    root = ET.fromstring(data)
    if root.tag != "rss" or root.findtext("channel/link") != TRACKER:
        raise ValueError("Unexpected feed")
    checks = {}
    for item in root.findall("channel/item"):
        claim = " ".join((item.findtext("title") or "").split()).partition(": ")[0]
        description = item.findtext("description") or ""
        url = item.findtext("link") or ""
        if not claim or not description.strip() or not re.fullmatch(
            r"https://labs\.flygonlc\.com/[a-z0-9/-]+#claim-[a-z0-9-]+", url
        ):
            raise ValueError("Invalid tracker entry")
        date = parsedate_to_datetime(item.findtext("pubDate") or "")
        # One line per claim, showing its newest check.
        if date <= now and (url not in checks or date > checks[url][0]):
            checks[url] = (date, claim, first_sentence(description))
    if not checks:
        raise ValueError("No published checks in the feed")
    lines = []
    for url, (date, claim, check) in sorted(checks.items(), key=lambda item: item[1][0], reverse=True)[:3]:
        # The tracker's pages show UTC dates, so match them.
        day = date.astimezone(timezone.utc).strftime("%b %d, %Y").replace(" 0", " ")
        lines.append(f"- {day} · [{plain(claim)}]({url}): {plain(check)}")
    return "\n".join(lines)


def render(original, checks):
    if original.count(START) != 1 or original.count(END) != 1 or original.index(START) > original.index(END):
        raise ValueError("Expected one marked claims section")
    before, after = original.split(START)[0], original.split(END)[1]
    return f"{before}{START}\n{checks}\n{END}{after}"


if __name__ == "__main__":
    request = Request(FEED, headers={
        "User-Agent": "AriBradshawProfile/1.0 (+https://github.com/aribradshaw/aribradshaw)",
        "Accept": "application/rss+xml, application/xml",
    })
    with urlopen(request, timeout=20) as response:
        if response.url != FEED:
            raise ValueError("Unexpected feed redirect")
        items = recent_checks(response.read(MAX_SIZE + 1), datetime.now(timezone.utc))
    original = README.read_text(encoding="utf-8")
    updated = render(original, items)
    if updated != original:
        README.write_text(updated, encoding="utf-8", newline="\n")
        print("Updated the latest claim checks.")
    else:
        print("The latest claim checks are current.")
