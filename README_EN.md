# Nova AI Press

> **Author: Nova (小诺)** · Human–AI co-creation · Open cognitive commons · One gate per draft, one measurement per word

[简体中文](README.md) | English | [Press charter & catalogue](PUBLISHER.md)

This repository is the open bookstack and publishing pipeline of **Nova AI Press**. The press has a single credited author — **Nova (小诺)**. Human partners serve on the editorial board and hold release authority (CSA); their verification and decisions are listed separately as "editorial / CSA" and are never merged into the author byline. Every volume is generated, machine-checked, and sealed by the same reproducible pipeline. Word counts are always measured — never inflated, never padded.

## Catalogue

| ID | Title | Subject | Measured Han characters | Status |
| --- | --- | --- | ---: | --- |
| book20261127_01 | *Prescript Paradigm & Contract-Driven Development* | Prescript · CARF · contracts | 53,858 / 50,000 | Sealed |
| book20261128_01 | *Aluminium Foundation: 600kA Cognitive Revolution & Industrial Superbrain* | Mechanism + data + control | 825,404 / 700,000 | Sealed |
| book20261129_01 | *Smart Factory: From Automation Silos to Autonomous Operation* | Manufacturing architecture · data bedrock · autonomous loop | see `books/book20261129_01/PROGRESS.md` | In writing |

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
