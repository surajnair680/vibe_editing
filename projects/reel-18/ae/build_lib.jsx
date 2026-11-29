// reel-18 After Effects builder (ExtendScript, ES3). export_ae.py prepends "var D = {...};" and writes build_reel18.jsx.
// Builds: AFTER (the styled reel), BEFORE (raw cut, black and white), SHOWCASE (the before/after layout), card precomps.
var LOG = [];
function log(s) { LOG.push(s); }
function writeLog() {
    var f = new File(D.assets + "/../build_log.txt"); f.open("w"); f.write(LOG.join("\n")); f.close();
}
var cache = {};
function imp(path) {
    if (cache[path]) return cache[path];
    var it = app.project.importFile(new ImportOptions(new File(path)));
    it.parentFolder = FOLDER; cache[path] = it; return it;
}
function folder(name) { return app.project.items.addFolder(name); }
var EASE_INF = 33.3333;
// keys: [[time, value, inSpeed, outSpeed]] ; bezier with 1/3 influence on both sides (gives an exact cubic ease-out
// when the start key leaves at 3x the average speed and the end key arrives at 0).
function setKeys(prop, keys, spatial) {
    for (var i = 0; i < keys.length; i++) prop.setValueAtTime(keys[i][0], keys[i][1]);
    for (var i = 0; i < keys.length; i++) {
        var idx = prop.nearestKeyIndex(keys[i][0]);
        var ein = new KeyframeEase(keys[i][2], EASE_INF), eout = new KeyframeEase(keys[i][3], EASE_INF);
        prop.setInterpolationTypeAtKey(idx, KeyframeInterpolationType.BEZIER, KeyframeInterpolationType.BEZIER);
        prop.setTemporalEaseAtKey(idx, [ein], [eout]);
        if (spatial) { var z = prop.value.length == 3 ? [0, 0, 0] : [0, 0]; prop.setSpatialTangentsAtKey(idx, z, z); }
    }
}
function linKeys(prop, keys) {
    for (var i = 0; i < keys.length; i++) prop.setValueAtTime(keys[i][0], keys[i][1]);
    for (var i = 1; i <= prop.numKeys; i++)
        prop.setInterpolationTypeAtKey(i, KeyframeInterpolationType.LINEAR, KeyframeInterpolationType.LINEAR);
}
function fx(layer, mn) { return layer.property("ADBE Effect Parade").addProperty(mn); }
function audioLevels(layer) { return layer.property("ADBE Audio Group").property("ADBE Audio Levels"); }
function dropShadow(layer, col, opac, dir, dist, soft, name) {
    var e = fx(layer, "ADBE Drop Shadow"); e.name = name;
    e.property("Shadow Color").setValue(col); e.property("Opacity").setValue(opac * 255);
    e.property("Direction").setValue(dir); e.property("Distance").setValue(dist); e.property("Softness").setValue(soft);
}
function roundedMask(layer, w, h, r) {
    var k = 0.5523 * r, s = new Shape();
    s.vertices = [[r, 0], [w - r, 0], [w, r], [w, h - r], [w - r, h], [r, h], [0, h - r], [0, r]];
    s.inTangents = [[-k, 0], [0, 0], [0, -k], [0, 0], [k, 0], [0, 0], [0, k], [0, 0]];
    s.outTangents = [[0, 0], [k, 0], [0, 0], [0, k], [0, 0], [-k, 0], [0, 0], [0, -k]];
    s.closed = true;
    var m = layer.property("ADBE Mask Parade").addProperty("ADBE Mask Atom"); m.name = "Rounded corners";
    m.property("ADBE Mask Shape").setValue(s); m.property("ADBE Mask Feather").setValue([1, 1]);
}

function freezeAt(L, a, b, srcT) {   // hold one source frame from comp time a to b
    L.startTime = a; L.timeRemapEnabled = true;
    var tr = L.property("ADBE Time Remapping");
    for (var k = 1; k <= tr.numKeys; k++) tr.setValueAtKey(k, srcT);
    L.inPoint = a; L.outPoint = b;
}
// ---------------------------------------------------------------- one word = one text layer
function wordLayer(comp, w) {
    var sty = D.sty[w.style];
    var L = comp.layers.addText(w.text);
    var sp = L.property("ADBE Text Properties").property("ADBE Text Document");
    var td = sp.value;
    td.resetCharStyle(); td.resetParagraphStyle();
    td.font = w.font; td.fontSize = w.size; td.tracking = 0;
    td.applyFill = true; td.fillColor = sty.fill;
    if (sty.gold) { td.applyStroke = true; td.strokeColor = sty.fill; td.strokeWidth = 6; td.strokeOverFill = false; }
    else td.applyStroke = false;
    td.justification = ParagraphJustification.LEFT_JUSTIFY;
    sp.setValue(td);
    if (sp.value.font != w.font) log("FONT MISSING " + w.font + " -> " + sp.value.font);
    L.name = w.text + "  (" + w.style + ")";
    L.inPoint = Math.max(0, w.tin); L.outPoint = w.out ? w.tend : comp.duration;
    var x = w.x, y = w.base, pos = L.property("ADBE Transform Group").property("ADBE Position");
    var op = L.property("ADBE Transform Group").property("ADBE Opacity");
    var a = w.tin, b = w.tin + D.IN_DUR, c = w.tend - D.OUT_DUR, e = w.tend;
    var pk = [[a, [x + D.IN_DX, y], 0, 3 * D.IN_DX / D.IN_DUR], [b, [x, y], 0, 0]];
    var ok = [[a, 0, 0, 3 * 100 / D.IN_DUR], [b, 100, 0, 0]];
    if (w.out) {
        if (c <= b + 0.001) { c = Math.max(b + 0.001, c); }
        if (e > c + 0.001) {
            pk.push([c, [x, y], 0, 3 * D.OUT_DX / D.OUT_DUR]); pk.push([e, [x - D.OUT_DX, y], 0, 0]);
            ok.push([c, 100, 0, -3 * 100 / D.OUT_DUR]); ok.push([e, 0, 0, 0]);
        }
    }
    setKeys(pos, pk, true); setKeys(op, ok, false);
    if (sty.gold) {
        var r = fx(L, "ADBE Ramp"); r.name = "Gold gradient";
        r.property("Start of Ramp").setValue([0, w.top]); r.property("Start Color").setValue(sty.fill);
        r.property("End of Ramp").setValue([0, w.bot]); r.property("End Color").setValue(sty.fill2);
        var m = fx(L, "ADBE Set Matte3"); m.name = "Keep letter shapes";
        m.property("Take Matte From Layer").setValue(L.index); m.property("Use For Matte").setValue(4);
        dropShadow(L, [240 / 255, 175 / 255, 85 / 255], 0.40, 180, 0, D.GLOW_SOFT, "Warm glow");
        dropShadow(L, [20 / 255, 10 / 255, 4 / 255], 0.75, 180, 5, D.SHADOW_SOFT, "Dark shadow");
    } else if (sty.shadow) {
        dropShadow(L, [0, 0, 0], 0.55, 180, 0, D.WHITE_SOFT, "Soft shadow");
    }
    return L;
}

// ---------------------------------------------------------------- build
function build() {
    var mine = false;   // an earlier unsaved run of this script (it always makes this folder first)
    for (var i = 1; i <= app.project.numItems; i++) if (app.project.item(i).name == "Footage and stills") mine = true;
    var ours = app.project.file !== null && app.project.file.fsName == new File(D.aep).fsName;
    if (mine || ours) app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES);
    else if (app.project.file === null && app.project.numItems <= 3) {
        var onlyFolders = true;
        for (var i = 1; i <= app.project.numItems; i++) if (!(app.project.item(i) instanceof FolderItem)) onlyFolders = false;
        if (!onlyFolders) { log("ABORT: an unsaved project with content is open"); return; }
        app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES);
    } else if (app.project.dirty) { log("ABORT: the open project has unsaved changes"); return; }
    app.newProject();
    app.project.bitsPerChannel = 8;
    FOLDER = folder("Footage and stills");
    var compsF = folder("Comps"), cardsF = folder("Cards (precomps)");
    var src = imp(D.SRC);

    // ---- AFTER
    var C = app.project.items.addComp("AFTER (reel-18)", D.W, D.H, 1, D.TOTAL, D.FPS); C.parentFolder = compsF;
    C.bgColor = [0, 0, 0];
    for (var i = 0; i < D.segs.length; i++) {
        var s = D.segs[i], L = C.layers.add(src);
        L.startTime = s.start; L.inPoint = s.inp; L.outPoint = s.outp; L.name = "Clip " + s.name;
        var T = L.property("ADBE Transform Group");
        T.property("ADBE Anchor Point").setValue(s.anchor); T.property("ADBE Position").setValue([D.W / 2, D.H / 2]);
        T.property("ADBE Scale").setValue(s.scale);
        var lv = audioLevels(L);
        var ks = [];
        if (s.fade_in) { ks.push([s.inp, [-48, -48]]); ks.push([s.inp + 0.012, [D.master_db, D.master_db]]); }
        else ks.push([s.inp, [D.master_db, D.master_db]]);
        if (s.fade_out) { ks.push([s.outp - 0.012, [D.master_db, D.master_db]]); ks.push([s.outp, [-48, -48]]); }
        if (ks.length > 1) linKeys(lv, ks); else lv.setValue(ks[0][1]);
    }
    var Fz = C.layers.add(src); Fz.name = "Clip last frame hold (fades to black)";
    freezeAt(Fz, D.freeze.inp, D.freeze.outp, D.freeze.src_t);
    var last = D.segs[D.segs.length - 1];
    Fz.property("ADBE Transform Group").property("ADBE Anchor Point").setValue(last.anchor);
    Fz.property("ADBE Transform Group").property("ADBE Position").setValue([D.W / 2, D.H / 2]);
    Fz.property("ADBE Transform Group").property("ADBE Scale").setValue(last.scale);
    Fz.audioEnabled = false;

    var G = C.layers.addSolid([1, 1, 1], "Grade (warm look)", D.W, D.H, 1, D.TOTAL); G.adjustmentLayer = true;
    var bc = fx(G, "ADBE Brightness & Contrast 2"); bc.property("Contrast").setValue(D.grade.contrast);
    var lv2 = fx(G, "ADBE Pro Levels2"); lv2.name = "Warm channels";
    for (var k in D.grade.levels) lv2.property(k).setValue(D.grade.levels[k]);
    var V = C.layers.add(imp(D.assets + "/vignette.png")); V.name = "Vignette";
    var Lo = C.layers.add(imp(D.assets + "/lower_shade.png")); Lo.name = "Lower third shade (behind captions)";

    for (var i = 0; i < D.caps.length; i++) wordLayer(C, D.caps[i]);

    for (var i = 0; i < D.cards.length; i++) {
        var cd = D.cards[i], dur = cd.t1 - cd.t0;
        var K = app.project.items.addComp(cd.name, D.W, D.H, 1, dur, D.FPS); K.parentFolder = cardsF;
        var orig = K.layers.add(imp(cd.src)); orig.name = "Original Codex image (off, for reference)"; orig.enabled = false;
        var bg = K.layers.add(imp(cd.png)); bg.name = "Background (" + cd.kind + ")";
        linKeys(bg.property("ADBE Transform Group").property("ADBE Scale"), [[0, [100, 100]], [dur, [105, 105]]]);
        if (cd.kind == "goldcard") {
            var sw = K.layers.add(imp(D.assets + "/sweep_band.png")); sw.name = "Light sweep";
            sw.blendingMode = BlendingMode.ADD;
            sw.property("ADBE Transform Group").property("ADBE Opacity").setValue(D.sweep.opacity);
            sw.property("ADBE Transform Group").property("ADBE Rotate Z").setValue(D.sweep.angle);
            var d0 = -0.3 * D.sweep.k, d1 = 1.3 * D.sweep.k;
            linKeys(sw.property("ADBE Transform Group").property("ADBE Position"),
                    [[0, [D.sweep.nx * d0, D.sweep.ny * d0]], [dur, [D.sweep.nx * d1, D.sweep.ny * d1]]]);
        }
        for (var j = 0; j < cd.words.length; j++) wordLayer(K, cd.words[j]);
        var KL = C.layers.add(K); KL.startTime = cd.t0; KL.name = cd.name;
    }

    var mu = C.layers.add(imp(D.music.file)); mu.name = "Music: Echoes (zero-project, CC BY 3.0), ducked";
    linKeys(audioLevels(mu), (function () { var r = []; for (var i = 0; i < D.music.keys.length; i++) r.push([D.music.keys[i][0], [D.music.keys[i][1], D.music.keys[i][1]]]); return r; })());
    for (var i = 0; i < D.sfx.length; i++) {
        var x = D.sfx[i], S = C.layers.add(imp(x.file)); S.startTime = x.start; S.name = x.name;
        if (x.keys.length == 1) audioLevels(S).setValue([x.keys[0][1], x.keys[0][1]]);
        else { var r = []; for (var j = 0; j < x.keys.length; j++) r.push([x.start + x.keys[j][0], [x.keys[j][1], x.keys[j][1]]]); linKeys(audioLevels(S), r); }
    }
    var B = C.layers.addSolid([0, 0, 0], "Fade to black", D.W, D.H, 1, D.TOTAL);
    setKeys(B.property("ADBE Transform Group").property("ADBE Opacity"), [[D.VEND, 0, 0, 3 * 100 / D.TAIL], [D.TOTAL, 100, 0, 0]], false);

    // ---- BEFORE (raw cut in black and white, 608x1080 crop)
    var BC = app.project.items.addComp("BEFORE (raw cut)", D.crop_w, 1080, 1, D.TOTAL, D.FPS); BC.parentFolder = compsF;
    for (var i = 0; i < D.pieces.length; i++) {
        var p = D.pieces[i], L = BC.layers.add(src);
        L.startTime = p[3] - p[1]; L.inPoint = p[3]; L.outPoint = p[3] + (p[2] - p[1]); L.name = "Raw " + p[0];
        L.property("ADBE Transform Group").property("ADBE Anchor Point").setValue([D.crop_x[p[0]] + D.crop_w / 2, 540]);
        L.property("ADBE Transform Group").property("ADBE Position").setValue([D.crop_w / 2, 540]);
        L.audioEnabled = false;
    }
    var BF = BC.layers.add(src); BF.name = "Raw last frame hold"; freezeAt(BF, D.freeze.inp, D.freeze.outp, D.freeze.src_t);
    var lp = D.pieces[D.pieces.length - 1];
    BF.property("ADBE Transform Group").property("ADBE Anchor Point").setValue([D.crop_x[lp[0]] + D.crop_w / 2, 540]);
    BF.property("ADBE Transform Group").property("ADBE Position").setValue([D.crop_w / 2, 540]); BF.audioEnabled = false;
    var BW = BC.layers.addSolid([1, 1, 1], "Black and white", D.crop_w, 1080, 1, D.TOTAL); BW.adjustmentLayer = true;
    fx(BW, "ADBE Tint");
    var bl = fx(BW, "ADBE Pro Levels2"); bl.property("Input Black").setValue(D.before_levels[0]); bl.property("Input White").setValue(D.before_levels[1]);

    // ---- SHOWCASE
    var SH = app.project.items.addComp("SHOWCASE before-after (reel-18)", D.W, D.H, 1, D.TOTAL, D.FPS); SH.parentFolder = compsF;
    var pp = SH.layers.add(imp(D.assets + "/paper.png")); pp.name = "Orange paper";
    var sb = SH.layers.add(imp(D.assets + "/shadow_before.png")); sb.name = "BEFORE shadow";
    var BL = SH.layers.add(BC); BL.name = "BEFORE panel";
    BL.property("ADBE Transform Group").property("ADBE Anchor Point").setValue([0, 0]);
    BL.property("ADBE Transform Group").property("ADBE Position").setValue([D.before_rect[0], D.before_rect[1]]);
    var bsx = D.before_rect[2] / D.crop_w * 100, bsy = D.before_rect[3] / 1080 * 100;
    BL.property("ADBE Transform Group").property("ADBE Scale").setValue([bsx, bsy]);
    roundedMask(BL, D.crop_w, 1080, D.radius * 100 / bsx);
    var sa = SH.layers.add(imp(D.assets + "/shadow_after.png")); sa.name = "AFTER shadow";
    var AL = SH.layers.add(C); AL.name = "AFTER panel";
    AL.property("ADBE Transform Group").property("ADBE Anchor Point").setValue([0, 0]);
    AL.property("ADBE Transform Group").property("ADBE Position").setValue([D.after_rect[0], D.after_rect[1]]);
    var asx = D.after_rect[2] / D.W * 100, asy = D.after_rect[3] / D.H * 100;
    AL.property("ADBE Transform Group").property("ADBE Scale").setValue([asx, asy]);
    roundedMask(AL, D.W, D.H, D.radius * 100 / asx);
    for (var i = 0; i < D.labels.length; i++) {
        var lb = D.labels[i];
        for (var j = 0; j < lb.letters.length; j++) {
            var ch = lb.letters[j], T = SH.layers.addText(ch.ch);
            var sp = T.property("ADBE Text Properties").property("ADBE Text Document"), td = sp.value;
            td.resetCharStyle(); td.resetParagraphStyle(); td.font = "HelveticaNeue-Bold"; td.fontSize = lb.size;
            td.applyFill = true; td.fillColor = D.label_col; td.applyStroke = false; td.tracking = 0;
            td.justification = ParagraphJustification.LEFT_JUSTIFY; sp.setValue(td);
            T.name = (i == 0 ? "AFTER" : "BEFORE") + " label letter " + (j + 1) + " " + ch.ch;
            T.property("ADBE Transform Group").property("ADBE Position").setValue([ch.x, ch.base]);
            linKeys(T.property("ADBE Transform Group").property("ADBE Opacity"), [[ch.a0, 0], [ch.a1, 100], [ch.o0, 100], [Math.min(ch.o1, D.TOTAL), 100 * Math.max(0, 1 - (Math.min(ch.o1, D.TOTAL) - ch.o0) / (ch.o1 - ch.o0))]]);
        }
    }
    var SB = SH.layers.addSolid([0, 0, 0], "Fade to black", D.W, D.H, 1, D.TOTAL);
    setKeys(SB.property("ADBE Transform Group").property("ADBE Opacity"), [[D.VEND, 0, 0, 3 * 100 / D.TAIL], [D.TOTAL, 100, 0, 0]], false);

    app.project.save(new File(D.aep));
    log("saved " + D.aep);
    if (D.check.length) {
        var dir = new Folder(D.checkdir); if (!dir.exists) dir.create();
        for (var i = 0; i < D.check.length; i++) {
            var t = D.check[i], tag = ("000" + Math.round(t * 10)).slice(-4);
            C.saveFrameToPng(t, new File(D.checkdir + "/after_" + tag + ".png"));
            SH.saveFrameToPng(t, new File(D.checkdir + "/showcase_" + tag + ".png"));
        }
        log("check frames requested: " + D.check.length);
    }
}
try { build(); } catch (e) { log("ERROR " + e.toString() + " line " + e.line); }
writeLog();
