/* Contact graph from the sequencer. No rim geometry inferred. */
(function initPip() {
  const pipEl  = document.getElementById("pip");
  const pipC   = document.getElementById("pipCanvas");
  if (!pipEl || !pipC) return;
  const pipCtx = pipC.getContext("2d");
  const pipLbl = document.getElementById("pipLabel");
  let key = "", worker = null, timer;
  let pipAngle = 0.6;
  let pipIso   = null;
  let pipTilt  = 0.42;
  const cache = new Map();
  const COL_P = [255, 38, 38];
  const COL_N = [47, 107, 255];

  pipEl.addEventListener("click", () => {
    if (!pipIso) return;
    window.open(`nuclear-packing-sequencer.html#Z=${pipIso.Z}&A=${pipIso.A}`, "_blank");
  });
  window.__pipSetIso = function(iso) {
    const next = iso ? iso.Z + "," + iso.A : "";
    if (next === key) return;
    pipIso = iso;
    key = next;
    clearTimeout(timer);
    if (worker) worker.terminate();
    worker = null;
    if (pipLbl) pipLbl.textContent = iso
      ? `${iso.sym}-${iso.A} · contact graph`
      : "hover an isotope";
    if (!iso || cache.has(key)) return;
    timer = setTimeout(() => {
      const finish = data => {
        if (next !== key) return;
        cache.set(next,data);
        if (worker) worker.terminate();
        worker = null;
      };
      try {
        worker = new Worker("js/pip-worker.js");
        worker.onmessage = event => finish(event.data);
        worker.onerror = () => finish({error:"preview unavailable"});
        worker.postMessage({Z:iso.Z,A:iso.A});
      } catch {
        finish({error:"preview unavailable"});
      }
    },120);
  };

  function pipProj(v, cx, cy, scl, sinA, cosA) {
    const rx = v[0]*cosA - v[2]*sinA;
    const ry = v[1];
    const rz = v[0]*sinA + v[2]*cosA;
    const sinT=Math.sin(pipTilt), cosT=Math.cos(pipTilt);
    const ry2 = ry*cosT - rz*sinT;
    const rz2 = ry*sinT + rz*cosT;
    return {sx:cx+rx*scl, sy:cy-ry2*scl, dz:rz2};
  }

  function drawPip() {
    requestAnimationFrame(drawPip);
    pipAngle += 0.008;
    const dpr = window.devicePixelRatio || 1;
    const pw = pipEl.clientWidth || 220, ph = pipEl.clientHeight || 150;
    if (pipC.width !== Math.floor(pw*dpr) || pipC.height !== Math.floor(ph*dpr)) {
      pipC.width = Math.floor(pw*dpr); pipC.height = Math.floor(ph*dpr);
    }
    pipCtx.setTransform(dpr,0,0,dpr,0,0);
    pipCtx.fillStyle = "#050508";
    pipCtx.fillRect(0,0,pw,ph);

    const iso = pipIso;
    if (!iso) {
      pipCtx.font = "11px 'Segoe UI',sans-serif";
      pipCtx.fillStyle = "rgba(180,170,150,0.55)";
      pipCtx.textAlign = "center";
      pipCtx.fillText("hover an isotope", pw/2, ph/2-6);
      pipCtx.fillText("click → packing sequencer", pw/2, ph/2+10);
      return;
    }

    const graph = cache.get(key);
    const nuc = graph?.nodes;
    if (!nuc || !nuc.length) {
      pipCtx.font = "11px 'Segoe UI',sans-serif";
      pipCtx.fillStyle = "rgba(180,170,150,0.55)";
      pipCtx.textAlign = "center";
      pipCtx.fillText(graph?.error ? "no contact model" : "building contacts…", pw/2, ph/2);
      return;
    }

    const cx = pw/2, cy = ph/2 - 4;
    let maxR = 0;
    for (const n of nuc) maxR = Math.max(maxR, Math.hypot(n.pos[0], n.pos[1], n.pos[2]));
    const scl = Math.min(pw, ph) * 0.38 / (maxR + graph.radius * 1.4);
    const sinA = Math.sin(pipAngle), cosA = Math.cos(pipAngle);

    const spread = Math.min(pw, ph) * 0.34;
    const shg = pipCtx.createRadialGradient(cx+spread*0.45, cy+spread*0.7, spread*0.08, cx+spread*0.45, cy+spread*0.7, spread*0.95);
    shg.addColorStop(0, "rgba(0,0,0,0.45)"); shg.addColorStop(1, "transparent");
    pipCtx.save(); pipCtx.translate(cx+spread*0.45, cy+spread*0.7); pipCtx.scale(1, 0.38); pipCtx.translate(-(cx+spread*0.45), -(cy+spread*0.7));
    pipCtx.beginPath(); pipCtx.arc(cx+spread*0.45, cy+spread*0.7, spread*0.95, 0, Math.PI*2);
    pipCtx.fillStyle = shg; pipCtx.fill(); pipCtx.restore();

    if (graph.edges) {
      pipCtx.strokeStyle = "rgba(68,238,187,0.28)";
      pipCtx.lineWidth = 0.8;
      for (const [i,j] of graph.edges) {
        const a = pipProj(nuc[i].pos, cx, cy, scl, sinA, cosA);
        const b = pipProj(nuc[j].pos, cx, cy, scl, sinA, cosA);
        pipCtx.beginPath(); pipCtx.moveTo(a.sx, a.sy); pipCtx.lineTo(b.sx, b.sy); pipCtx.stroke();
      }
    }

    const drawn = nuc.map(n => {
      const pr = pipProj(n.pos, cx, cy, scl, sinA, cosA);
      return {n, ...pr};
    }).sort((a,b) => a.dz - b.dz);

    for (const o of drawn) {
      const col = o.n.type === "p" ? COL_P : COL_N;
      pipCtx.beginPath();
      pipCtx.arc(o.sx,o.sy,Math.max(1.4,Math.min(5,scl*graph.radius*0.55)),0,2*Math.PI);
      pipCtx.fillStyle = `rgb(${col.join(",")})`;
      pipCtx.fill();
    }

    pipCtx.font = "10px 'Segoe UI',sans-serif";
    pipCtx.fillStyle = "rgba(226,208,180,0.45)";
    pipCtx.textAlign = "left";
    pipCtx.fillText("p red · n blue", 6, 12);
  }

  drawPip();
})();
