// Independent replay from the published integer directions and parent coordinates.
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
global.window=global;
for(const file of ['nuclear-inputs','traction-gear-engine'])
  require(path.resolve('Release/HTML_SDT_Website/js',file+'.js'));
const Rp=SDT_NUCLEAR_INPUTS.protonRadiusFm;
const m=SDT_TRACTION_GEAR.buildNuclide(27,77,{Rp});
const rows=fs.readFileSync(path.join(__dirname,'frozen.txt'),'utf8').trim().split(/\r?\n/).slice(2);
const pending=m.modules.filter(u=>u.kind==='triton').map(u=>u.nodes);
assert.equal(rows.length,pending.length);
const xyz=m.nodes.map(n=>n.pos.map(x=>x/(2*Rp)));
const expected=new Set(m.contacts.map(e=>Math.max(e.a,e.b)*100+Math.min(e.a,e.b)));
for(const row of rows) {
  const [z,A,p,n,a,b,x,y,w,E]=row.split(/\s+/).map(Number);
  assert.deepEqual([A,z,b],[xyz.length+1,xyz.length-49,xyz.length]);
  const triton=pending.shift();
  assert.deepEqual([p,n,a].sort((u,v)=>u-v),[...triton].sort((u,v)=>u-v));
  assert.equal(m.nodes[p].type,'p');
  assert.equal(m.nodes[n].type+m.nodes[a].type,'nn');
  const r=Math.sqrt(x*x+y*y+w*w);
  xyz.push([x,y,w].map((q,k)=>xyz[a][k]+q/r));
  expected.add(100*b+a);
  assert.equal(expected.size,E);
}
assert.equal(xyz.length,100);
let gap=Infinity;
for(let i=0;i<100;i++) for(let j=0;j<i;j++) {
  const sq=xyz[i].reduce((s,x,k)=>s+(x-xyz[j][k])**2,0);
  if(expected.has(100*i+j)) assert(Math.abs(sq-1)<1e-10);
  else gap=Math.min(gap,Math.sqrt(sq)-1);
}
assert(gap*2*Rp>1e-7);
console.log('COMPUTED pairs 4950, contacts',expected.size,'minimum noncontact clearance (fm)',gap*2*Rp);
