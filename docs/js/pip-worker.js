// Compute contacts off the UI thread. No synthetic ring orientations.
importScripts('nuclear-inputs.js','traction-gear-engine.js');
self.onmessage = ({data:{Z,A}}) => {
  try {
    const model = self.SDT_TRACTION_GEAR.buildNuclide(Z,A,{
      Rp:self.SDT_NUCLEAR_INPUTS.protonRadiusFm, skipObservableLedger:true
    });
    self.postMessage({
      nodes:model.nodes.map(({type,pos})=>({type,pos})),
      edges:model.contacts.map(({a,b})=>[a,b]),
      radius:model.Rp
    });
  } catch (error) {
    self.postMessage({error:error.message});
  }
};
