"""Convert local, user-supplied Bible Gateway HTML snapshots to the three
private JSON inputs. No network requests are made. Requires lxml."""
from pathlib import Path
from urllib.parse import urlencode
import json,sys,csv
from analyze import HERE,versions,extra,expand,unique,collapse
from lxml import html
def key(x):
 b,n=x.rsplit(' ',1)
 b={'Colossians':'Col','Psalm':'Ps','Genesis':'Gen','Matthew':'Matt','Mark':'Mark','Luke':'Luke','John':'John','Hebrews':'Heb','Acts':'Acts','1 Corinthians':'1Cor','2 Corinthians':'2Cor','Romans':'Rom','Galatians':'Gal','Ephesians':'Eph','James':'Jas','1 Peter':'1Pet','Revelation':'Rev'}[b]
 return b+'-'+n.replace(':','-')
def parse(raw):
 out={}
 doc=html.fromstring(raw.decode('utf8'))
 for el in doc.xpath('//div[@class="passage-text"]'):
  for i in el.xpath('.//sup|.//h1|.//h2|.//h3|.//h4|.//h5|.//h6|.//div[contains(@class,"footnotes") or contains(@class,"crossrefs")]|.//span[@class="chapternum"]'):
   i.drop_tree()
  for span in el.xpath('.//span[starts-with(@class,"text ")]'):
   k=span.get('class').split()[1]
   val=' '.join(span.text_content().split())
   if val: out[k]=(out.get(k,'')+' '+val).strip()
 return out
def groups():
 pairs=[(r['ot'],r['nt']) for r in csv.DictReader(open(HERE/'index.tsv'),delimiter='\t')]
 refs=unique(x for pair in pairs+extra for side in pair for x in collapse(expand(side)))
 taste=[r['reference'] for r in csv.DictReader(open(HERE/'data'/'taste.csv'))]
 for k in versions:
  for j in range(0,len(refs),16):yield k,'english',f'{k}{j}.html',refs[j:j+16]
  yield k,'acro',k+'-119.html',['Psalm 119']
  yield k,'taste',k+'-taste.html',taste
def main():
 if len(sys.argv)==1:
  for k,t,file,refs in groups():print(file,'https://www.biblegateway.com/passage/?'+urlencode(dict(search=';'.join(refs),version=k)),sep='\t')
  return
 src,dest=map(Path,sys.argv[1:])
 dest.mkdir(exist_ok=True,parents=True)
 d={t:{k:{} for k in versions} for t in ('english','acro','taste')}
 for k,t,file,refs in groups():
  raw=parse((src/file).read_bytes())
  data=raw if t=='acro' else {r:raw[key(r)] for r in refs}
  d[t][k].update(data)
 for name,data in d.items():
  (dest/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=1 if name=='acro' else 2),encoding='utf8')
if __name__=='__main__':main()
