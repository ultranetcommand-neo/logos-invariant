"""Extract eBible.org's public-domain Greek Brenton USFM archive.
Source: https://ebible.org/Scriptures/grcbrent_usfm.zip
Output keys retain the source's literal chapter and verse labels.
"""
import json
from pathlib import Path
from zipfile import ZipFile
root = Path(__file__).resolve().parent
bible = {}
with ZipFile(root / 'grcbrent.zip') as z:
    for name in z.namelist():
        if not name.endswith('.usfm'):
            continue
        chapter = verse = None
        for line in z.read(name).decode('utf-8-sig').splitlines():
            marker, _, rest = line.strip().partition(' ')
            rest = rest.strip()
            if marker == r'\id':
                code = rest.split()[0]
                assert code not in bible
                book = bible[code] = {}
            elif marker == r'\c':
                assert rest not in book
                ch = rest
                chapter = book[ch] = {}
                verse = None
            elif marker == r'\v':
                verse, _, text = rest.partition(' ')
                assert verse not in chapter, (code, ch, verse)
                chapter[verse] = text.strip()
            elif marker in {r'\p',r'\d',r'\m',r'\nb'} and rest:
                if verse is None:
                    print('unassigned heading', code, ch, rest[:60])
                else:
                    chapter[verse] = (chapter[verse] + ' ' + rest).strip()
            elif marker not in {r'\p',r'\d',r'\m',r'\nb',r'\s1',r'\ip',r'\is1',r'\mt1',r'\toc1',r'\toc2',r'\toc3',r'\h',''}:
                raise ValueError(line)
verses = [(b,c,v,t) for b,book in bible.items() for c,ch in book.items() for v,t in ch.items()]
print('books',len(bible),'chapters',sum(map(len,bible.values())),'verses',len(verses))
print('PSA',len(bible['PSA']),sum(map(len,bible['PSA'].values())))
print('No text',[(b,c,v) for b,c,v,t in verses if not t][:10])
print('PSA suffixes',[(b,c,v) for b,c,v,t in verses if b=='PSA' and not v.isdigit()])
for c,v in [('33','9'),('117','22')]:
    print(c,v,bible['PSA'][c][v])
assert not any('\\' in t for *_,t in verses)
(root / 'grcbrent.json').write_text(json.dumps(bible, ensure_ascii=False, indent=2)+'\n',encoding='utf8')
