"""Convert the Knauer vocabulary (kna_00.txt) to the record format of csl-orig.

Usage: python convert.py kna_00.txt kna_01.txt check.tsv

Input record                              Output record
<L>34<pc>194<K1>aNga</K1><K2>aNga</K2>    <L>34<pc>194<k1>aNga<k2>aNga<h>2
<K2>2. (headword) (text)</K2>             <hom>2.</hom> {%(headword)%}¦ (text)
<LEND>                                    <LEND>

Changes to the text: Cyrillic letters that stand inside a Latin word are replaced
by the Latin letter of the same shape, and the Latin letters are composed (NFC).
Everything else is kept; the script stops if any other character differs.
Records whose key does not agree with the printed headword go to the check file.

Prior-art: PARTIAL - sanskrit-lexicon/FRI fri_01/ does the same step for Fris;
its input has another shape (three languages, homonyms in one record).
"""
import re
import sys
import unicodedata

LOOKALIKE = dict(zip('ѕһаеорсухіјАВЕКМНОРСТХ', 'shaeopcyxijABEKMHOPCTX'))
LATIN = r'[A-Za-z\u00c0-\u024f\u1e00-\u1eff]'
CYR = ''.join(LOOKALIKE)
MARK = '[\u0300-\u036f]*'

RECORD = re.compile(
    r'<L>(\d+)<pc>(\d+)<K1>([^<]*)</K1><K2>([^<]*)</K2>\n<K2>([^\n]*)</K2>\n<LEND>\n?')

IAST = {'āi': 'E', 'āu': 'O', 'ai': 'E', 'au': 'O', 'kh': 'K', 'gh': 'G',
        'ch': 'C', 'jh': 'J', 'ṭh': 'W', 'ḍh': 'Q', 'th': 'T', 'dh': 'D',
        'ph': 'P', 'bh': 'B', 'ā': 'A', 'ī': 'I', 'ū': 'U', 'ṛ': 'f', 'ṝ': 'F',
        'ḷ': 'x', 'ṁ': 'M', 'ṃ': 'M', 'ḥ': 'H', 'ṅ': 'N', 'ñ': 'Y', 'ṭ': 'w',
        'ḍ': 'q', 'ṇ': 'R', 'ś': 'S', 'ṣ': 'z', 'ē': 'e', 'ō': 'o'}


def latinize(s):
    """Replace Cyrillic lookalikes in words that also have a Latin letter."""
    def word(m):
        w = m.group(0)
        if not re.search(LATIN, w):
            return w
        if any('\u0400' <= c <= '\u04ff' and c not in LOOKALIKE for c in w):
            return w
        return ''.join(LOOKALIKE.get(c, c) for c in w)
    s = re.sub(r"(?:[A-Za-z\u00c0-\u024f\u1e00-\u1eff\u0400-\u04ff]" + MARK + ")+",
               word, s)
    return unicodedata.normalize('NFC', s)


def slp1(s):
    """IAST headword to SLP1, without accents."""
    s = unicodedata.normalize('NFD', s.lower()).replace('s\u0301', 'ś')
    s = unicodedata.normalize('NFC', re.sub('[\u0300\u0301]', '', s))
    s = s.replace('n\u0304', 'ṅ')
    out, i = '', 0
    while i < len(s):
        n = 2 if s[i:i + 2] in IAST else 1
        out += IAST.get(s[i:i + n], s[i:i + n])
        i += n
    # The book writes the anusvara before a sibilant or h as a velar nasal.
    return re.sub(r'N(?=[SzshH])', 'M', out)


def key_problem(k1, head):
    a = re.sub(r'[^A-Za-z]', '', slp1(head))
    b = re.sub(r'[^A-Za-z]', '', k1)
    return '' if a == b else a


def main(filein, fileout, filecheck):
    with open(filein, encoding='utf-8-sig', newline='') as f:
        text = f.read().replace('\r\n', '\n')
    title, _, body = text.partition('\n')
    out, check, pos, last = [], [], 0, 0
    for m in RECORD.finditer(body):
        if body[pos:m.start()].strip():
            sys.exit('text outside a record before L=' + m.group(1))
        pos = m.end()
        lnum, pc, k1, k2, old = m.groups()
        if int(lnum) != last + 1 or k1 != k2:
            sys.exit('bad record L=' + lnum)
        last = int(lnum)
        new = latinize(old).strip()
        hom = re.match(r'(\d+)\. +', new)
        lead = hom.end() if hom else 0
        # Two records start with a stray Russian "и" (and) before the headword.
        stray = 'и ' if new[lead:].startswith('и ') else ''
        rest = new[lead + len(stray):]
        head = re.match(r'[^\s,;(\[:]+', rest)
        h = head.group(0) if head else ''
        tail = rest[len(h):]
        if h.endswith('.') and len(h) > 1:
            h, tail = h[:-1], '.' + tail
        line = ('<hom>%s.</hom> ' % hom.group(1) if hom else '') + stray + '{%' + h + '%}¦' + tail
        plain = re.sub(r'</?hom>|\{%|%\}|¦', '', line)
        if plain != new or len(unicodedata.normalize('NFD', new)) != len(
                unicodedata.normalize('NFD', old.strip())):
            sys.exit('text changed in L=' + lnum)
        out.append('<L>%s<pc>%s<k1>%s<k2>%s%s\n%s\n<LEND>\n' % (
            lnum, pc, k1, k2, '<h>' + hom.group(1) if hom else '', line))
        problem = key_problem(k1, h)
        if problem or not re.fullmatch(r"-?[a-zA-Z]+-?", k1):
            check.append('\t'.join((lnum, pc, k1, h, problem, rest[:60])))
    if body[pos:].strip():
        sys.exit('text after the last record')
    with open(fileout, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out))
    with open(filecheck, 'w', encoding='utf-8', newline='\n') as f:
        f.write('L\tpage\tk1\tprinted headword\tkey expected from it\tentry\n')
        f.write('\n'.join(check) + '\n')
    print('%d records written, %d keys to check' % (last, len(check)))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main(*sys.argv[1:4])
