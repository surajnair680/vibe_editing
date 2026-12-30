/* Arrange: every element on the frame can be dragged, resized, typed into and timed. Runs inside editor.html's closure, only when the project has T.arrange:
   {layout:[items], counters:{a:[lockout seconds]}, accentAfter:{b:3}, clips:{clip_a:[x,y,w,h] as fractions of the strip video}, paper, strip, poster, newText:{color,sh} = look of added text, sound: true when the strip carries the soundtrack}
   item: centre x,y in 1080x1920; text: size, w(eight), color, bg, ls(em), lh, align, sh = soft dark shadow, runs:[{a,b,color,w}] = styled characters, t0/t1 = seconds on screen; img: w. Saved in layout/current. */
const A = (() => {
  const C = T.arrange; if (!C) return null;
  const copy = (o) => JSON.parse(JSON.stringify(o)), BASE = JSON.stringify(C.layout), LH = 1.15;
  let L = copy(C.layout), sel = [], past = [], next = [], scale = 1, multi = false, snapOn = true, safe = false, drag = null, ed = null, range = null, panelSig = "", stamp = "", dirty = false, timer = 0, chain = Promise.resolve(), msg = "";
  const get = (i) => L.find((e) => e.id === i), nodes = new Map(), r1 = (v) => Math.round(v * 10) / 10;
  const stage = document.createElement("div"); stage.id = "astage"; stage.hidden = true;
  stage.innerHTML = '<div id="art"></div><div id="asafe" hidden><i style="left:0;right:0;top:0;height:11.5%">Instagram top bar</i><i style="left:0;right:0;bottom:0;height:17%">Your caption and username</i><i style="right:0;bottom:17%;width:12%;height:33%">Buttons</i></div><div id="aui"></div>';
  $("frame").appendChild(stage);
  const art = $("art"), aui = $("aui"); if (C.paper) art.style.backgroundImage = "url(" + C.paper + ")";
  const vs = document.createElement("video"); vs.playsInline = true; vs.muted = !C.sound; vs.preload = "auto"; vs.src = C.strip; $("frame").insertBefore(vs, $("frame").firstChild);
  const poster = new Image(); poster.onload = () => paint(); if (C.poster) poster.src = C.poster;
  vs.addEventListener("ended", () => pause()); vs.addEventListener("seeked", () => paint()); vs.addEventListener("loadeddata", () => paint());

  /* ---------- drawing ---------- */
  const count = (k) => (C.counters[k] || []).filter((x) => S.t >= x - 1e-3).length;
  const shown = (e) => {   // live numbers and rep / reps follow the time
    if (!e.auto) return e.text; if (C.counters[e.auto]) return String(count(e.auto));
    return count(e.auto.slice(-1)) === 1 ? e.text.replace("reps", "rep") : e.text; };
  const ink = (e) => { const n = (C.accentAfter || {})[e.auto]; return n != null && count(e.auto) <= n ? e.color0 || "#111111" : e.color; };
  const on = (e) => !e.hidden && S.t >= (e.t0 || 0) - 1e-3 && S.t < (e.t1 == null ? 1e9 : e.t1) - 1e-3;
  const fillText = (n, e, t) => { n.textContent = ""; let p = 0;
    const put = (s, r) => { if (!s) return; if (!r) { n.append(s); return; } const q = document.createElement("span"); q.textContent = s; if (r.color) q.style.color = r.color; if (r.w) q.style.fontWeight = r.w; n.append(q); };
    (e.auto ? [] : e.runs || []).forEach((r) => { put(t.slice(p, r.a)); put(t.slice(r.a, r.b), r); p = r.b; }); put(t.slice(p));
    if (/\n$|^$/.test(t)) n.append("\u200b"); };
  function paint() {   // clip pictures
    const s = vs.readyState >= 2 ? vs : poster.complete && poster.naturalWidth ? poster : null; if (!s || stage.hidden) return;
    const W = s === vs ? vs.videoWidth : poster.naturalWidth, H = s === vs ? vs.videoHeight : poster.naturalHeight;
    for (const [id, n] of nodes) { const c = n._cv, b = (C.clips || {})[id]; if (!c || !b) continue; const w = Math.round(b[2] * W), h = Math.round(b[3] * H);
      if (c.width !== w || c.height !== h) { c.width = w; c.height = h; } c.getContext("2d").drawImage(s, b[0] * W, b[1] * H, w, h, 0, 0, w, h); }
  }
  function draw() {
    for (const [id, n] of nodes) if (!get(id)) { n.remove(); nodes.delete(id); }
    L.forEach((e, z) => {
      let n = nodes.get(e.id);
      if (!n) { n = document.createElement("div"); n.className = "ael " + e.type; n.dataset.id = e.id; if (e.type === "img") { n._cv = document.createElement("canvas"); n.append(n._cv); } else { n._tx = document.createElement("span"); n.append(n._tx); } art.append(n); nodes.set(e.id, n); }
      const s = n.style, vis = on(e), isSel = sel.includes(e.id); s.left = e.x + "px"; s.top = e.y + "px"; s.zIndex = z;
      s.display = e.hidden || (!vis && !isSel) ? "none" : ""; n.classList.toggle("ghost", !vis); n.classList.toggle("sel", isSel);
      if (e.type === "img") { s.width = e.w + "px"; s.height = e.w * 16 / 9 + "px"; return; }
      const l = (e.ls || 0) * e.size, lh = e.lh || LH, t = shown(e), key = JSON.stringify([t, e.runs]);
      if (n._key !== key) { n._key = key; fillText(n._tx, e, t); }
      s.fontSize = e.size + "px"; s.fontWeight = e.w; s.color = ink(e); s.background = e.bg || "none"; s.textShadow = e.sh ? "0 .04em .16em #000c, 0 .04em .16em #000c" : "none"; s.lineHeight = lh; s.textAlign = e.align || "center"; s.letterSpacing = l ? l + "px" : "normal";
      const pv = Math.max(0, (1.26 - lh) / 2) * e.size, ph = .435 * e.size; s.padding = e.bg ? pv + "px " + (ph - l) + "px " + pv + "px " + ph + "px" : "0"; s.marginLeft = l ? l / 2 + "px" : 0; s.borderRadius = e.bg ? .3 * e.size + "px" : 0;
    });
    sel = sel.filter((i) => get(i) && !get(i).hidden); paint(); ui();
  }
  const size = (e) => { const n = nodes.get(e.id), d = n.style.display; if (d === "none") n.style.display = ""; const v = [n.offsetWidth, n.offsetHeight]; n.style.display = d; return v; };
  function ui(gx, gy) {
    aui.textContent = ""; const add = (c, css, id) => { const d = document.createElement("div"); d.className = c; if (id) d.id = id; d.style.cssText = css; aui.append(d); };
    for (const i of sel) { const e = get(i), [w, h] = size(e); add("abox" + (ed ? " ed" : ""), `left:${(e.x - w / 2) * scale - 4}px;top:${(e.y - h / 2) * scale - 4}px;width:${w * scale + 8}px;height:${h * scale + 8}px`); }
    if (sel.length === 1 && !ed) { const e = get(sel[0]), [w, h] = size(e); add("", `left:${Math.min((e.x + w / 2) * scale + 4, 1080 * scale - 10)}px;top:${Math.min((e.y + h / 2) * scale + 4, 1920 * scale - 10)}px`, "agrip"); }
    if (gx != null) add("agx", "left:" + gx * scale + "px"); if (gy != null) add("agy", "top:" + gy * scale + "px");
  }
  function fit() { const w = $("frame").clientWidth; if (!w) return; scale = w / 1080; art.style.transform = "scale(" + scale + ")"; stage.style.setProperty("--hit", Math.max(14, 9 / scale) + "px"); ui(); }
  new ResizeObserver(fit).observe($("frame"));

  /* ---------- changes, undo, saving ---------- */
  const mark = () => { past.push(JSON.stringify(L)); if (past.length > 200) past.shift(); next = []; };
  const changed = () => { draw(); panelSig = ""; render(); save(); };
  const act = (f) => { mark(); f(); changed(); };
  const step = (from, to) => { if (!from.length) return; endEdit(); to.push(JSON.stringify(L)); L = JSON.parse(from.pop()); changed(); };
  const isChanged = () => JSON.stringify(L) !== BASE;
  function say(m) { msg = m; const p = $("amsg"); if (p) { p.textContent = m; p.className = "status" + (/^Saved/.test(m) ? " ok" : ""); } }
  function save() {
    dirty = true; if (!S.db) { say("Not connected yet, so this is only on your screen for now."); return; }
    say("Saving..."); clearTimeout(timer);
    timer = setTimeout(() => { const u = new Date().toISOString(), d = { base: T.version, layout: copy(L), status: "draft", updated: u }; stamp = u;
      chain = chain.then(() => S.db.doc("layout/current").set(d)).then(() => { if (stamp === u) { dirty = false; say("Saved. Say done in the chat when you're finished."); renderSide(); } })
        .catch((e) => say("Could not save (" + (e && e.code || "error") + "). Move something to try again.")); }, 500);
  }
  function listen() {
    S.db.doc("layout/current").onSnapshot((s) => {
      if (dirty) { if (!s.metadata.hasPendingWrites && !stamp) save(); return; }
      const v = s.exists ? s.data() : null; if (!v || v.base !== T.version || !Array.isArray(v.layout) || v.updated === stamp || drag || ed) return;
      stamp = v.updated; L = copy(v.layout); draw(); panelSig = ""; render();
    }, (e) => say("Your saved layout can't be loaded (" + e.code + "). Reload the page."));
  }

  /* ---------- typing on the frame ---------- */
  function shiftRuns(e, o, t) {   // keep the coloured words coloured while typing before, inside or after them
    if (!e.runs) return; let a = 0; while (a < o.length && a < t.length && o[a] === t[a]) a++;
    let z = 0; while (z < o.length - a && z < t.length - a && o[o.length - 1 - z] === t[t.length - 1 - z]) z++;
    const oe = o.length - z, d = t.length - o.length;
    e.runs = e.runs.map((r) => ({ ...r, a: r.a >= oe ? r.a + d : Math.min(r.a, a), b: r.b >= oe ? r.b + d : Math.min(r.b, a) })).filter((r) => r.b > r.a); if (!e.runs.length) delete e.runs;
  }
  function keepCorner(e, f) {   // text grows downwards like in any editor; left and right aligned text keep their edge
    const [w, h] = size(e); f(); draw(); const [w2, h2] = size(e); e.y = r1(e.y + (h2 - h) / 2); if (e.align === "left") e.x = r1(e.x + (w2 - w) / 2); if (e.align === "right") e.x = r1(e.x - (w2 - w) / 2); draw(); }
  function startEdit(id, all) {
    const e = get(id); if (!e || e.type !== "text" || e.auto) return; if (ed) endEdit(); if (S.playing) pause(); sel = [id]; draw();
    const n = nodes.get(id), ta = document.createElement("textarea"); ta.value = e.text; ta.spellcheck = false; ta.setAttribute("aria-label", "Edit text"); ta.maxLength = 400; ed = { id, ta, before: JSON.stringify(L), fresh: all }; range = null;
    n.classList.add("editing"); n.append(ta); pad(e, ta);
    ta.oninput = () => { const o = e.text, t = ta.value; keepCorner(e, () => { shiftRuns(e, o, t); e.text = t; }); pad(e, ta); range = null; save(); };
    const keep = () => { if (document.activeElement === ta) range = ta.selectionEnd > ta.selectionStart ? [ta.selectionStart, ta.selectionEnd] : null; };
    ["select", "keyup", "pointerup", "touchend"].forEach((k) => ta.addEventListener(k, () => setTimeout(keep, 0)));
    ta.onkeydown = (k) => { k.stopPropagation(); if (k.key === "Escape") { endEdit(); render(); } };
    ta.focus({ preventScroll: true }); if (all) ta.select(); else ta.setSelectionRange(e.text.length, e.text.length);
    panelSig = ""; render();
  }
  const pad = (e, ta) => { const c = getComputedStyle(nodes.get(e.id)); ta.style.paddingTop = c.paddingTop; ta.style.paddingLeft = 200 + parseFloat(c.paddingLeft) + "px"; ta.style.paddingRight = 200 + parseFloat(c.paddingRight) + "px"; ta.scrollTop = 0; };
  function endEdit() {
    if (!ed) return; const { id, ta, before } = ed, e = get(id); ed = null; range = null; ta.remove(); nodes.get(id).classList.remove("editing");
    const t = e.text.replace(/\s+$/, ""); if (t !== e.text) keepCorner(e, () => { shiftRuns(e, e.text, t); e.text = t; });
    if (!t) { e.text = JSON.parse(before).find((x) => x.id === id)?.text || "Text"; e.hidden = true; }
    if (JSON.stringify(L) !== before) { past.push(before); next = []; save(); } draw(); panelSig = "";
  }
  function style(key, val) {   // the selected words, or the whole text
    const doIt = (e, r) => { if (!r) { e[key] = val; if (e.runs) { e.runs.forEach((q) => delete q[key]); e.runs = e.runs.filter((q) => q.color || q.w); if (!e.runs.length) delete e.runs; } return; }
      const cs = Array.from({ length: e.text.length }, () => ({})); (e.runs || []).forEach((q) => { for (let i = q.a; i < q.b; i++) cs[i] = { color: q.color, w: q.w }; });
      for (let i = r[0]; i < r[1] && i < cs.length; i++) cs[i][key] = val === e[key] ? undefined : val;
      const out = []; cs.forEach((c, i) => { if (!c.color && !c.w) return; const p = out[out.length - 1]; if (p && p.b === i && p.color === c.color && p.w === c.w) p.b++; else out.push({ a: i, b: i + 1, color: c.color, w: c.w }); });
      if (out.length) e.runs = copy(out); else delete e.runs; };
    if (ed) { const r = range; doIt(get(ed.id), r); draw(); save(); ed.ta.focus({ preventScroll: true }); if (r) ed.ta.setSelectionRange(r[0], r[1]); range = r; }
    else act(() => sel.map(get).filter((e) => e.type === "text").forEach((e) => doIt(e, null)));
  }

  /* ---------- drag and resize on the frame ---------- */
  const pt = (e) => { const r = stage.getBoundingClientRect(); return [(e.clientX - r.left) / scale, (e.clientY - r.top) / scale]; };
  const bounds = (ids) => { let b = [1e9, 1e9, -1e9, -1e9]; ids.forEach((i) => { const e = get(i), [w, h] = size(e); b = [Math.min(b[0], e.x - w / 2), Math.min(b[1], e.y - h / 2), Math.max(b[2], e.x + w / 2), Math.max(b[3], e.y + h / 2)]; }); return b; };
  function hit(p) {   // the text really under the finger first, then the nearest text, then a clip: big tap areas never steal a neighbour's tap
    let best = null, img = null; const tol = Math.max(14, 9 / scale);
    for (let k = L.length - 1; k >= 0; k--) { const e = L[k]; if (e.hidden || (!on(e) && !sel.includes(e.id))) continue; const [w, h] = size(e), d = Math.hypot(Math.max(0, Math.abs(p[0] - e.x) - w / 2), Math.max(0, Math.abs(p[1] - e.y) - h / 2));
      if (e.type === "img") { if (!d && !img) img = e.id; } else if (d <= tol && (!best || d < best[0])) best = [d, e.id]; }
    return best ? best[1] : img;
  }
  function pick(i, add) { endEdit(); S.sel = null; S.draftNote = null; if (add || multi) sel = sel.includes(i) ? sel.filter((x) => x !== i) : [...sel, i]; else sel = [i]; draw(); panelSig = ""; render(); }
  stage.addEventListener("pointerdown", (e) => {
    if (drag || e.button > 0 || e.target.tagName === "TEXTAREA") return; const p = pt(e), i = hit(p);
    if (ed) { endEdit(); render(); } if (S.playing) pause();
    let grip = e.target.id === "agrip";
    if (grip && i && !sel.includes(i) && get(i).type === "text") { const g = e.target.getBoundingClientRect(); grip = Math.hypot(e.clientX - g.left - 20, e.clientY - g.top - 20) < 11; }   // the dot's big tap area never blocks a text next to it
    if (grip) { const o = get(sel[0]), k = o.type === "img" ? "w" : "size"; drag = { k, o, v: o[k], d: Math.hypot(p[0] - o.x, p[1] - o.y) || 1, before: JSON.stringify(L), id: e.pointerId }; }
    else if (!i) { sel = []; draw(); panelSig = ""; render(); return; }
    else { const was = sel.includes(i);
      if (e.pointerType === "touch" && get(i).type === "img" && !was) { drag = { tap: i, id: e.pointerId, x: e.clientX, y: e.clientY }; return; }   // a swipe over a clip still scrolls the page
      if (!was || e.shiftKey || multi) pick(i, e.shiftKey); if (!sel.length) return;
      drag = { p, i, was, at: sel.map((j) => [j, get(j).x, get(j).y]), b: bounds(sel), before: JSON.stringify(L), id: e.pointerId }; }
    try { stage.setPointerCapture(e.pointerId); } catch (x) {} e.preventDefault();
  });
  stage.addEventListener("pointermove", (e) => {
    if (!drag || e.pointerId !== drag.id || drag.tap) return; const p = pt(e);
    if (drag.k) { const o = drag.o, m = o.type === "img" ? [200, 1400] : [14, 400]; o[drag.k] = r1(Math.min(m[1], Math.max(m[0], drag.v * Math.hypot(p[0] - o.x, p[1] - o.y) / drag.d))); drag.moved = true; draw(); return; }
    let dx = p[0] - drag.p[0], dy = p[1] - drag.p[1], gx = null, gy = null; if (!drag.moved && Math.hypot(dx, dy) * scale < 4) return; drag.moved = true;
    if (snapOn) { const b = drag.b, xs = [540, 270, 810], ys = [960], tol = 9;
      L.forEach((o) => { if (!on(o) || sel.includes(o.id)) return; const [w, h] = size(o); xs.push(o.x, o.x - w / 2, o.x + w / 2); ys.push(o.y, o.y - h / 2, o.y + h / 2); });
      const near = (vals, ts) => { let r = null; vals.forEach((v) => ts.forEach((q) => { const d = q - v; if (Math.abs(d) < tol && (!r || Math.abs(d) < Math.abs(r[0]))) r = [d, q]; })); return r; };
      const rx = near([(b[0] + b[2]) / 2 + dx, b[0] + dx, b[2] + dx], xs), ry = near([(b[1] + b[3]) / 2 + dy, b[1] + dy, b[3] + dy], ys);
      if (rx) { dx += rx[0]; gx = rx[1]; } if (ry) { dy += ry[0]; gy = ry[1]; } }
    drag.at.forEach(([i, x, y]) => { const o = get(i); o.x = r1(Math.min(1070, Math.max(10, x + dx))); o.y = r1(Math.min(1910, Math.max(10, y + dy))); }); draw(); ui(gx, gy);
  });
  const up = (e) => { if (!drag || e.pointerId !== drag.id) return; const d = drag; drag = null;
    if (d.tap) { if (e.type === "pointerup" && Math.hypot(e.clientX - d.x, e.clientY - d.y) < 10) pick(d.tap); return; }
    if (d.moved) { past.push(d.before); next = []; changed(); } else { ui(); if (e.type === "pointerup" && d.was && !multi && !e.shiftKey && sel.length === 1) startEdit(d.i); } };   // tap a selected text again = type in it
  stage.addEventListener("pointerup", up); stage.addEventListener("pointercancel", up);

  /* ---------- panel ---------- */
  function panel(I) {
    const sig = JSON.stringify([sel, ed && ed.id, multi, snapOn, safe, past.length > 0, next.length > 0]); if (sig === panelSig && I.querySelector(".arrp")) return; panelSig = sig;
    I.textContent = ""; const P = document.createElement("div"); P.className = "arrp"; I.append(P);
    const one = sel.length === 1 ? get(sel[0]) : null, tx = sel.map(get).filter((e) => e.type === "text");
    const el = (t, s, c) => { const d = document.createElement(t); if (s) d.textContent = s; if (c) d.className = c; return d; };
    const btn = (s, f, o = {}) => { const b = el("button", s); b.type = "button"; b.onpointerdown = (e) => { if (ed) e.preventDefault(); }; b.onmousedown = b.onpointerdown; b.onclick = f; if (o.p != null) b.setAttribute("aria-pressed", o.p); if (o.id) b.id = o.id; if (o.c) b.className = o.c; b.disabled = !!o.d; return b; };
    const row = (...k) => { const d = el("div", "", "row-btns"); d.append(...k); return d; };
    const h = el("h2", one ? one.name : sel.length ? sel.length + " selected" : "Arrange"); h.style.margin = 0;
    P.append(row(btn("Undo", () => step(past, next), { id: "aundo", d: !past.length && !ed }), btn("Redo", () => step(next, past), { id: "aredo", d: !next.length }), btn("Add text", addText, { id: "aadd" })), h);
    if (!sel.length) P.append(el("p", "Tap anything on the video, then drag it. Pull the blue dot to resize. Tap a text twice to type in it, and press Enter for a new line.", "hint"));
    if (one && one.auto) P.append(el("p", one.auto.length === 1 ? "This number counts the reps by itself, so you can't type in it. You can move, resize and recolour it." + ((C.accentAfter || {})[one.auto] != null ? " It turns to its colour once it is ahead of the other side." : "") : "This follows the number: “rep” at 1, “reps” after that.", "hint"));
    if (one && one.type === "text" && !one.auto) P.append(ed ? row(btn("Finish typing", () => { endEdit(); render(); }, { id: "afin", c: "primary" })) : row(btn("Edit text", () => startEdit(one.id), { id: "aedit", c: "primary" })));
    if (ed) P.append(el("p", "Enter makes a new line. Select some words first to colour only those.", "hint"));
    const slide = (lab, k, a, b, s, v, id) => { const l = el("label", lab), r = document.createElement("input"); r.type = "range"; r.min = a; r.max = b; r.step = s; r.value = v; r.id = id; let first = true;
      r.oninput = () => { if (first && !ed) mark(); first = false; one[k] = +r.value; draw(); save(); }; r.onchange = () => { first = true; }; l.append(r); P.append(l); };
    if (one) { if (one.type === "img") slide("Size", "w", 200, 1400, 1, one.w, "asize"); else slide("Size", "size", 14, 400, 1, one.size, "asize"); }
    if (one && one.type === "text" && one.text.includes("\n")) slide("Space between lines", "lh", .8, 2, .01, one.lh || LH, "alh");
    if (tx.length) {
      const free = tx.filter((e) => !e.auto);
      const cur = ed ? "" : null, sw = (lab, key, cs, f) => { const d = el("div", lab, "lab"), q = el("div", "", "sw"); cs.forEach(([c, n]) => { const b = btn(c ? "" : "None", () => { f(c); panelSig = ""; renderSide(); }, { p: cur == null && tx.every((e) => (e[key] || null) === c) }); b.title = n; b.setAttribute("aria-label", lab + ": " + n); if (c) b.style.background = c; q.append(b); });
        const i = document.createElement("input"); i.type = "color"; i.title = "Any colour"; i.setAttribute("aria-label", lab + ": any colour"); i.value = tx[0][key] || "#111111"; i.onchange = () => f(i.value); q.append(i); d.append(q); P.append(d); };
      const CS = [["#111111", "Black"], ["#ffffff", "White"], ["#e0102a", "Red"], ["#696969", "Grey"], ["#ffd21f", "Yellow"]];
      sw("Text colour", "color", CS, (c) => style("color", c));
      sw("Box behind it", "bg", [[null, "None"], ...CS], (c) => { if (ed) { get(ed.id).bg = c; draw(); pad(get(ed.id), ed.ta); save(); } else act(() => tx.forEach((e) => { e.bg = c; })); });
      const al = (v, n) => btn(n, () => { const f = () => tx.forEach((e) => { e.align = v; }); if (ed) { f(); draw(); save(); panelSig = ""; renderSide(); } else act(f); }, { p: tx.every((e) => (e.align || "center") === v) });
      if (free.length) P.append(row(btn("Bold", () => { const r = range, e0 = tx[0], q = r && (e0.runs || []).find((x) => x.a <= r[0] && x.b > r[0]); style("w", (q && q.w || e0.w) >= 800 ? 600 : 800); }, { id: "abold" }), al("left", "Left"), al("center", "Middle"), al("right", "Right")));
    }
    if (one && one.type === "text") { const t = one, a = t.t0 || 0, b = t.t1 == null ? LEN : t.t1;
      P.append(el("p", "On screen from " + tc(a) + " to " + tc(b), "hint"), row(btn("Start here", () => act(() => { t.t0 = snap(Math.min(S.t, b - .2)); if (t.t0 <= 0) delete t.t0; }), { id: "ast" }), btn("End here", () => act(() => { t.t1 = snap(Math.max(S.t, a + .2)); if (t.t1 >= LEN - FR) delete t.t1; }), { id: "aen" }), btn("Whole video", () => act(() => { delete t.t0; delete t.t1; })))); }
    if (sel.length && !ed) P.append(row(btn("Centre", () => act(() => { const b = bounds(sel), d = 540 - (b[0] + b[2]) / 2; sel.forEach((i) => { get(i).x = r1(get(i).x + d); }); })),
      btn("Duplicate", () => act(() => { const n = []; sel.forEach((i) => { const e = get(i); if (e.type === "img" || e.auto) return; const c = copy(e); c.id = "text_" + Date.now().toString(36) + n.length; c.name = e.name + " copy"; c.y = Math.min(1900, c.y + 60); L.push(c); n.push(c.id); }); if (n.length) sel = n; }), { d: !tx.some((e) => !e.auto) }),
      btn("To front", () => act(() => { const m = L.filter((e) => sel.includes(e.id)); L = [...L.filter((e) => !sel.includes(e.id)), ...m]; })), btn("To back", () => act(() => { const m = L.filter((e) => sel.includes(e.id)); L = [...m, ...L.filter((e) => !sel.includes(e.id))]; })), btn("Delete", del, { id: "adel", c: "warn" })));
    P.append(row(btn("Select several", () => { multi = !multi; panelSig = ""; renderSide(); }, { p: multi, id: "amulti" }), btn("Snap", () => { snapOn = !snapOn; panelSig = ""; renderSide(); }, { p: snapOn }), btn("Instagram zones", () => { safe = !safe; $("asafe").hidden = !safe; panelSig = ""; renderSide(); }, { p: safe })));
    const gone = L.filter((e) => e.hidden); if (gone.length) P.append(el("p", "Deleted, tap to bring back:", "hint"), row(...gone.map((e) => btn(e.name, () => { act(() => { e.hidden = false; sel = [e.id]; }); }, { c: "off" }))));
    const m = el("p", msg, "status" + (/^Saved/.test(msg) ? " ok" : "")); m.id = "amsg"; m.setAttribute("role", "status"); m.style.margin = 0; P.append(m);
  }
  function del() { act(() => { sel.forEach((i) => { get(i).hidden = true; }); sel = []; }); }
  function addText() { endEdit(); mark(); const id = "text_" + Date.now().toString(36); L.push({ id, name: "New text", type: "text", text: "New text", x: 540, y: 1690, size: 48, w: 800, color: "#111111", ...(C.newText || {}) }); sel = [id]; draw(); save(); startEdit(id, true); }

  /* ---------- timeline rows: one block per text ---------- */
  const RH = 26;
  function track(lane) {
    const ts = L.filter((e) => e.type === "text" && !e.hidden); lane.parentElement.style.height = Math.max(1, ts.length) * RH + 6 + "px";
    lane.innerHTML = ts.map((e, k) => { const a = e.t0 || 0, b = e.t1 == null ? LEN : e.t1, s = sel.includes(e.id); return '<div class="elb' + (s ? " sel" : "") + '" data-el="' + esc(e.id) + '" style="top:' + (k * RH + 5) + "px;left:" + X(a) + "px;width:" + Math.max(8, X(b - a) - 1) + 'px">' + (s ? '<div class="ehd l"></div><div class="ehd r"></div>' : "") + esc(e.auto ? e.name : e.text.replace(/\n/g, " / ")) + "</div>"; }).join("");
  }
  let td = null;
  inner.addEventListener("pointerdown", (ev) => { const b = ev.target.closest(".elb.sel"); if (!b) return; const e = get(b.dataset.el), h = ev.target.closest(".ehd");
    td = { e, b, m: h ? (h.classList.contains("l") ? "l" : "r") : "m", x: ev.clientX, a: e.t0 || 0, z: e.t1 == null ? LEN : e.t1, before: JSON.stringify(L), id: ev.pointerId }; inner.setPointerCapture(ev.pointerId); ev.preventDefault(); });
  inner.addEventListener("pointermove", (ev) => { if (!td || ev.pointerId !== td.id) return; let d = (ev.clientX - td.x) / S.pps, a = td.a, z = td.z; if (Math.abs(ev.clientX - td.x) > 3) td.moved = true; if (!td.moved) return;
    if (td.m === "l") a = Math.max(0, Math.min(z - .2, a + d)); else if (td.m === "r") z = Math.min(LEN, Math.max(a + .2, z + d)); else { d = Math.max(-a, Math.min(LEN - z, d)); a += d; z += d; }
    a = snap(a); z = snap(z); if (a > 0) td.e.t0 = a; else delete td.e.t0; if (z < LEN - FR / 2) td.e.t1 = z; else delete td.e.t1; td.b.style.left = X(a) + "px"; td.b.style.width = X(z - a) - 1 + "px"; draw(); });
  const tu = (ev) => { if (!td || ev.pointerId !== td.id) return; const d = td; td = null; if (d.moved) { past.push(d.before); next = []; swallow = true; setTimeout(() => { swallow = false; }, 50); changed(); } };
  let swallow = false; inner.addEventListener("pointerup", tu); inner.addEventListener("pointercancel", tu);

  function key(e) {
    const k = e.key.toLowerCase(); if ((e.ctrlKey || e.metaKey) && k === "z") { e.preventDefault(); e.shiftKey ? step(next, past) : step(past, next); return true; }
    if (!sel.length || S.mode !== "arrange") return false; const m = { arrowleft: [-1, 0], arrowright: [1, 0], arrowup: [0, -1], arrowdown: [0, 1] }[k];
    if (m) { e.preventDefault(); const q = e.shiftKey ? 10 : 1; act(() => sel.forEach((i) => { const o = get(i); o.x = r1(o.x + m[0] * q); o.y = r1(o.y + m[1] * q); })); return true; }
    if (k === "enter" && sel.length === 1) { e.preventDefault(); startEdit(sel[0]); return true; }
    if (k === "delete" || k === "backspace") { e.preventDefault(); del(); return true; } if (k === "escape") { sel = []; draw(); panelSig = ""; render(); return true; } return false;
  }
  let lastT = -1;
  return { v: vs, panel, track, pick, key, listen, isChanged, endEdit, swallowed: () => swallow,
    clear() { endEdit(); sel = []; draw(); panelSig = ""; },
    show(y) { if (!y) { endEdit(); sel = []; } stage.hidden = !y; document.body.classList.toggle("arr", y); if (y) { fit(); draw(); } },
    seek(t) { try { vs.currentTime = t + FR / 2; } catch (e) {} draw(); },
    frame() { if (stage.hidden) return; if (S.playing) paint(); if (Math.abs(S.t - lastT) > 1e-4) { lastT = S.t; if (S.playing) draw(); } },
    start() { document.fonts && Promise.all([600, 700, 800, 900].map((w) => document.fonts.load(w + " 40px Rl"))).then(() => { fit(); draw(); }).catch(() => {}); } };
})();
