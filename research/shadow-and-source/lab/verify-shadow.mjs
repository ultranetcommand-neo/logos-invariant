import assert from "node:assert/strict";
import { grid,dimensions,observe,solve,minimum,receipt,verify,key,capacity,probes } from "./site/university/bricks/shadow/model.mjs";
const r=grid(2);
const images=[];
for(let state=0;state<256;state++) {
  const filled=new Set();
  const masks=r.map(ray=>ray.cells.reduce((m,[x,y,z],i)=>{
    if((state>>(4*z+2*y+x))&1){filled.add([x-z,y-z].join());return m+(1<<i);}
    return m;
  },0));
  if(filled.size===7) images.push(masks);
}
assert.equal(images.length,3);
let runs=0;
for(const src of images) for(let j=0;j<16;j++){
  const use=probes.filter((_,i)=>(j>>i)&1);
  const obs=observe(r,src,use);
  const pool=images.filter(m=>JSON.stringify(observe(r,m,use))===JSON.stringify(obs));
  const s=solve(r,obs);
  assert.equal(Number(s.count),pool.length);
  assert.deepEqual(s.unique,pool.length===1?src:null);
  runs++;
}
for (let n=2;n<=4;n++){
  const rays=grid(n),cells=rays.flatMap(x=>x.cells);
  assert.equal(cells.length,n**3);
  assert.equal(new Set(cells.map(key)).size,n**3);
  assert.equal(new Set(cells.map(c=>c.join())).size,n**3);
  const s=solve(rays);
  assert.equal(s.min,[7,19,37][n-2]);
  assert.equal(s.max,n**3);
  assert.equal(s.count,["3","5103","937852533135"][n-2]);
  assert.equal(s.bits,[2,13,40][n-2]);
  assert.deepEqual(observe(rays,s.low,["near"]),observe(rays,s.high,["near"]));
  for(let t=0;t<24;t++){
    const src=rays.map((r,i)=>1+(13*i+t)%capacity(r));
    for(let j=0;j<16;j++){
      const use=probes.filter((_,i)=>(j>>i)&1);
      const obs=observe(rays,src,use);
      const sol=solve(rays,obs);
      for (const m of [sol.low,sol.high]) assert.deepEqual(observe(rays,m,use),obs);
      assert.ok(sol.choices.every((a,i)=>a.includes(src[i])));
      if(use.includes("tilt")||sol.unique)assert.deepEqual(sol.unique,src);
      runs++;
    }
  }
  for(let d=2;d<=12;d++){
    const {full,face,groups}=dimensions(n,d);
    assert.equal(groups.reduce((s,g)=>s+g.length*g.rays,0),full);
    assert.equal(groups.reduce((s,g)=>s+g.rays,0),face);
    assert.equal(face,n**d-(n-1)**d);
  }
}
const rays=grid(4),a=rays.map(()=>1),b=a.slice();a[0]=11;b[0]=13;
const obs=observe(rays,a,probes.slice(0,3));
assert.deepEqual(obs,observe(rays,b,probes.slice(0,3)));
assert.equal(solve(rays,obs).count,"2");
assert.equal(minimum(rays,a,false),null);
assert.deepEqual(minimum(rays,a),['tilt']);
assert.throws(()=>solve(rays,{tilt:["0,0","bogus"]}));
const doc=receipt(4,a,"unknown",probes.slice(0,3),b);
assert.deepEqual(verify(JSON.parse(JSON.stringify(doc))),doc);
assert.equal(doc.trialMatch,false);
assert.throws(()=>verify({...doc,trialMatch:true}));
assert.throws(()=>verify({...doc,points:[]}));
assert.throws(()=>verify({...doc,source:[0]}));
assert.throws(()=>verify({...doc,n:10000}));
console.log(runs+" source and instrument cases passed, all 33 size and dimension pairs passed. Tamper rejected.");
