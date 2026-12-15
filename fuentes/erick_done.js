  // Step 1: copy the prompt (instructions + answers)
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
    // Partial stop: only a backup copy of the answers. The text for the AI comes at the very end.
    const c0 = el("section", "card");
    c0.append(el("span", "tag", t.p0Tag), el("h3", null, t.p0H), el("p", null, t.p0P));
    const a0 = el("div", "actions"), b0 = el("button", "btn", t.p0Btn); b0.type = "button"; b0.id = "save";
    const s0 = el("div", "status"); s0.id = "status"; s0.setAttribute("role", "status");
    a0.append(b0); c0.append(a0, s0); main.append(c0);
    wire(b0, s0, fileName("md").replace("texto-ia-", "respuestas-"), buildMd(true));
    return;
  }
  const c1 = el("section", "card");
  c1.append(el("span", "tag", t.p1Tag), el("h3", null, t.p1H), el("p", null, t.p1P));
  const a1 = el("div", "actions"), bCopy = el("button", "btn primary", t.p1Btn); bCopy.type = "button"; bCopy.id = "copy";
  const bSave = el("button", "btn", t.p1Save); bSave.type = "button"; bSave.id = "save";
  const status = el("div", "status"); status.id = "status"; status.setAttribute("role", "status");
  a1.append(bCopy, bSave); c1.append(a1, status); main.append(c1);
  wire(bSave, status, fileName("md"), md);
  function legacyCopy(){
    const ta = document.createElement("textarea"); ta.value = md; ta.setAttribute("readonly", ""); ta.style.cssText = "position:fixed;top:0;left:0;opacity:0";
    document.body.append(ta); ta.select(); ta.setSelectionRange(0, md.length);
    let ok = false; try{ ok = document.execCommand("copy"); }catch(e){}
    ta.remove(); return ok;
  }
  bCopy.addEventListener("click", async () => {
    let ok = false;
    try{ await navigator.clipboard.writeText(md); ok = true; }catch(e){ ok = legacyCopy(); }
    say(status, ok ? t.p1Ok : t.p1No, !ok);
    if(!ok) document.getElementById("prev").open = true;
  });
  // Step 2: paste it into an AI
  const c2 = el("section", "card");
  c2.append(el("span", "tag", t.p2Tag), el("h3", null, t.p2H), el("p", null, t.p2P));
  const a2 = el("div", "actions"), aAi = el("a", "btn wa", t.p2Btn); aAi.id = "ai"; aAi.target = "_blank"; aAi.rel = "noopener"; aAi.href = "https://claude.ai/new";
  a2.append(aAi); c2.append(a2); main.append(c2);

  // Step 3: how to work with the result
  const c3 = el("section", "card");
  c3.append(el("span", "tag", t.p3Tag), el("h3", null, t.p3H));
  const ul = el("ul"); t.p3L.forEach(x => ul.append(el("li", null, x))); c3.append(ul); main.append(c3);

