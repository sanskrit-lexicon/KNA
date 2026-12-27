_Created: 27-12-2026_

# Knauer vocabulary in the record format of csl-orig

Source: the file attached to [KNA#1](https://github.com/sanskrit-lexicon/KNA/issues/1), 3,271 records, pages 193-286 of the 1908 *Учебник санскритского языка*. The same step was done for Friš in [FRI](https://github.com/sanskrit-lexicon/FRI).

| File | Contents |
|---|---|
| kna_00.txt | the file from the issue, unchanged |
| convert.py | the conversion; it stops if any record is malformed or its text changes |
| kna_01.txt | the result, a draft of v02/kna/kna.txt for csl-orig |
| check.tsv | 52 records whose key does not agree with the printed headword |

```
python convert.py kna_00.txt kna_01.txt check.tsv
```

## What the conversion changes

- Each record gets the usual three parts: metaline, text, end line. The title line of the source is dropped.
- The headword stands in `{%…%}` and is followed by `¦`. It keeps the accents and the romanization of the book, with ē and ō long and ṅ before sibilants and h.
- A homonym number goes into the `hom` element and into the `h` field of the metaline (58 records).
- Cyrillic letters inside Latin words (ѕ, һ, а, о, с and others that only look Latin) become Latin letters. Without this a search for such a word fails.

Nothing else is changed, including doubtful readings.

## To be decided against the scan

1. **check.tsv, 52 records.** Some keys are wrong (kalyAna for kalyā́ṇa, petA for pēṭā). In others the headword looks mistyped (abnyantara for abhyantara, gāuana for gāyana, bnikṣu for bhikṣu). A few are only a difference of notation, such as ł for ḍ in L 548 and 2065.
2. **L 40 and 242** begin with a stray Russian "и" before the headword.
3. **L 184** ends with a stray backslash.
4. **L 609** has a key with a letter outside SLP1 (unmAdaïttaaM), and **L 1308** has two keys in one field (duzyanta, duHzanta).
5. **Greek and Latin letters are mixed** in ὄγκoς, ἄγoς, Zεύς, δεξιóς, δεξιτερóς, dάśa (L 1248), βavā́, taίhun, taίhswa, aίhwa, mὶrti, szῖmtas, javaῖ. A Cyrillic ѕ remains in deѕьnъ.
6. **Affix keys** begin or end with a hyphen (-akza, apa-). The Cologne key fields may need them without it.

## Not done yet

Markup of grammar (m., f., pp.), of works cited (М., RV.) and of Sanskrit inside the Russian text. A header file and the display settings are also needed before the dictionary can be built.

_Dr. Mārcis Gasūns_
