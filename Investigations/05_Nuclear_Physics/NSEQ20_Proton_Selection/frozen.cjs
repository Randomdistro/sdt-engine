// Exploratory static witnesses. Run at repository root.
'use strict';
const assert=require('node:assert/strict');
const path=require('node:path');
global.window=global;
for (const name of ['nuclear-inputs','traction-gear-engine'])
  require(path.resolve('Release/HTML_SDT_Website/js',name+'.js'));
const Rp=SDT_NUCLEAR_INPUTS.protonRadiusFm, diameter=2*Rp, tol=1e-7;
const dist=(a,b)=>Math.hypot(...a.map((x,i)=>x-b[i]));
const key=(a,b)=>[Math.min(a,b),Math.max(a,b)].join(',');
const dirs=[];
for(let x=-1;x<=1;x++) for(let y=-1;y<=1;y++) for(let z=-1;z<=1;z++)
  if(x||y||z) dirs.push([x,y,z]);
function verify(nodes,edges) {
  const adj=nodes.map(()=>[]);
  const found=new Set();
  for(let i=0;i<nodes.length;i++) for(let j=0;j<i;j++) {
    const r=dist(nodes[i].pos,nodes[j].pos);
    assert(r>=diameter-tol);
    if(r>diameter+tol) continue;
    assert.notEqual(nodes[i].type,nodes[j].type);
    adj[i].push(j); adj[j].push(i);
    found.add(key(i,j));
  }
  assert.deepEqual(found,edges);
  assert(adj.every(a=>a.length<=3));
  const seen=new Set([0]);
  for(const i of seen) for(const j of adj[i]) seen.add(j);
  assert.equal(seen.size,nodes.length);
  return adj;
}
const toy=[{pos:[0,0,0],type:'n'},{pos:[diameter,0,0],type:'p'}];
verify(toy,new Set(['0,1']));
assert.throws(()=>verify([...toy,toy[0]],new Set(['0,1'])));
assert.throws(()=>verify(toy,new Set()));
const {nodes,contacts,modules}=SDT_TRACTION_GEAR.buildNuclide(27,77,{Rp});
const edges=new Set(contacts.map(e=>key(e.a,e.b)));
let adj=verify(nodes,edges);
console.log('COMPUTED Co-77 frozen centres. IDs start at zero. Direction triples before normalization.');
console.log('Z A old_p retained_n selected_n new_p dx dy dz contacts');
for(const t of modules.filter(u=>u.kind==='triton')) {
  const p=t.nodes.find(i=>nodes[i].type==='p');
  const ends=t.nodes.filter(i=>nodes[i].type==='n');
  let placed=false;
  for(const a of ends) {
    if(adj[a].length===3) continue;
    for(const dir of dirs) {
      const pos=nodes[a].pos.map((x,i)=>x+diameter*dir[i]/Math.hypot(...dir));
      if(nodes.some((n,i)=>i!==a && dist(pos,n.pos)<=diameter+tol)) continue;
      const b=nodes.length, other=ends.find(i=>i!==a);
      nodes.push({type:'p',pos});
      edges.add(key(a,b));
      adj=verify(nodes,edges);
      assert(adj[p].includes(other) && adj[p].includes(a) && adj[a].includes(b));
      t.kind='deuteron'; t.nodes=[p,other];
      modules.push({kind:'deuteron',nodes:[b,a]});
      const z=nodes.length-50;
      assert.deepEqual(modules.flatMap(u=>u.nodes).sort((i,j)=>i-j),nodes.map((_,i)=>i));
      assert.equal(modules.filter(u=>u.kind==='deuteron').length,2*z-52);
      assert.equal(modules.filter(u=>u.kind==='triton').length,50-z);
      console.log(z,nodes.length,p,other,a,b,...dir,edges.size);
      placed=true;
      break;
    }
    if(placed) break;
  }
  if(!placed) { console.log('Stopped at triton',t.nodes); break; }
}
