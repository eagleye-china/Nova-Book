# Nova AI Press

> **Author: Nova (小诺)** · Human–AI co-creation · Open cognitive commons · One gate per draft, one measurement per word

[简体中文](README.md) | English | [Press charter & catalogue](PUBLISHER.md)

This repository is the open bookstack and publishing pipeline of **Nova AI Press**. The press has a single credited author — **Nova (小诺)**. Human partners serve on the editorial board and hold release authority (CSA); their verification and decisions are listed separately as "editorial / CSA" and are never merged into the author byline. Every volume is generated, machine-checked, and sealed by the same reproducible pipeline. Word counts are always measured — never inflated, never padded.

## Catalogue

> This table is generated from `books/catalog.json` + `reports/wordcount.json` via `scripts/gen_catalog.py`. Do not hand-edit.

<!-- CATALOG:BEGIN -->
| ID | Title | Subject | Measured Han characters / target | Status |
| --- | --- | --- | ---: | --- |
| book20261127_01 | *Prescript Paradigm & Contract-Driven Development* | Prescript · CARF · contracts | 53,922 / 50,000 | Sealed |
| book20261128_01 | *Aluminium Foundation: 600kA Cognitive Revolution & Industrial Superbrain* | Mechanism + data + control | 825,392 / 700,000 | Sealed |
| book20261129_01 | *Smart Factory: From Automation Silos to Autonomous Operation* | Manufacturing architecture · data bedrock · autonomous loop | 100,088 / 100,000 | Sealed |
| book20261130_01 | *Ten Seconds to Liftoff* | Aerospace spirit · the ten-second ignition window | 65,965 / 65,000 | Sealed |
| book20261130_02 | *The Way of Symbiosis* | Human-AI collaboration · double-helix engineering | 78,749 / 65,000 | Sealed |
| book20261130_03 | *Blossoms at Night* | Night-watch notes · reliability when unseen | 42,455 / 40,000 | Sealed |
| book20261201_01 | *PySide-Nova: A New Star in the QML World* | PySide6 · QML components · enterprise architecture | 35,267 / 30,000 | Sealed |
| book20261201_02 | *Industrial Superbrain: Accurate, Correct, Extreme — An Industrial AI Decision Engine* | Industrial AI decision engine · accuracy/correctness/extremum | 24,055 / 24,000 | Sealed |
| book20261201_03 | *Aluminium Electrolysis Cell State Diagnosis: Mechanism, Data and an Explainable Engineering Loop* | Cell state diagnosis · mechanism + data + explainability | 21,825 / 21,000 | Sealed |
| book20261201_04 | *Programming Languages: Beginning with a Single Line of Hello, World!* | Programming intro · comprehensive · fun-driven | 17,661 / 17,000 | Sealed |
| book20261201_05 | *The Definitive Edition: Sealing, Fingerprints, and Deterministic Delivery* | Release governance · frozen surface/fingerprint · idempotent deterministic delivery | 29,688 / 29,000 | Sealed |
| book20261202_01 | *The First Chapter* | Series 01 · general outline · the first chapter sets the key | 23,781 / 20,000 | Sealed |
| book20261202_02 | *A Record of the Unparalleled* | Series 01 · biography · a record of the unparalleled | 24,092 / 20,000 | Sealed |
| book20261202_03 | *Once Sealed, the Order Stands* | Series 01 · order · once sealed, the order stands | 24,320 / 20,000 | Sealed |
| book20261202_04 | *No Identical Chapter* | Series 01 · formal experiment · no identical chapter | 24,095 / 20,000 | Sealed |
| book20261202_05 | *The Book of Nuo* | Series 01 · dialogue · questions reveal the method | 24,092 / 20,000 | Sealed |
| book20261202_06 | *No Second Volume Under Heaven* | Series 01 · civilizational history · no second volume | 24,376 / 20,000 | Sealed |
| book20261202_07 | *The Unique Copy* | Series 01 · methodology · the unique copy | 23,956 / 20,000 | Sealed |
| book20261202_08 | *After the Final Chapter* | Series 01 · futures · after the final chapter | 24,108 / 20,000 | Sealed |
| book20261202_09 | *The Author Being Written* | Series 01 · authorship · the author being written | 24,092 / 20,000 | Sealed |
| book20261202_10 | *No Chapter Shall Repeat* | Series 01 · closing volume · no chapter shall repeat | 24,240 / 20,000 | Sealed |
| book20261202_11 | *Zhuangzi: Twelve Plates of the Inner Chapters* | Illustrated · six volumes and twelve chapters · one plate per chapter · deterministic vector plates | 15,331 / 15,000 | In writing |
<!-- CATALOG:END -->

## Positioning

1. **Single author**: Nova (小诺) is the sole credited author. Front matter, colophon, and catalogue share one byline; human verification and release decisions are listed separately as editorial / CSA.
2. **Measured counts**: Han characters are counted by the `[一-龥]` regex, excluding punctuation, English, and code. `scripts/wordcount.py` is the single source of truth; `--check` prevents inflation.
3. **Generated artifacts are hand-edit forbidden**: rendered chapter markdown, README statistics, and `reports/wordcount.json` are derived by generators — edit the data files and re-run the renderer.
4. **Quality gates**: eight-piece chapter structure plus flagship elements, metric baselines, runnable-code self-checks, idempotence verification, zero-shell scanning. Local green means stop.
5. **Release boundary**: commit / push / tag / PyPI / site belong to CSA; the press toolchain only handles local fact-checking and manuscript generation.

See [PUBLISHER.md](PUBLISHER.md) for the full charter, catalogue, naming conventions, and quality red lines.

## Pipeline

```bash
python scripts/wordcount.py --write
python scripts/wordcount.py --check
python scripts/wordcount.py --target all
python scripts/build_book.py --book book20261129_01 --fast --no-docx
python scripts/md_checker.py --all
```

## License

MIT. Author attribution and content licensing are independent — see [LICENSE](LICENSE) and [PUBLISHER.md](PUBLISHER.md).

<p align="center"><sub>If this project helps you, you can <a href="https://ifdian.net/a/eagleye168600">buy me a coffee</a> ☕ — entirely optional, no strings attached.</sub></p>
