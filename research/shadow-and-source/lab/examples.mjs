// Generate synthetic cases with the actual v1 model. Without --write, verify the supplied files.
import {grid, receipt, verify, capacity, dimensions, bits} from "./site/university/bricks/shadow/model.mjs";
import {readFileSync,writeFileSync,mkdirSync} from "node:fs";
import assert from "node:assert/strict";
const write=process.argv.includes("--write");
const root=new URL("./examples/",import.meta.url);
if(write)mkdirSync(root,{recursive:true});
function check(name,data){
  const file=new URL(name,root);
  if(write)writeFileSync(file,data);
  assert.equal(readFileSync(file,"utf8").replaceAll("\r\n","\n"),data);
}
const rays=grid(4), faces=rays.map(()=>1), full=rays.map(capacity);
const a=[11,...faces.slice(1)], b=[13,...faces.slice(1)];
const depths=["count","near","far"];
for(const [file,src,obs,trial] of [
 ["01-shadow-only",full,[],faces],
 ["02-same-depths",a,depths,b],
 ["03-second-view",a,[...depths,"tilt"],a],
 ["04-correct-guess",faces,[],faces]
]){
  const doc=receipt(4,src,"unknown",obs,trial);
  check(file+".json",JSON.stringify(doc,null,2)+"\n");
  const v=verify(JSON.parse(readFileSync(new URL(file+".json",root),"utf8")));
  console.log(file, "remaining", v.stages.map(s=>s.count).join(" -> "), "match",v.trialMatch, "unique",!!v.recovered);
}
let rows=["edge,dimension,full_points,diagonal_marks,hidden_if_full,rays_length_1,rays_length_2,rays_length_3,rays_length_4,index_bits"];
for(let n=2;n<=4;n++)for(let d=2;d<=12;d++){
  const g=dimensions(n,d);
  const c=g.groups.reduce((p,r)=>p*BigInt(r.options)**BigInt(r.rays),1n);
  const lengths=[1,2,3,4].map(j=>g.groups[j-1]?.rays||0);
  rows.push([n,d,g.full,g.face,g.full-g.face,...lengths,bits(c)].join(","));
}
check("dimensions.csv",rows.join("\n")+"\n");
const bad=JSON.parse(readFileSync(new URL("02-same-depths.json",root),"utf8"));
bad.trialMatch=true;
assert.throws(()=>verify(bad));
console.log("PASS · 4 synthetic trials, 33 dimension rows, edited verdict rejected.");
