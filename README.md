# Ari Bradshaw

I’m a software engineer in Phoenix. At [Flygon Labs](https://labs.flygonlc.com/), I build open benchmarks that test what AI models can predict about human biology. I also track whether big AI claims in math and biology hold up to independent checks.

**[Compare AI models](https://labs.flygonlc.com/aging/bench#biotwinbench)** · **[Submit a method](https://github.com/Flygon-LC/open-aging-bench/blob/main/CONTRIBUTING.md)** · **[Check a claimed proof](https://labs.flygonlc.com/millennium)**

## Research

- **[Open Aging Bench](https://github.com/Flygon-LC/open-aging-bench)** scores methods on real lab data they’ve never seen. A submission is one Python file. Simple baselines still lead most tasks, so there’s room to beat them. [Results](https://labs.flygonlc.com/aging/bench#tasks) · [DOI](https://doi.org/10.5281/zenodo.25175890)
- **[BioTwinBench](https://github.com/Flygon-LC/biotwinbench)** tests AI models on human biology, from DNA copying to whole organs. An answer fails if it breaks a conservation law or overstates a health benefit. [Leaderboard](https://labs.flygonlc.com/aging/bench#biotwinbench)
- **[Senolytic selection model](https://github.com/Flygon-LC/senolytic-selection-model)** is a December 2026 preprint with Python code. It shows how repeated doses of drugs that clear worn-out cells can leave a harder-to-kill mix. Not peer reviewed.

### [Claims tracker](https://labs.flygonlc.com/millennium)

I track who has checked each claimed result and what’s still open. The [Lean files](https://labs.flygonlc.com/proofs) state problems such as the Riemann hypothesis precisely, so you can compare a proof with the original question. [RSS](https://labs.flygonlc.com/feed.xml)

<!-- claims:start -->
- Dec 20, 2026 · [Birch and Swinnerton-Dyer rank conjecture](https://labs.flygonlc.com/birch-swinnerton-dyer#claim-openai-bsd): Sutherland reports that all eight checks of the BSD rank proof passed.
- Dec 20, 2026 · [A second Lean proof of the extended Riemann hypothesis](https://labs.flygonlc.com/riemann#claim-alpoge-erh): Sutherland verifies that the same statement follows from Luke Sernau’s shorter version of the proofs.
- Dec 16, 2026 · [CellGemma predicts changes in gene expression](https://labs.flygonlc.com/aging/bench#claim-cellgemma): A pre-registered audit of 229 official held-out perturbations finds unfiltered predictions trail or barely beat a blind mean-shift prior; filtering genes by consensus across control cells recovers some directional signal.
<!-- claims:end -->

## [Flow](https://github.com/Flygon-LC/flow)

An open-source workspace for people and coding agents. Running agents sit at desks in a 3D office, and one that needs an answer walks over to you. Open a card on the whiteboard to delegate it.

<p><a href="https://github.com/Flygon-LC/flow/blob/main/docs/concepts/12-office.md">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="./assets/flow-office.png">
    <img src="./assets/flow-office.gif" width="100%" alt="Flow demo with a fictional team. Review a coding agent’s request at its desk, walk to the whiteboard, and open the launch copy card.">
  </picture>
</a></p>

Agents connect through the [MCP server](https://github.com/Flygon-LC/flow/blob/main/docs/mcp-cli.md) or [REST API](https://github.com/Flygon-LC/flow/blob/main/docs/api.md). **[Run it locally](https://github.com/Flygon-LC/flow#start-locally)** without an account, [sign in](https://flow.flygonlc.com/) or [self-host](https://github.com/Flygon-LC/flow/blob/main/docs/self-hosting.md).

## Open-source contributions

- **WaveSurfer:** recording time [no longer counts pauses](https://github.com/katspaugh/wavesurfer.js/pull/4352), and early seeks [now avoid a WebKit bug](https://github.com/katspaugh/wavesurfer.js/pull/4353).
- **Verovio:** playback timestamps [find the right page](https://github.com/rism-digital/verovio/pull/4434) of a multi-page score.
- **OpenSheetMusicDisplay:** combined dynamics such as *sf mp* [are drawn in full](https://github.com/opensheetmusicdisplay/opensheetmusicdisplay/pull/1724).
- **Open Math Agents:** Lean-checked steps on four Erdős problems, written with coding agents. [Read one](https://github.com/lefttosolve2/open-math-agents/pull/97468/files).

## Other projects

- [Audio Browser Lab](https://aribradshaw.github.io/audio-browser-lab/) shows why the same MP3 seeks differently across browsers.
- [OneBattery](https://github.com/aribradshaw/onebattery) estimates an Android battery’s real capacity, with no internet permission.
- [Traveling salesman lab](https://labs.flygonlc.com/p-vs-np/tsp) compares fast heuristics with exact search on up to 16 cities.
- [GeneaRoute](https://genearoute.com/) connects family trees to the records behind each relationship.
- [The Forest Grows Back!](https://aribradshaw.itch.io/the-forest-grows-back) is a game with [my music](https://aribradshaw.music/). It placed [2nd of 17](https://itch.io/jam/blank-jam-summer/results) in The Blank Jam.

Most of my other work, including healthcare software, is in private repositories.

## Get in touch

Working on model evaluation, computational biology or formal proofs? Email [labs@flygonlc.com](mailto:labs@flygonlc.com) or [open an issue](https://github.com/Flygon-LC/open-aging-bench/issues/new).

[Why I started Flygon Labs](https://labs.flygonlc.com/about) · [ORCID](https://orcid.org/0009-0008-8549-2273)

<sub>“There is nothing so far removed from us as to be beyond our reach, or so hidden that we cannot discover it.” Descartes</sub>
