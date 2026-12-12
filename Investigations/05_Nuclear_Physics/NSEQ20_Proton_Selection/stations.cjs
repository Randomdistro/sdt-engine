// Compare fresh builds with persistent abstract contact graphs. No spatial fit.
'use strict';
const assert = require('node:assert/strict');
const path = require('node:path');
global.window = global;
for (const name of ['nuclear-inputs','traction-gear-engine'])
  require(path.resolve('Release/HTML_SDT_Website/js',name+'.js'));
const T = SDT_TRACTION_GEAR;

function graph(types,edges) {
  const adj = types.map(()=>new Set());
  for (const {a,b} of edges) {
    assert(types[a] !== types[b] && !adj[a].has(b));
    adj[a].add(b);
    adj[b].add(a);
  }
  const visited = new Set([0]);
  for (const i of visited) for (const j of adj[i]) visited.add(j);
  assert.equal(visited.size,types.length);
  assert(adj.every(v=>v.size<=3));
  return adj;
}
function signature(types,adj) {
  return types.map((t,i)=>t+adj[i].size).sort().join(',');
}
function neighbourhood(types,adj) {
  return types.map((t,i)=>t+adj[i].size+'-'+[...adj[i]].map(j=>adj[j].size).sort().join('')).sort().join(',');
}
function examine(m,z) {
  const types = m.nodes.map(n=>n.type);
  assert.equal(types.filter(t=>t==='p').length,z);
  assert.equal(types.filter(t=>t==='n').length,50);
  const adj = graph(types,m.contacts);
  const ts = m.modules.filter(u=>u.kind==='triton');
  assert.equal(ts.length,50-z);
  const candidates = [];
  let blocked = 0;
  for (const t of ts) {
    const ends = t.nodes.filter(i=>types[i]==='n');
    const p = t.nodes.find(i=>types[i]==='p');
    assert(ends.length===2 && ends.every(i=>adj[p].has(i)));
    const before = candidates.length;
    for (const a of ends) {
      if (adj[a].size===3) continue;
      const b = types.length;
      const next = [...types,'p'];
      const g = graph(next,[...m.contacts,{a,b}]);
      // The old p-a contact remains as an intermodule bridge.
      const pairs = [[p,ends.find(i=>i!==a)],[b,a]];
      assert(pairs.every(([i,j])=>g[i].has(j)));
      const modules = [...m.modules.filter(u=>u!==t).map(u=>u.nodes),...pairs];
      assert.deepEqual(modules.flat().sort((i,j)=>i-j),next.map((_,i)=>i));
      candidates.push({sig:signature(next,g),local:neighbourhood(next,g)});
    }
    if (before===candidates.length) blocked++;
  }
  return {edges:m.contacts.length,blocked,candidates,sig:signature(types,adj),local:neighbourhood(types,adj)};
}
assert.throws(()=>graph(['p','p'],[{a:0,b:1}]));
assert.throws(()=>graph(['p','n'],[]));
console.log('COMPUTED',T.version,'N=50. Comparisons refer to the preceding row.');
console.log('Z edges blocked_T available_ends delta_edges degree_matches neighbourhood_matches');
let prev;
for (let z=26;z<=50;z++) {
  let m;
  try { m=T.buildNuclide(z,50+z,{Rp:SDT_NUCLEAR_INPUTS.protonRadiusFm}); }
  catch(e) {
    if (!/^no contact-safe .* placement/.test(e.message)) throw e;
    console.log(z,e.message);
    prev=undefined;
    continue;
  }
  const r=examine(m,z);
  console.log(z,r.edges,r.blocked,r.candidates.length,prev ? r.edges-prev.edges : '-',
    prev ? prev.candidates.filter(s=>s.sig===r.sig).length : '-',
    prev ? prev.candidates.filter(s=>s.local===r.local).length : '-');
  prev=r;
}
