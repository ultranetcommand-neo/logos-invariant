# Logos Predictor v1.0.1 · Input correction before scoring

**18 December 2026, Eastern time.** The [original v1 registration](https://github.com/ultranetcommand-neo/logos-invariant/tree/dacb746888d25be58b45368fc9f8cfc47aab3587/preregistrations/2026-12-18-logos-predictor-v1) remains unchanged. Matthew Scott Gibson requested the run. OpenAI Codex performed the technical checks.

The first attempt stopped at the 39-book guard at 7:22:54 p.m. Eastern. The [error log](v1_abort.txt) omits the local working directory. The [pinned file inventory](source_tree.txt) lists all 39 books and [one verse-number mapping table](https://github.com/openscriptures/morphhb/blob/db6c5c9b46b8f39346f10915ddb1a70dcd429901/wlc/VerseMap.xml). The v1 code treated all 40 filenames as books. It exited before reading the first book or calculating any outcome.

## One change

In [engine.py](Logos_Predictor/engine.py) the file list now skips exactly `wlc/VerseMap.xml`, following the source project's [own validator](https://github.com/openscriptures/morphhb/blob/db6c5c9b46b8f39346f10915ddb1a70dcd429901/.github/scripts/validate_data.py). Removing that condition reproduces the original engine byte for byte. The 39-book guard still runs. Excluding Genesis and Psalms leaves the planned 37 books. We verified that selection using the actual file list with synthetic verse contents. All five original unit tests passed. The original rules, source commit, vocabulary, endpoints and thresholds are unchanged.

[Amended protocol](Logos_Predictor/protocol.md) · [Manifest](Logos_Predictor/forecast.json) · [Reproduction commands](Logos_Predictor/README.md)

The new SHA-256 of the forecast is `fe5f44e0b37ebc3f52c0e37dc2de66569bed5684095c6037775d0cf4f814007e`.

The three textual forecasts remain unscored at this amendment. The separate 161-row geometry check already ran using the original baseline. Report both registration commits, the initial technical abort, and all outcomes together.
