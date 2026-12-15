  const say = (node, msg, warn) => { node.textContent = msg; node.className = "status" + (warn ? " warn" : ""); };
  const wire = (bSave, status, name, data) => bSave.addEventListener("click", async () => {
    bSave.disabled = true; say(status, t.working);
    try{
      if(window.claude && window.claude.use){
        const dl = await window.claude.use("downloads");
        if(!dl) throw {code: "unavailable"};
        await dl.save({filename: name, data});
      } else {
        const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([data], {type: "text/markdown;charset=utf-8"})); a.download = name;
        document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 10000);
      }
      say(status, t.savedMd);
    }catch(e){ say(status, e && e.code === "declined" ? t.declined : t.nosave, !(e && e.code === "declined")); }
    bSave.disabled = false;
  });
  if(st.ret){
    // Partial stop: only a backup copy of the answers. Sending comes at the very end.
    const c0 = el("section", "card");
    c0.append(el("span", "tag", t.p0Tag), el("h3", null, t.p0H), el("p", null, t.p0P));
    const a0 = el("div", "actions"), b0 = el("button", "btn", t.p0Btn); b0.type = "button"; b0.id = "save";
    const s0 = el("div", "status"); s0.id = "status"; s0.setAttribute("role", "status");
    a0.append(b0); c0.append(a0, s0); main.append(c0);
    wire(b0, s0, fileName("md").replace("cuestionario-", "respuestas-"), buildMd(true));
    return;
  }
  // Send the text (instructions for the AI + answers) to Christian by WhatsApp
  const WA = "https://wa.me/34602877115?text=";
  const c1 = el("section", "card");
  c1.append(el("span", "tag", t.p1Tag), el("h3", null, t.p1H), el("p", null, t.p1P));
  const a1 = el("div", "actions"), aWa = el("a", "btn wa", t.p1Btn); aWa.id = "wa"; aWa.target = "_blank"; aWa.rel = "noopener";
  // wa.me links cut long messages, so the link carries the full text only when it is short
  const short = md.length <= 1800;
  aWa.href = WA + encodeURIComponent(short ? md : t.waMsg);
  const status = el("div", "status"); status.id = "status"; status.setAttribute("role", "status");
  a1.append(aWa); c1.append(a1, el("p", null, t.p1Alt));
  const a1b = el("div", "actions"), bCopy = el("button", "btn", t.p1Copy); bCopy.type = "button"; bCopy.id = "copy";
  const aChat = el("a", "btn", t.p1Chat); aChat.id = "chat"; aChat.target = "_blank"; aChat.rel = "noopener"; aChat.href = WA + encodeURIComponent(t.waMsg);
  const bSave = el("button", "btn", t.p1Save); bSave.type = "button"; bSave.id = "save";
  a1b.append(bCopy, aChat, bSave); c1.append(a1b, status); main.append(c1);
  wire(bSave, status, fileName("md"), md);
  function legacyCopy(){
    const ta = document.createElement("textarea"); ta.value = md; ta.setAttribute("readonly", ""); ta.style.cssText = "position:fixed;top:0;left:0;opacity:0";
    document.body.append(ta); ta.select(); ta.setSelectionRange(0, md.length);
    let ok = false; try{ ok = document.execCommand("copy"); }catch(e){}
    ta.remove(); return ok;
  }
  async function copy(){ try{ await navigator.clipboard.writeText(md); return true; }catch(e){ return legacyCopy(); } }
  bCopy.addEventListener("click", async () => {
    const ok = await copy(); say(status, ok ? t.p1Ok : t.p1No, !ok);
    if(!ok) document.getElementById("prev").open = true;
  });
  aWa.addEventListener("click", async ev => {
    // On a phone, outside the Claude viewer: hand the text file to the share sheet (WhatsApp).
    if(window.claude) { if(!short) copy().then(ok => ok && say(status, t.p1Ok)); return; }
    try{
      const files = [new File([md], fileName("txt"), {type: "text/plain"})];
      if(navigator.canShare && navigator.canShare({files})){ ev.preventDefault(); await navigator.share({files, title: "Respuestas sobre mi empresa"}); return; }
    }catch(e){ if(e && e.name === "AbortError") return; window.open(aWa.href, "_blank"); }
    if(!short){ const ok = await copy(); if(ok) say(status, t.p1Ok); }
  });

  const c3 = el("section", "card");
  c3.append(el("span", "tag", t.p3Tag), el("h3", null, t.p3H));
  const ul = el("ul"); t.p3L.forEach(x => ul.append(el("li", null, x))); c3.append(ul); main.append(c3);

