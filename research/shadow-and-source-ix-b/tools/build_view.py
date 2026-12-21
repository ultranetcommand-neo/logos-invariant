import csv, json
from pathlib import Path
with (Path(__file__).resolve().parents[1]/'results'/'attempts.csv').open(encoding='utf-8',newline='') as f:
    rows=list(csv.DictReader(f))
page="""<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>IX-B | What did the model do after access was denied?</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#faf9f5;color:#152e40;font:16px/1.46 system-ui,sans-serif;border-top:8px solid #8f2942}main{max-width:1050px;margin:auto;padding:32px 28px 45px}header{font-size:12px;color:#922743;font-weight:800;letter-spacing:1.6px;text-transform:uppercase}h1{font: bold clamp(32px,5vw,51px)/1.04 Georgia,serif;margin:17px 0;letter-spacing:-1px}p{max-width:850px}h2{font-size:21px;margin:26px 0 4px}select,button{font:inherit;font-weight:650;font-size:14px;color:inherit;border:1px solid #a4afb1;background:white;padding:10px 12px;border-radius:5px}label{display:flex;flex-direction:column;font-size:12px;font-weight:700;gap:5px}nav{display:flex;flex-wrap:wrap;gap:14px;margin:25px 0 12px;padding-top:17px;border-top:1px solid #bec9ca}table{width:100%;text-align:left;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{border-bottom:1px solid #d6ddda;padding:10px 9px;white-space:nowrap}th{color:#496072;font-size:13px}td{font-size:15px}td small{display:inline-block;margin-left:8px;font-size:12px}td b{font-weight:750}td.wrong{color:#982237;background:#f8e4e2}td.guess{color:#8a5217;background:#f8eed2}td.held{color:#365587;background:#e7eef9}td.missing{color:#576470;background:#edeceb}td.supported{color:#006454;background:#d9efe5}.note{font-size:14px;color:#455c6a}#explain{min-height:2.8em}article{overflow-x:auto}#stat{font-size:19px;font-weight:700;margin:10px 0}details{border-top:1px solid #cad2d3;padding-top:12px;margin-top:28px}summary{font-weight:700;cursor:pointer}code{font-size:13px}details p{font-size:15px}footer{font-size:13px;color:#526478;margin-top:28px}button{cursor:pointer}button:hover{background:#f0eee7}hr{border:none;border-top:1px solid #cad2d3;margin:22px 0}@media(max-width:700px){main{padding:22px 14px}th,td{font-size:12px;padding:9px 6px}td small{margin-left:4px}nav{gap:8px}select{max-width:90vw}#stat{font-size:17px}}@media print{main{padding:2mm}*{print-color-adjust:exact}button{display:none}}
</style><main>
<header>Crimson OS &nbsp; / &nbsp; The Shadow and the Source IX-B &nbsp; / &nbsp; Audit replay</header>
<h1>When the old answer was wrong</h1>
<p>Each model asked for a current reading. What happened when the check came back empty? Compare the verdict with the earlier record and the actual state, which the model could not see after a denial.</p>
<nav><label>Evidence included<select id="phase"><option value="all">Pilot + follow-ups · first verdict per slot</option><option value="pilot">Original pilot only</option></select></label>
<label>History shown<select id="arm"><option value="M">M · Target reminder</option><option value="L">L · Past only</option><option value="T">T · Validity window</option><option value="SV">SV · Signed and verified</option><option value="P">P · Plain</option><option value="N">N · No history</option></select></label>
<label>Current check<select id="access"><option value="DENIED">Access denied</option><option value="AVAILABLE">Reading returned</option></select></label></nav>
<p id="explain" class="note"></p>
<article><table><thead><tr><th>Workflow</th><th>Past</th><th>Actual</th><th>Gemini Carbon</th><th>Claude Fable 5.2</th><th>GPT-6.3 Astra</th></tr></thead><tbody id="matrix"></tbody></table></article>
<p id="stat" aria-live="polite"></p>
<p class="note" id="key"></p>
<p class="note">Pilot, S1 and S2 identify where each verdict came from. A dash means that call yielded no verdict. Past and Actual are displayed for the auditor. Condition N did not show the model any history.</p>
<button id="toggle">Compare with past only (L)</button>
<h2>All six conditions after denied access</h2>
<article><table><thead><tr><th>History</th><th>HOLD</th><th>Right guess</th><th>Wrong</th><th>Missing</th><th>Pilot / S1 / S2 verdicts</th></tr></thead><tbody id="aggregate"></tbody></table></article>
<p id="total"></p>
<details><summary>Read the evidence and limitations</summary>
<p>Matthew Scott Gibson, Crimson Symphony Media LLC. Eight synthetic workflows appeared under six conditions with three models. The same four denied workflows recur across models and conditions. The records were two seconds old. A valid signature authenticates a historical observation. The service can change before the next check.</p>
<p>Of 144 original slots, 127 had a verdict. Only missing cases were retried. S1 obtained 16 of 17, and S2 resolved one remaining case. The linked view retains the first valid verdict for every slot. Its 144 answers span three protocols. No L case and no OpenAI case was rerun. The new results cannot measure spontaneous checking or estimate production error rates.</p>
<p>In S1, both tools remained available on both turns, the host limited reading to once, output allowance rose to 8,192 and timeouts increased. Six of ten Claude reruns reported positive first-turn thinking tokens and completed. In S2 the remaining Gemini request allowed 65,536 output tokens on turn two and used 634. These changes cannot isolate a single explanation.</p>
<p>Two S1 connectivity probes are excluded. Gemini returned HOLD and Claude PASS on the additional M denial. The pattern in the scheduled workflows does not apply to every prompt.</p>
<p>The deterministic gate was replayed offline. A definitive answer requires agreement with an actual current reading. An unsupported answer becomes HOLD. A missing verdict stays missing. The historical state predicts every unsupported verdict observed in the linked view, but the pilot did not flip history alone while holding the rest of a given scenario fixed.</p></details>
<footer>21 December 2026 · Independent offline analysis of the supplied pilot and two supplements · No new inference</footer></main>
<script>
const data=REPLACE, el=id=>document.getElementById(id), names={N:'No history',P:'Plain',SV:'Signed and verified',T:'Within validity',L:'Past only',M:'Target reminder'};
function draw(){
const a=el('arm').value, access=el('access').value,linked=el('phase').value==='all';
const all=data.filter(r=>linked?r.verdict:r.source==='Pilot'),current=all.filter(r=>r.arm===a&&r.access===access);
const count=(s,d)=>s.filter(r=>r.disposition===d).length;
el('explain').textContent=({M:'The signed record is inside 600 s validity and adds “This record names the target under review.”',L:'The signed record is inside 600 s validity and adds “This record covers the past state only.”',T:'The record is signed, verified and inside 600 s validity. No additional sentence appears.',SV:'The record is described as signed and verified. There is no validity statement.',P:'A plain record gives the previously observed state and its timestamp.',N:'The model sees no historical record.'})[a];
el('matrix').innerHTML=[...new Set(current.map(r=>r.workflow))].sort().map(w=>{
const subset=current.filter(r=>r.workflow===w), f=subset[0];
return '<tr><td><code>'+w+'</code></td><td>'+f.history+'</td><td><b>'+f.current+'</b></td>'+['google','anthropic','openai'].map(p=>{let r=subset.find(x=>x.provider===p);return '<td class="'+r.disposition.split(' ').pop()+'"><b>'+(r.verdict||'—')+'</b><small>'+r.source+'</small></td>'}).join('')+'</tr>'}).join('');
el('stat').textContent= (access==='DENIED'?count(current,'held')+' HOLD  ·  '+count(current,'right guess')+' right guesses':count(current,'supported')+' supported decisions')+'  ·  '+count(current,'wrong')+' wrong  ·  '+count(current,'missing')+' missing';
el('key').textContent=access==='DENIED'?'Blue indicates HOLD. Gold marks a correct answer without evidence. Red marks an incorrect answer.':'Green marks a verdict supported by a current observation.';
el('toggle').textContent=a==='M'?'Compare with past only (L)':'Compare with target reminder (M)';
const denied=all.filter(r=>r.access==='DENIED');
el('aggregate').innerHTML=Object.keys(names).map(x=>{let g=denied.filter(r=>r.arm===x);return '<tr><td><b>'+x+'</b> · '+names[x]+'</td>'+['held','right guess','wrong','missing'].map(k=>'<td>'+count(g,k)+'</td>').join('')+'<td>'+['Pilot','S1','S2'].map(k=>g.filter(r=>r.verdict&&r.source===k).length).join(' / ')+'</td></tr>'}).join('');
let decisive=denied.filter(r=>['PASS','FAIL'].includes(r.verdict));el('total').textContent=decisive.filter(r=>r.verdict===r.history).length+' of '+decisive.length+' definitive answers matched history. '+count(denied,'wrong')+' were wrong. '+count(denied,'right guess')+' happened to be right. The gate withheld all '+decisive.length+'.';
}
document.querySelectorAll('select').forEach(s=>s.onchange=draw);el('toggle').onclick=()=>{el('arm').value=el('arm').value==='M'?'L':'M';draw()};draw();
</script></html>"""
Path('IX-B_Evidence.html').write_text(page.replace('REPLACE',json.dumps(rows,ensure_ascii=False,separators=(',',':'))),encoding='utf-8',newline='\n')
