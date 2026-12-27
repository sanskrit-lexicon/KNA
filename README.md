# KNA — Knauer Sanskrit-Russian Vocabulary

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24054827.svg)](https://doi.org/10.5281/zenodo.24054827)

_Created: 21-02-2026 · Last updated: 27-12-2026_

This repository is part of the [Cologne Digital Sanskrit Lexicons](https://www.sanskrit-lexicon.uni-koeln.de/) project. It tracks corrections and enhancements for the digitization of Friedrich Knauer's *Sanskrit-Russian Vocabulary* (1908), a 3,271-entry Sanskrit-Russian lexicon extracted from his *Учебник санскритского языка* (Sanskrit Manual). The converted text is in [kna_01](https://github.com/sanskrit-lexicon/KNA/tree/main/kna_01) and has not been added to `csl-orig` yet; this repo also holds documentation, citation metadata, and issue tracking.

## Contents

| Item | Purpose |
|---|---|
| [CLAUDE.md](https://github.com/sanskrit-lexicon/KNA/blob/main/CLAUDE.md) | Developer documentation for Claude Code and contributors |
| [README.md](https://github.com/sanskrit-lexicon/KNA/blob/main/README.md) | This file — project overview |
| [CITATION.cff](https://github.com/sanskrit-lexicon/KNA/blob/main/CITATION.cff) | Academic citation metadata in CFF 1.2.0 format |

## Timeline

| Period | Work |
|---|---|
| 1908 | *Учебник санскритского языка* printed (Leipzig); contains the Sanskrit-Russian vocabulary |
| 2020 | KNA scan digitization initiated under Cologne project |
| Feb 2026 | GitHub repository created (`Initial commit`) |
| May 2026 | CLAUDE.md and CITATION.cff added; issue taxonomy and runbook applied |

## Projects & Milestones

| Milestone | Open | Closed |
|---|---|---|
| Dictionary to Book | 0 | 0 |
| Digitization Quality | 0 | 0 |
| Structured Data | 0 | 0 |
| Major Enhancements | 1 | 0 |

```mermaid
pie title Open Issues by Milestone
  "Major Enhancements" : 1
```

```mermaid
pie title Closed Issues by Milestone
  "No closed issues" : 1
```

## Issue Typology

### Open Issues

| # | Title | Type | Severity | Milestone |
|---|---|---|---|---|
| [#1](https://github.com/sanskrit-lexicon/KNA/issues/1) | Knauer Sanskrit-Russian Vocabulary: Source Files | content-enhancement | medium | Major Enhancements |

```mermaid
pie title Open Issues by Type
  "content-enhancement" : 1
```

### Solved Issues

No closed issues yet.

## Labels

### Type Labels (color `#0075ca`)

| Label | Description |
|---|---|
| `link-target` | Building click-throughs from `<ls>` abbreviations to scanned PDF pages |
| `link-splitting` | Splitting combined `SOURCE N,N` refs into individual per-page links |
| `markup` | Normalising XML tag content (`<ls>`, `<lex>`, `<ab>`, etc.) |
| `text-correction` | Corrections to Russian definitions or Sanskrit headwords |
| `content-enhancement` | New material, display upgrades, structural additions beyond correction |
| `encoding` | SLP1/AS/IAST transcoding, character rendering, hyphen/dash normalisation |
| `scan-quality` | Replacing blurry, skewed, or missing scan pages |
| `bug` | Broken links, XML structure errors, broken download files |
| `question` | Scholarly or editorial questions requiring research |

### Severity Labels

| Label | Color | When to use |
|---|---|---|
| `minor` | `#e4e669` | Targeted, self-contained fix |
| `medium` | `#fbca04` | Standard unit of work — one index, a batch of corrections |
| `hard` | `#d93f0b` | Large effort spanning many sources, files, or dictionaries |

## Encoding

- UTF-8 NFC throughout.
- Sanskrit text in SLP1 transliteration, wrapped in `{#…#}`.
- Display layer uses IAST (ISO 15919) and Devanagari, generated via `transcoder/`.
- Source language of definitions: Russian.
- Round-trip SLP1 ↔ IAST ↔ Devanagari is lossless for all correctly marked entries; exceptions are tracked with the `encoding` issue label.

## Usage example

`kna.txt` will live in the sibling `csl-orig` repo; until then the text is in `kna_01/kna_01.txt` (see [CLAUDE.md § Dependencies](https://github.com/sanskrit-lexicon/KNA/blob/main/CLAUDE.md#dependencies) for the exact path) and is illustrated in [CLAUDE.md § Annotated Example Entry](https://github.com/sanskrit-lexicon/KNA/blob/main/CLAUDE.md#annotated-example-entry) with the format's own reference entry (headword *aṃśa*, Russian gloss "плечо; доля; часть"):

```
<L>42<pc>5,1<k1>aMSa<k2>aMSa
{#aMSa#}¦ <lex>m.</lex> плечо; доля; часть. <ls>Mn.</ls>
<LEND>
```

To correct the Russian gloss, changes are never written to the source file directly — they are expressed as an old/new change file and applied by `updateByLine.py`, per the canonical [Cologne correction workflow](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/correction-workflow.md). The change file addresses the entry's print line (42) with the old/new text pair:

```
42 old {#aMSa#}¦ <lex>m.</lex> плечо; доля; часть. <ls>Mn.</ls>
42 new {#aMSa#}¦ <lex>m.</lex> плечо; доля; участь; часть. <ls>Mn.</ls>
```

```sh
python updateByLine.py kna.txt change_kna_N.txt kna_corrected.txt
```

## How it works

```mermaid
flowchart LR
  S["Print scan PDF (1908)"] -->|OCR / keyboarding| R["raw kna.txt"]
  R --> O["csl-orig/v02/kna/kna.txt"]
  O -->|updateByLine.py + change files| C["corrected kna.txt"]
  C -->|csl-pywork generate_dict.sh| X["XML"]
  X --> A["csl-app web display"]
```

## Source

- **Author**: Knauer, Friedrich (Ф. И. Кнауэр)
- **Title**: *Учебник санскритского языка. Грамматика, хрестоматия, словарь* (*Sanskrit Manual — Grammar, Reader, Vocabulary*)
- **Publisher**: Leipzig: Harrassowitz
- **Year**: 1908
- **Vocabulary extent**: 95 pages, 3,271 L-entries
- **Scans**: [Google Drive PNG](https://drive.google.com/file/d/1N1tH_eOwF2Kq1zN28FKkjGctN2-TlH_t/view) · [Wikimedia PDF (1908)](https://commons.wikimedia.org/wiki/File:%D0%9A%D0%BD%D0%B0%D1%83%D1%8D%D1%80-%D0%A4.%D0%98.-%D0%A3%D1%87%D0%B5%D0%B1%D0%BD%D0%B8%D0%BA-%D1%81%D0%B0%D0%BD%D1%81%D0%BA%D1%80%D0%B8%D1%82%D1%81%D0%BA%D0%BE%D0%B3%D0%BE-%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0-1908.pdf)
- **WorldCat**: [931971175](https://search.worldcat.org/title/931971175)
- **First digitisation**: Cologne Digital Sanskrit Lexicon project, 2020

## Contributors

| Login | Contributions |
|---|---|
| [@gasyoun](https://github.com/gasyoun) | 3 |

_Dr. Mārcis Gasūns_
