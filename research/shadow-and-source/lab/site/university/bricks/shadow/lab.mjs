import { grid, mystery, depth, total, solve, observe, dimensions, probes, angle, bits, receipt, verify } from "./model.mjs?v=20261218-shadow1";
import { exportJson } from "../core/brick-export.mjs?v=20261217-v6";
const fmt=x=>Number(x).toLocaleString("en-US");
const labels={count:"Stack sizes",near:"First depths",far:"Last depths",tilt:"Second view"};
const hints={count:"Count each stack.",near:"Locate each first point.",far:"Locate each last point.",tilt:"Observe at 15.23°."};
const bundle=v=>v===null ? "No combination works" : v.length ? v.map(p=>labels[p]).join(" + ") : "None needed";
const coord=xyz=>"("+xyz.join(", ")+")";
const range=s=>s.min===s.max?s.min:s.min+"–"+s.max;
const btn=(act,title,state="",more="")=>`<button type="button" data-do="${act}" class="${state}" ${more}>${title}</button>`;
const pressed=b=>`aria-pressed="${b}"`;
const opts=(vals,v)=>vals.map(i=>`<option ${i===v?"selected":""}>${i}</option>`).join("");
const info=(label,text)=>`<div><small>${label}</small><strong>${text}</strong></div>`;
function lattice(rays,n,marks,deg,active,counts,canSelect) {
  const theta=deg*Math.PI/180, scale=138/(n-1);
  function xy([x,y,z]) {
    const u=(x-y)/Math.sqrt(2), v=(x+y-2*z)/Math.sqrt(6), w=(x+y+z-1.5*(n-1))/Math.sqrt(3);
    return [225+scale*(u*Math.cos(theta)-w*Math.sin(theta)),155+scale*v];
  }
  const centers=rays.map(r=>xy(r.base));
  const stroke=(a,b)=>`<path d="M${a.join(" ")} L${b.join(" ")}" />`;
  let net="",dots="";
  if(!deg) {
    centers.forEach(([x,y],i)=>centers.slice(i+1).forEach(([a,b])=>{
      if(Math.hypot(x-a,y-b)<scale) net+=stroke([x,y],[a,b]);
    }));
  } else {
    const h=n-1;
    for(let k=0;k<8;k++) for(let j=0;j<3;j++) if(!depth(k,j)){
      const u=[0,1,2].map(l=>h*depth(k,l)),v=u.slice(); v[j]=h;
      net+=stroke(xy(u),xy(v));
    }
  }
  const pts=[];
  rays.forEach((r,i)=>{
    const cells=deg?r.cells.filter((_,d)=>depth(marks[i],d)):[r.base];
    for(const c of cells) pts.push({at:xy(c),i});
  });
  for(const {at:[x,y],i} of pts.sort((a,b)=>Number(a.i===active)-Number(b.i===active))){
    const selected=canSelect && i===active;
    const radius=deg?4.2:counts?12:8.5;
    const tint=selected?"#ffca79":"#75e3d5";
    dots+=`<g transform="translate(${x} ${y})" ${canSelect?'data-ray="'+i+'" class="ss-hit"':""}>
      <circle r="${deg?7:18}" fill="transparent"/>
      ${selected?`<circle r="${deg?7:17}" fill="none" stroke="${tint}" stroke-width="1.5"/>`:""}
      <circle r="${radius+3}" fill="${tint}" opacity=".12"/>
      <circle r="${radius}" fill="${tint}" stroke="#0a1c25" stroke-width="1.4"/>
      ${!deg && counts?`<text text-anchor="middle" y="4" fill="#0a1720" font-weight="800" font-size="13">${counts[i]}</text>`:""}</g>`;
  }
  return `<svg class="ss-map" viewBox="0 0 450 310" role="img" aria-label="${deg?"Angled view":"Diagonal projection"}, ${pts.length} projected marks. ${canSelect?"Use the ray selector below to inspect individual stacks.":""}">
  <g stroke="#2d505b" stroke-width="1.25" fill="none">${net}</g>${dots}</svg>`;
}
function beyond(dim,side,secret,seen) {
  const a=dimensions(side,dim);
  const all=a.groups.reduce((c,g)=>c*BigInt(g.options)**BigInt(g.rays),1n);
  const formula=a.groups.filter(g=>g.options>1).map(g=>g.options+"<sup>"+fmt(g.rays)+"</sup>").join(" × ");
  return `<section class="ss-extra">
    <div class="ss-eyebrow">02 &nbsp; / &nbsp; Across dimensions</div>
    <h3>What survives in ${dim-1}D?</h3>
    <p>Look along the all-ones diagonal of a ${dim}D grid. Each shadow point records the differences between the first ${dim-1} coordinates and the last. Moving along that diagonal leaves every difference unchanged.</p>
    <div class="ss-actions">
    <label>Dimensions <select id="ss-dim">${opts(Array.from({length:11},(_,i)=>i+2),dim)}</select></label>
    <label>Sites per edge <select id="ss-side">${opts([2,3,4],side)}</select></label>
    ${btn("another","New pair trial")}</div>
    <div class="ss-metrics">${info("Full grid",fmt(a.full))}${info("Near faces only",fmt(a.face))}${info("Same shadow",fmt(a.face)+" marks")}</div>
    <h4>Which of those two sources did the lab pick?</h4>
    <p>Either one fits the image. Choose one yes/no question about the central ray. Can you identify the source with one bit?</p>
    <div class="ss-actions">${btn("first","Is the first site occupied?","",pressed(seen.includes("first")))}${btn("second","Is the second site occupied?","",pressed(seen.includes("second")))}</div>
    <p role="status" class="ss-cue">${seen.includes("first")?"First site occupied in both. ":""}${seen.includes("second")?(secret?"Second site occupied. Full grid.":"Second site empty. Near faces only.")+" One decisive bit distinguishes this pair.":"Two possibilities remain."}</p>
    <details><summary>Allow every nonempty stack in ${dim}D</summary>
      <p>The full grid and the near faces are two examples. If any nonempty subset on each ray is allowed, there are <b>${formula}</b> possible sources. Distinguishing them all with a fixed-length index takes <b>${fmt(bits(all))} bits</b>.</p>
      <ul>${a.groups.map(g=>`<li>${fmt(g.rays)} rays of length ${g.length} · ${g.options} patterns each</li>`).join("")}</ul>
      <p>For edge size n and dimension d, the number of rays H(n) = n<sup>d</sup> − (n−1)<sup>d</sup>. Set H(0) = 0. Exactly H(n−k+1) − H(n−k) rays have length k. Each has 2<sup>k</sup> − 1 patterns.</p>
    </details>
  </section>`;
}
export function mountShadowLab(root,{onNavigate}={}) {
  let n=4, rays,source,pick,order,trial,index,record,tilted,note,dim=3,side=4,pair,seen,view,serial=0;
  const resetPair=()=>{pair=Math.random()<0.5;seen=[];};
  function start(){
    rays=grid(n);source=mystery(rays);pick="";order=[];trial=null;record=null;
    index=0;tilted=false;note="";view="trial";serial++;resetPair();dim=3;side=n;
  }
  function draw(focus="") {
    const details=[...root.querySelectorAll("details[open]")].map(e=>e.querySelector("summary").textContent);
    const data=observe(rays,source,order);
    const s=solve(rays,data);
    const open=!!pick,locked=!!record;
    const shown=view==="source"?source:trial;
    const r=rays[index];
    const names={low:"Exactly "+rays.length,high:"Exactly "+n**3,unknown:"Cannot tell"};
    const board=`<div class="ss-frame">
      <div class="ss-line"><span>${tilted?(view==="source"?"Source":"Reconstruction"):"Observed shadow"}</span><span>${tilted?"15.23°":"0° · Diagonal"}</span></div>
      ${lattice(rays,n,shown,tilted?angle:0,index,data.count,open)}
      <div class="ss-line"><span>${tilted?total(shown)+" projected points":rays.length+" lit rays"} </span><span>${tilted?"[4, 2, 3]":"[1, 1, 1]"}</span></div>
      </div>`;
    const intro=`<div class="ss-side">
      <div class="ss-eyebrow">01 &nbsp; / &nbsp; Blind trial</div>
      <h3>How many points are in the source?</h3>
      <p>You see ${rays.length} marks on the screen. Each represents a line of sight through a ${n} × ${n} × ${n} grid with at least one point along that line. Each site can hold one point.</p>
      <p>What can you conclude from this view alone?</p>
      <div class="ss-answers">${Object.entries(names).map(([k,v],i)=>btn("pick-"+k,`<em>${"ABC"[i]}</em> ${v} <span>→</span>`)).join("")}</div>
      <small>Choose an answer to unlock the instruments.</small></div>`;
    function bench(){
      return `<div class="ss-side"><div class="ss-eyebrow">01 &nbsp; / &nbsp; Evidence</div>
      <h3 tabindex="-1" id="ss-result">${s.unique?"One possible source":s.min===s.max?"Count known, positions open":"More than one source fits"}</h3>
      <p>${pick==="unknown"?"Correct.":"You chose “"+names[pick]+"”."} The first view alone allows ${rays.length} to ${n**3} points.</p>
      <div class="ss-score" aria-live="polite"><small>Compatible sources</small><strong id="ss-count">${fmt(s.count)}</strong><div>${range(s)} points &nbsp; · &nbsp; ${s.bits} more bits to specify one</div></div>
      <h4>${locked?"Measurements used":"Add a measurement"}</h4>
      <div class="ss-tools">${probes.map(p=>btn("probe-"+p,`<b>${order.includes(p)?"✓ ":""}${labels[p]}</b><span>${hints[p]}</span>`,"", (order.includes(p)||locked?"disabled ":"")+pressed(order.includes(p)))).join("")}</div>
      ${!locked?btn("reveal",s.unique?"Compare with the source →":"Reveal the source →","ss-major"):""}
      </div>`;
    }
    function controls(){
      const options=s.choices[index];
      const readings=["count","near","far"].filter(p=>data[p]).map(p=>({count:"Size",near:"First depth",far:"Last depth"})[p]+" "+data[p][index]);
      return `<div class="ss-sub">
      <div class="ss-actions">${btn("flat","Shadow","",pressed(!tilted))}${btn("rotate","Tilt model","",pressed(tilted))}${locked?btn("compare",view==="source"?"View my model":"View source"):""}</div>
      <p>${tilted?(order.includes("tilt")?"The second shadow fixes every position.":view==="source"?"Revealed original.":"This is your proposed geometry."):(data.count?"Numbers give measured stack sizes. ":"")+"Select a mark to inspect its ray."}</p>
      <div class="ss-actions">
        <label>Ray <select id="ss-ray">${opts(rays.map((_,i)=>i+1),index+1)}</select></label>
        <small>Starts at ${coord(r.base)} · ${options.length} pattern${options.length===1?"":"s"}</small>
      </div>
      <small>${readings.length?readings.join(" · ")+" (depth starts at 0)":""}</small>
      <div class="ss-depths">${r.cells.map((c,d)=>`<div><strong>${depth(shown[index],d)?"●":"○"}</strong>${coord(c)}</div>`).join("")}</div>
      <small>${view==="source"?"Source":"Your model"} · ${total(shown)} points &nbsp; / &nbsp; ● filled &nbsp; ○ empty</small>
      ${locked?"":`<div class="ss-actions">${btn("cycle","Next pattern","",options.length===1?"disabled":"")}${btn("low","Model A · "+s.min)}${btn("high","Model B · "+s.max)}</div>
      <p>Try the two extremes or change one ray. Every offered pattern fits the measurements. A new measurement replaces any patterns it rules out.</p>`}
      </div>`;
    }
    function verdict(){
      const m=record.minimumFromStart,rest=record.minimumExtra;
      return `<section class="ss-extra"><div class="ss-eyebrow">Trial closed &nbsp; / &nbsp; Ground truth</div>
      <h3 id="ss-verdict" tabindex="-1">${record.trialMatch?"Your model matches.":"A different model also fit."} ${s.unique?"Recovery was unique.":"The evidence left alternatives."}</h3>
      <div class="ss-metrics">${info("Source",total(source)+" points")}${info("Your model",total(trial)+" points")}${info("Different rays",trial.filter((a,i)=>a!==source[i]).length)}</div>
      <p>${s.unique?"The solver reconstructed every site using only your observations.":"The solver withheld a unique reconstruction. After your measurements, one way to finish is <b>"+bundle(rest)+"</b>."}</p>
      <p>We checked subsets of the four instruments against this source. A shortest route from the original shadow uses <b>${m.length} measurement</b> (${bundle(m)}). Each instrument returns many readings. With depth instruments alone — <b>${bundle(record.depthOnlyFromStart)}</b>.</p>
      <details><summary>Inspect the evidence at each step</summary>
      <ol>${record.stages.map(t=>`<li>${labels[t.after]||"Initial shadow"} · ${fmt(t.count)} sources · ${range(t)} points · ${t.bits} bits</li>`).join("")}</ol></details>
      <div class="ss-actions">${btn("save","Download trial JSON","ss-major")}${btn("new","New mystery")}</div></section>`;
    }
    root.innerHTML=`<article class="ss-lab">
      <header><div class="ss-eyebrow"><i></i>Crimson University &nbsp; / &nbsp; Logos Invariant &nbsp; / &nbsp; Geometry</div>
      <h2>The Shadow <span>and the</span> Source</h2>
      <p>Can you reconstruct a hidden object from its shadow? Find the least extra information you need.</p></header>
      <div class="ss-bar"><label>Grid <select id="ss-size">${opts([2,3,4],n)}</select> per edge</label>
      ${btn("new","New mystery")}${onNavigate?btn("logos","Logos T112 ↗"):""}</div>
      <div class="ss-layout"><div>${board}${open?controls():""}</div>${open?bench():intro}</div>
      ${locked?verdict():""}
      ${open?`<details class="ss-proof"><summary>Why ${rays.length} marks can hide ${n**3} points</summary>
        <p>A full grid and just its three near faces cast identical shadows. Subtract the smallest coordinate of each point from all three coordinates to find the first site on its ray. This collapses ${n}³ points to ${n}³ − ${n-1}³ = ${rays.length} marks. Both sources also have the same first depths.</p>
        <p>Each ray of length k permits 2<sup>k</sup> − 1 nonempty patterns. Multiply the remaining choices across rays. The bits shown are the minimum fixed-length binary digits needed to index those choices, rounded up.</p>
        <p>Even a stack size and two endpoints can leave a gap. On a four-site ray, ●●○● and ●○●● both have three points and the same endpoints.</p>
        <p>The second camera looks along (4, 2, 3). Two sites collide only if their difference is a nonzero integer multiple of that vector. The grid spans at most three steps in x, so this is impossible. The solver compares exact coordinate pairs (7x − 11y − 2z, x + y − 2z), independent of screen pixels. Real cameras may lose detail.</p>
      </details>
      ${beyond(dim,side,pair,seen)}
      <section class="ss-extra"><div class="ss-eyebrow">03 &nbsp; / &nbsp; The Logos connection</div><h3>19, 37 and the star</h3>
      <p>Three sites per edge give 3³ − 2³ = 19 marks. Four give 4³ − 3³ = 37. The Logos Star diagram combines seven groups of 37 and six of 19 to make 373. Also, 19 × 37 = 703, the 37th triangular number. In the Genesis construction, 37 × 73 = 2,701, the 73rd triangular number.</p>
      <p>The arithmetic is exact. The experiment tests what survives projection. It cannot establish authorial intent or recover a personal identity from a picture.</p></section>`:""}
      <details class="ss-proof"><summary>Replay a saved trial</summary><p>Recompute a trial locally from its JSON file. A match checks internal consistency only. Nothing is uploaded.</p>
      <input aria-label="Load trial JSON" id="ss-replay" type="file" accept=".json,application/json"><p role="status" id="ss-note">${note}</p></details>
      </article>`;
    root.querySelectorAll("details").forEach(e=>{e.open=details.includes(e.querySelector("summary").textContent);});
    if(focus)root.querySelector(focus)?.focus({preventScroll:!["#ss-verdict","#ss-result"].includes(focus)});
    if(focus==="#ss-result" || focus==="#ss-verdict"){
      const el=root.querySelector(focus);
      const top=el.getBoundingClientRect().top;
      if(top<barHeight()||top>innerHeight-180) el.scrollIntoView({block:"center"});
    }
  }
  const barHeight=()=>Math.ceil(document.querySelector(".cos-topbar")?.getBoundingClientRect().height||0)+10;
  function showLab(){
    const el=root.querySelector(".ss-lab");
    el.style.scrollMarginTop=barHeight()+"px";
    el.scrollIntoView({block:"start"});
  }
  function click(e){
    const marker=e.target.closest("[data-ray]");
    if(marker){index=Number(marker.dataset.ray);draw();return;}
    const a=e.target.closest("[data-do]")?.dataset.do;
    if(!a)return;
    let focus='[data-do="'+a+'"]';
    if(a==="logos"){onNavigate("#t112-lab");return;}
    if(a==="new"){start();draw("#ss-size");showLab();return;}
    if(a.startsWith("pick-") && !pick){
      pick=a.slice(5); trial=solve(rays).low.slice();focus="#ss-result";
    } else if(!pick)return;
    if(a.startsWith("probe-") && !record && !order.includes(a.slice(6))){
      order.push(a.slice(6));
      const sol=solve(rays,observe(rays,source,order));
      trial=trial.map((m,i)=>sol.choices[i].includes(m)?m:sol.low[i]);
      if(a==="probe-tilt")tilted=true;
      focus="#ss-result";
    }
    if(["cycle","low","high"].includes(a)&&!record){
      const s=solve(rays,observe(rays,source,order)),options=s.choices[index];
      if(a==="cycle")trial[index]=options[(options.indexOf(trial[index])+1)%options.length];
      else trial=s[a].slice();
      tilted=true;
    }
    if(a==="reveal"&&!record){
      record=receipt(n,source,pick,order,trial);tilted=true;view="source";focus="#ss-verdict";
    }
    if(a==="save"&&record){exportJson("shadow-source-"+n+"-cube.json",record);return;}
    if(a==="compare") {view=view==="source"?"trial":"source";tilted=true;}
    if(a==="rotate"||a==="flat")tilted=a==="rotate";
    if(a==="another")resetPair();
    if(["first","second"].includes(a)&&!seen.includes(a))seen.push(a);
    draw(focus);
    if(tilted && ["rotate","probe-tilt","high","low"].includes(a) && !matchMedia("(prefers-reduced-motion: reduce)").matches){
      const theta=angle*Math.PI/180, factor=138/(n-1);
      const shown=view==="source"?source:trial;
      for(const ray of rays.keys()){
        const nodes=root.querySelectorAll('[data-ray="'+ray+'"]');
        rays[ray].cells.filter((c,d)=>depth(shown[ray],d)).forEach(([x,y,z],i)=>{
          const u=(x-y)/Math.sqrt(2),v=(x+y-2*z)/Math.sqrt(6),w=(x+y+z-1.5*(n-1))/Math.sqrt(3);
          const keys=Array.from({length:16},(_,j)=>{
            const t=theta*j/15;
            return {transform:`translate(${225+factor*(u*Math.cos(t)-w*Math.sin(t))}px, ${155+factor*v}px)`};
          });
          nodes[i].animate(keys,{duration:560,easing:"ease-in-out"});
        });
      }
    }
  }
  async function change(e){
    const {id,value,files}=e.target;
    if(id==="ss-size"){n=Number(value);start();}
    else if(id==="ss-ray")index=Number(value)-1;
    else if(id==="ss-dim"){dim=Number(value);resetPair();}
    else if(id==="ss-side"){side=Number(value);resetPair();}
    else if(id==="ss-replay"){
      if(!files?.length)return;
      const token=serial;
      let msg;
      try {
        if(files[0].size>32768)throw Error();
        const v=verify(JSON.parse(await files[0].text()));
        msg="Replay passed · "+v.n+"³ grid · "+total(v.source)+" points · "+fmt(v.stages.at(-1).count)+" compatible sources at reveal.";
      } catch {msg="Replay failed. Select an unmodified trial file from this version.";}
      if(token===serial){note=msg;root.querySelector("#ss-note").textContent=msg;}
      return;
    } else return;
    draw("#"+id);
  }
  root.addEventListener("click",click);root.addEventListener("change",change);
  start();draw();
  if(onNavigate)showLab();
  return {destroy(){serial++;root.removeEventListener("click",click);root.removeEventListener("change",change);root.replaceChildren();}};
}
