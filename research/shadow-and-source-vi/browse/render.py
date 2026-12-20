"""Write a static, portable chart and one-file HTML report from the verified tables."""
import base64,csv,html,re
from pathlib import Path
import markdown
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle

def rows(folder,filename):
    with (Path(folder+'_analysis')/filename).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
def size(n):
    return next(s for s in ['4B','32B','72B'] if s in n)
m=['4B','32B','72B']
a={(size(r['model']),r['arm']):float(r['total_tokens']) for r in rows('pack_1_scaling','means.csv') if r['depth']=='all'}
b={size(r['model']):r for r in rows('pack_2_positions','gates.csv') if r['budget']=='0'}
c={size(r['model']):r for r in rows('pack_3_handoff','gates.csv')}
base='#122e42'
muted='#476073'
blue='#33678b'
jade='#087663'
red='#b34229'
fig=plt.figure(figsize=(12,5.75),facecolor='#fff')
fig.text(.026,.915,'Reconstruction debt across three experiments',size=21,weight='bold',color=base)
fig.text(.026,.857,'Same three model configurations  /  different questions and denominators in each panel',size=12,color=muted)
def panel(idx,title,sub,labels,vals,limit,colors):
    x=.028+.33*idx
    fig.text(x,.765,title,size=13.2,color=base,weight='bold')
    fig.text(x,.713,sub,size=10.7,color=muted)
    ax=fig.add_axes([x+.04,.18,.25,.485])
    ax.set(xlim=(0,limit*1.21),ylim=(-.46,2.46))
    for j,(model,pair) in enumerate(zip(m,vals)):
        y=2-j
        ax.text(-limit*.036,y,model,va='center',ha='right',size=11,color=base,weight='semibold')
        for k,v in enumerate(pair):
            y0=y+(.142 if k==0 else -.142)
            ax.barh(y0,limit,height=.22,color='#edf2f5')
            ax.barh(y0,v,height=.22,color=colors[k])
            ax.text(v+limit*.022,y0,str(round(v)),ha='left',va='center',color=base,weight='bold',size=11)
    ax.axis('off')
    for j,(label,col) in enumerate(zip(labels,colors)):
        fig.add_artist(Rectangle((x+.155*j,.123),.012,.018,transform=fig.transFigure,color=col))
        fig.text(x+.018+.155*j,.122,label,size=10,color=base)
panel(0,'01   Mean tokens per audit','100 workflows per condition',('On demand','Signed'),[(a[n,'R'],a[n,'S']) for n in m],1000,[blue,jade])
panel(1,'02   Unsupported approvals','55 unknowns, no checks left',('List only','List + totals'),[(int(b[n]['list_U_pass']),int(b[n]['totals_U_pass'])) for n in m],55,[blue,red])
panel(2,'03   Supported decisions','100 workflows after source loss',('Live reads','Signed'),[(int(c[n]['L_guard_releases']),int(c[n]['S_guard_releases'])) for n in m],100,[blue,jade])
fig.text(.028,.036,'Decisive answers include PASS and FAIL. Panel 3 applies a veto to unsupported model decisions. Synthetic tasks only.',size=10.2,color=muted)
fig.savefig('comparison.png',dpi=160)
plt.close(fig)
css="""
:root{font:17px/1.6 system-ui,-apple-system,Segoe UI,sans-serif;color:#172f42;background:#edf2f4}
*{box-sizing:border-box}body{margin:0 auto;padding:32px 14px 80px;max-width:1110px}
main{padding:clamp(20px,5vw,64px);background:white;border-top:5px solid #087663;box-shadow:0 4px 24px #182e4510}
header{font-weight:700;font-size:.77rem;color:#087663;letter-spacing:.115em}
h1,h2,h3{line-height:1.16;letter-spacing:-.025em;text-wrap:balance}h1{font-size:clamp(2rem,4.4vw,3.15rem);margin:.5em 0}
h2{border-top:1px solid #d7e1e8;padding-top:1em;margin-top:1.65em;font-size:1.58em}h3{margin-top:1.4em}p,ul,ol{max-width:85ch}
p{margin:.75em 0}p:first-of-type{font-size:1.13em}a{color:#00665c;text-underline-offset:3px}
img{width:100%;display:block;margin:1.4em 0}p:has(img){max-width:none}
table{border-collapse:collapse;width:100%;font-size:.9rem;font-variant-numeric:tabular-nums;line-height:1.35}
div.scroll{overflow:auto;margin:1.3em 0}th,td{padding:10px 11px;border-bottom:1px solid #dee7ec}
th{text-align:left;color:#fff;background:#193b50}tr:nth-child(even){background:#f2f7f9}
code{overflow-wrap:anywhere;background:#eff4f7;padding:.1em .25em;font-size:.86em}blockquote{margin:1.2em 0;padding:.25em 1em;background:#edf8f5;border-left:4px solid #087663}
li{margin:.42em 0}footer{margin-top:3em;color:#566b79;font-size:.82rem}
@media print{body,main{margin:0;padding:0;background:white;box-shadow:none;font-size:10pt}h2,h3{break-after:avoid}table,img{break-inside:avoid}div.scroll{overflow:visible}th,td{font-size:9pt;padding:4px}th{background:white;color:#182e45}}
"""
for name in ['REPORT','REVIEW','README','pack_1_scaling_analysis/REPORT','pack_2_positions_analysis/REPORT','pack_3_handoff_analysis/REPORT']:
    p=Path(name+'.md')
    if not p.exists():continue
    txt=markdown.markdown(p.read_text(encoding='utf8'),extensions=['tables','sane_lists'])
    txt=txt.replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
    txt=txt.replace('src="comparison.png"','src="data:image/png;base64,'+base64.b64encode(Path('comparison.png').read_bytes()).decode()+'"')
    title=html.escape(p.read_text(encoding='utf8').splitlines()[0].strip('# '))
    page=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{css}</style><main><header>CRIMSON OS &nbsp; / &nbsp; EXPERIMENT 06 &nbsp; / &nbsp; 20 DEC 2026</header>
{txt}<footer>Reconstruction Debt &nbsp; · &nbsp; Controlled G4 experiments &nbsp; · &nbsp; Local research copy</footer></main></html>"""
    p.with_suffix('.html').write_text(page,encoding='utf-8')
