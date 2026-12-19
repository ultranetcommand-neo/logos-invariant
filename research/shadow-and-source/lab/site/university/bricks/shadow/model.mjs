// All inference uses integer rays and integer image coordinates. No pixel tolerances.
export const probes = ["count", "near", "far", "tilt"];
export const version = "shadow-source-v1";
export const weight = m => m.toString(2).split("1").length-1;
export const depth = (m,i) => (m>>i)&1;
export const capacity = r => (1<<r.cells.length)-1;
export const total = source => source.reduce((a,m)=>a+weight(m),0);
export const bits = c => c===1n ? 0 : (c-1n).toString(2).length;
export const angle = Math.acos(9/Math.sqrt(87))*180/Math.PI;
export const key = ([x,y,z]) => [7*x-11*y-2*z,x+y-2*z].join(",");
const requireValid = b => { if(!b) throw Error("Invalid experiment"); };
const list = n => Array.from({length:n},(_,i)=>i);
export function grid(n) {
  requireValid([2,3,4].includes(n));
  const rays=[];
  for (let z=0; z<n; z++) for(let y=0; y<n; y++) for(let x=0; x<n; x++) {
    if(Math.min(x,y,z)!==0) continue;
    const cells = list(n-Math.max(x,y,z)).map(i=>[x+i,y+i,z+i]);
    rays.push({base:[x,y,z],cells});
  }
  return rays;
}
export function mystery(rays) {
  return rays.map(r=>1+Math.floor(Math.random()*capacity(r)));
}
export function points(rays,source) {
  return rays.flatMap((r,i)=>r.cells.filter((_,d)=>depth(source[i],d)));
}
const features = {
  count:weight, near:m=>Math.log2(m & -m), far:m=>Math.floor(Math.log2(m))
};
export function observe(rays,source,chosen) {
  requireValid(Array.isArray(source) && source.length===rays.length && rays.every((r,i)=>
    Number.isInteger(source[i]) && source[i]>0 && source[i]<=capacity(r)));
  const data={};
  for(const p of chosen) {
    requireValid(probes.includes(p));
    data[p]=p==="tilt" ? points(rays,source).map(key).sort() : source.map(features[p]);
  }
  return data;
}
// The only prior is one or more points on each ray. No access to the hidden source.
export function solve(rays,data={}) {
  const image = data.tilt && new Set(data.tilt);
  if(image) {
    const possible=new Set(rays.flatMap(r=>r.cells.map(key)));
    requireValid(image.size===data.tilt.length && [...image].every(k=>possible.has(k)));
  }
  const choices=rays.map((r,i)=>{
    const options=list(capacity(r)).map(j=>j+1).filter(m=>
      Object.entries(features).every(([p,f])=>!data[p] || data[p][i]===f(m)) &&
      (!image || r.cells.every((c,d)=>image.has(key(c))===Boolean(depth(m,d)))));
    requireValid(options.length>0);
    return options.sort((a,b)=>weight(a)-weight(b)||a-b);
  });
  const low=choices.map(a=>a[0]), high=choices.map(a=>a.at(-1));
  const count=choices.reduce((p,a)=>p*BigInt(a.length),1n);
  return {choices, low, high, min:total(low), max:total(high), count:count.toString(),
    bits:bits(count), unique:count===1n ? low : null};
}
export function minimum(rays,source,allowTilt=true,already=[]) {
  const avail=probes.filter(p=>!already.includes(p) && (allowTilt||p!=="tilt"));
  const sets=list(1<<avail.length).map(mask=>avail.filter((p,j)=>depth(mask,j)))
    .sort((a,b)=>a.length-b.length);
  return sets.find(s=>solve(rays,observe(rays,source,[...already,...s])).unique) ?? null;
}
export function dimensions(n,d) {
  requireValid([2,3,4].includes(n) && Number.isInteger(d) && d>=2 && d<=12);
  const H = s => s>0 ? s**d-(s-1)**d : 0;
  const groups = list(n).map(i=>({length:i+1,rays:H(n-i)-H(n-i-1),options:(2<<(i))-1}));
  return {full:n**d,face:H(n),groups};
}
export function receipt(n,source,pick,order,attempt) {
  const rays=grid(n);
  requireValid(["low","high","unknown"].includes(pick) && Array.isArray(order) &&
    order.length<=probes.length && new Set(order).size===order.length);
  const data=observe(rays,source,order);
  const stages=list(order.length+1).map(i=>{
    const {count,min,max,bits}=solve(rays,observe(rays,source,order.slice(0,i)));
    return {after:order[i-1]||"shadow",count,min,max,bits};
  });
  requireValid(JSON.stringify(observe(rays,attempt,order))===JSON.stringify(data));
  const solved=solve(rays,data);
  return {version,n,model:"All diagonal rays lit. Ray order z, y, x with x fastest. Bit 0 is nearest.",
    direction:[1,1,1],tiltedDirection:[4,2,3],source,pick,order,attempt,data,stages,
    points:points(rays,source),trialMatch:attempt.every((m,i)=>source[i]===m),
    recovered:solved.unique,minimumFromStart:minimum(rays,source),depthOnlyFromStart:minimum(rays,source,false),
    minimumExtra:minimum(rays,source,true,order)};
}
export function verify(payload) {
  const {n,source,pick,order,attempt}=payload;
  const rebuilt=receipt(n,source,pick,order,attempt);
  requireValid(JSON.stringify(rebuilt)===JSON.stringify(payload));
  return rebuilt;
}
