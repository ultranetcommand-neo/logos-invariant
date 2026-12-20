"""Render two pairs of short synthetic chords and the exact five-model example."""
from pathlib import Path
import math,io,base64,wave,struct,csv
root=Path(__file__).resolve().parent

def chord(notes):
    sr=22050
    raw=io.BytesIO()
    with wave.open(raw,'wb') as w:
        w.setparams((1,2,sr,0,'NONE','none'))
        freq=[440*2**((n-69)/12) for n in notes]
        frames=[]
        for j in range(int(sr*1.8)):
            t=j/sr
            env=min(1,t/.02,(1.8-t)/.20)*math.exp(-.88*t)
            a=[2*math.pi*f*t for f in freq]
            value=env*sum(math.sin(x)+.24*math.sin(2*x)+.09*math.sin(3*x) for x in a)
            frames.append(struct.pack('<h',int(value*4800)))
        w.writeframes(b''.join(frames))
    return base64.b64encode(raw.getvalue()).decode()
html=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>One chord, one shadow · The Logos Invariant</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f8f6ef;color:#142a36;font:17px/1.5 system-ui,sans-serif}
main{margin:auto;max-width:1020px;padding:34px 5vw}header{font-weight:700;color:#8b2a41;letter-spacing:2px;font-size:12px;border-top:5px solid;padding-top:12px}h1,h2{font-family:Georgia,serif;line-height:1.1;font-weight:400}h1{font-size:clamp(36px,6vw,62px);margin:28px 0 15px}h2{font-size:29px;margin:36px 0 8px}p{max-width:80ch;margin:10px 0 16px}.note{font:21px Georgia,serif;color:#126255}
section{display:grid;grid-template-columns:repeat(auto-fit,minmax(235px,1fr));gap:15px;margin-top:18px}article{background:white;border:1px solid #d9dad3;border-radius:10px;padding:18px}article b,summary{color:#872942}summary{cursor:pointer;font-weight:bold}audio{width:100%;height:35px;margin:8px 0}small,footer{color:#4e626c;font-size:14px}details{margin:24px 0}footer{border-top:1px solid #bcb9b2;padding-top:16px}a{color:#872942}
table{border-collapse:collapse;width:100%;font-size:15px}td,th{border-bottom:1px solid #caccce;padding:10px;text-align:left}th{background:#1b3844;color:white}
svg{display:block;width:100%;margin:15px auto;background:#142e3c;border-radius:10px}
input{accent-color:#982943}label{display:inline-block;margin:6px 16px 12px 0;font-weight:bold;cursor:pointer}#ten:checked~table .eleven,#eleven:checked~table .ten{display:none}
.result{color:#17574c;font-weight:700;margin-top:12px}.result span{display:none}#all:checked~.result .x,#ten:checked~.result .y,#eleven:checked~.result .z{display:block}
@media(max-width:600px){main{padding:24px 14px}td,th{padding:7px;font-size:13px}}
</style>
<main><header>CRIMSON UNIVERSITY &nbsp; / &nbsp; THE LOGOS INVARIANT</header>
<h1>One chord, one shadow</h1>
<p class="note">How many different sources could give you exactly what you observed?</p>
<p>For a composer, each compatible score is an option. For a listener reconstructing a score, each is a candidate. When both use the same constraints, those lists are identical.</p>
<h2>01 &nbsp; Hear what the count reveals</h2>
<p>In Buehler’s 80 published pairs, the rhythm and sounding pitch classes agree. Counting how many voices carry each pitch class distinguishes 79 pairs. The clips below are synthesized illustrations of individual written chords. They use the same tone and duration.</p>''']
examples=[
('BWV 334 · at 3 seconds','Both chords contain D, G and B♭. Listen for which pitch class is doubled.',
   [('D5 · G4 · D4 · B♭3',(74,67,62,58),'D occurs twice'),('B♭4 · G4 · D4 · B♭3',(70,67,62,58),'B♭ occurs twice')]),
('BWV 324 · opening chord','The exception. Every pitch-class count agrees throughout both passages. The lower voices exchange A and G at the opening, and A changes octave.',
   [('B4 · D4 · A3 · G3',(71,62,57,55),'Third voice carries A'),('B4 · D4 · G3 · A2',(71,62,55,45),'Third voice carries G')])]
for title,text,voices in examples:
    html.append(f'<h3>{title}</h3><p>{text}</p><section>')
    for name,(notes,pitches,caption) in zip(['Original','Revoicing'],voices):
        html.append(f'<article><b>{name}</b><p class="note">{notes}</p><audio controls preload="none" aria-label="{title} {name}" src="data:audio/wav;base64,{chord(pitches)}"></audio><small>{caption}</small></article>')
    html.append('</section>')
html.append('''<h2>02 &nbsp; Read the gold edge</h2>
<p>Among 51 complete-layer simplex models with 2,080 faces, five produce exactly these six off-center interior grid sites. Choose the count at site 9 to see which sources remain.</p>
<svg viewBox="0 0 800 112" role="img" aria-label="Gold edge with six occupied sites. Site 9 is marked."><path d="M40 55 H760" stroke="#e1bd6b" stroke-width="3"/>''')
for k in range(37):
    x=40+20*k
    html.append(f'<path d="M{x} 50v10" stroke="#f9dc9b"/>')
    if k in (9,12,15,21,24,27):
        html.append(f'<circle cx="{x}" cy="55" r="7" fill="#ffcf6a"/>')
    if k in (0,9,12,15,18,21,24,27,36):
        html.append(f'<text x="{x}" y="88" text-anchor="middle" font-size="20" fill="#fff">{k}</text>')
html.append('''<circle cx="220" cy="55" r="14" fill="none" stroke="#fff" stroke-width="2"/><text x="220" y="27" text-anchor="middle" fill="#fff" font-size="16">Count here</text></svg>
<input type="radio" name="pick" id="all" checked> <label for="all">Positions only</label>
<input type="radio" name="pick" id="ten"> <label for="ten">10 hits</label>
<input type="radio" name="pick" id="eleven"> <label for="eleven">11 hits</label>
<table><thead><tr><th>Dimension</th><th>Face sizes</th><th>Hits at site 9</th></tr></thead><tbody>''')
for r in csv.DictReader((root/'geometry.csv').open()):
    if r['sites']!='9 12 15 21 24 27':continue
    c='ten' if r['site9']=='10' else 'eleven'
    html.append(f"""<tr class="{c}"><td>{int(r['vertices'])-1}D</td><td>{r['layers'].replace(' ', ', ')}</td><td>{r['site9']}</td></tr>""")
html.append('''</tbody></table>
<div class="result" aria-live="polite"><span class="x">Five possible sources. The positions alone leave the dimension open.</span><span class="y">Four possible sources. The dimension is known, but the face sizes remain ambiguous.</span><span class="z">One possible source. Its 13 vertices and face sizes 2, 3 and 6 identify the 12D model.</span></div>
<h2>03 &nbsp; What makes the two tests the same?</h2>
<p>Fix an observation rule <i>I</i> and a result <i>y</i>. Both questions select the same set, called a <b>fiber</b>.</p>
<p class="note">F(y) = { x in the allowed population such that I(x) = y }</p>
<p>Choose an element to create a variation. List all the elements to describe reconstruction ambiguity. A complete record can still be reversible. Losing the information that selects one member is what creates the ambiguity.</p>
<details><summary>Inspect the controls and the limits</summary>
<p>There are only two published settings per passage. Rhythm alone already pairs all 160 records correctly. The two settings demonstrate at least two choices, with no estimate of the total creative capacity. The average ambiguity under equal weights is 1 bit with rhythm and pitch-class presence, 0.0125 bit with counts, and 0 with pitch class by voice.</p>
<p>Across all 51 geometries, 11 hits at site 9 alone fit nine models. Even all 37 integer counts leave 17 pairs unresolved. Retaining the exact rational positions, including endpoints, resolves all 51. A location x left of the center gives the face size k = 18/(18 − x). Then the 2,080-face budget fixes the vertex count.</p>
<p>The common observation rule does not supply a unique assignment between a piece of music and a geometry. No biological decoding or Lean verification was performed.</p></details>
<footer>Independent finite comparison · <a href="https://github.com/lamm-mit/Protein-Music-Listening/tree/7332dd317cbb10dab6e51f2bd7e53392d7865681/site/Chorales">Buehler’s chorales</a> · <a href="https://github.com/ultranetcommand-neo/logos-invariant/tree/01584f32c881881fbf4739b11d0f8be7211b0d72/research/shadow-and-source/gold-edge/six-points">Gibson’s gold edge</a></footer></main></html>''')
(root/'Choice_and_Ambiguity.html').write_text(''.join(html),encoding='utf8')
