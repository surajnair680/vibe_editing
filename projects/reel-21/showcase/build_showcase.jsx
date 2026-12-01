// reel-21 before/after showcase, his reference layout (reel-20 SHOWCASE template, reused on reel-13):
// light grey paper + vignette, BEFORE (rough cut, sound off) 360x640 at (51, 644) labelled "before",
// AFTER (final, with sound) 540x960 at (451, 427) labelled "after", 28 px rounded corners, handle at y 1521.
// Builds a NEW project projects/reel-21/showcase/reel-21-before-after.aep and never touches reel-21.aep.
// Frame rate = the reel's own (23.976), preview set to Auto (his rule, 2026-12-01).
// Run: osascript -e 'tell application "Adobe After Effects 2027" to DoScriptFile "<this file>"'
var ROOT = "/Users/seraphae/Desktop/vibe_editing/projects/reel-21/showcase";
var LOG = new File(ROOT + "/build_log.txt"); LOG.open("w");
function log(s) { LOG.writeln(s); }
try {
    var cur = app.project;
    if (cur && cur.dirty) throw "ABORT: the open project (" + (cur.file ? cur.file.name : "untitled") + ") has unsaved changes";
    app.newProject();
    var P = app.project;
    function imp(name) { return P.importFile(new ImportOptions(new File(ROOT + "/media/" + name))); }
    var fAfter = imp("after-final.mp4"), fBefore = imp("before-rough.mp4");
    var fPaper = imp("showcase_paper.png"), fVig = imp("showcase_vignette.png");
    fAfter.name = "AFTER reel-21 final.mp4"; fBefore.name = "BEFORE reel-21 rough cut.mp4";
    var fps = fAfter.frameRate, dur = fAfter.duration;          // the final's own rate (23.976) and length
    var fold = P.items.addFolder("Footage and stills");
    fAfter.parentFolder = fold; fBefore.parentFolder = fold; fPaper.parentFolder = fold; fVig.parentFolder = fold;

    // BEFORE as a 1080x1920 precomp that holds its last frame to the end (the rough cut is 0.8 s shorter)
    var pre = P.items.addComp("BEFORE rough cut (1080x1920)", 1080, 1920, 1, dur, fps);
    var bl = pre.layers.add(fBefore); bl.name = "Rough cut (holds its last frame at the end)";
    bl.timeRemapEnabled = true; bl.outPoint = dur;
    if (bl.hasAudio) bl.audioEnabled = false;

    var C = P.items.addComp("SHOWCASE before-after (reel-21)", 1080, 1920, 1, dur, fps);
    C.bgColor = [0.96, 0.96, 0.96];
    var paper = C.layers.add(fPaper); paper.name = "Paper (light grey)";
    var vig = C.layers.add(fVig); vig.name = "Vignette (darker top-left)";

    function rounded(L, w, h, r) {
        var s = new Shape(), k = 0.5523 * r;
        s.vertices = [[r, 0], [w - r, 0], [w, r], [w, h - r], [w - r, h], [r, h], [0, h - r], [0, r]];
        s.inTangents = [[-k, 0], [0, 0], [0, -k], [0, 0], [k, 0], [0, 0], [0, k], [0, 0]];
        s.outTangents = [[0, 0], [k, 0], [0, 0], [0, k], [0, 0], [-k, 0], [0, 0], [0, -k]];
        s.closed = true;
        var M = L.property("ADBE Mask Parade").addProperty("ADBE Mask Atom"); M.name = "Rounded corners";
        M.property("ADBE Mask Shape").setValue(s); M.property("ADBE Mask Feather").setValue([1, 1]);
    }
    function panel(src, name, x, y, w, radius, audio) {
        var L = C.layers.add(src); L.name = name;
        var s = w / 1080 * 100, T = L.property("ADBE Transform Group");
        T.property("ADBE Anchor Point").setValue([0, 0]); T.property("ADBE Position").setValue([x, y]);
        T.property("ADBE Scale").setValue([s, s]);
        rounded(L, 1080, 1920, radius * 100 / s);
        if (L.hasAudio) L.audioEnabled = audio;
        L.startTime = 0; L.inPoint = 0; L.outPoint = dur;
        return L;
    }
    panel(pre, "BEFORE: reel-21 rough cut (sound off)", 51, 644, 360, 28, false);
    panel(fAfter, "AFTER: reel-21 final (with sound)", 451, 427, 540, 28, true);

    function label(text, font, size, x, base, col, just) {
        var L = C.layers.addText(text), sp = L.property("ADBE Text Properties").property("ADBE Text Document"), td = sp.value;
        td.resetCharStyle(); td.resetParagraphStyle(); td.font = font; td.fontSize = size; td.applyFill = true; td.fillColor = col;
        td.applyStroke = false; td.tracking = -10; td.justification = just; sp.setValue(td);
        L.property("ADBE Transform Group").property("ADBE Position").setValue([x, base, 0]); L.name = "Label: " + text;
        if (sp.value.font != font) log("FONT MISSING " + font + " (got " + sp.value.font + ")");
        return L;
    }
    var INK = [0.07, 0.07, 0.07];
    label("before", "Inter-SemiBold", 52, 55, 630, INK, ParagraphJustification.LEFT_JUSTIFY);
    label("after", "Inter-SemiBold", 60, 457, 412, INK, ParagraphJustification.LEFT_JUSTIFY);
    label("DM \"Reels\" to get started", "Inter-Medium", 36, 540, 1521, [0.22, 0.22, 0.22], ParagraphJustification.CENTER_JUSTIFY);  // his line (2026-12-01)

    // his rule: the preview plays at the comp's own rate
    var T = PREFType.PREF_Type_MACHINE_SPECIFIC, secs = ["Unified Preview Options Spacebar", "Unified Preview Options Shift-Spacebar"];
    try { for (var i = 0; i < secs.length; i++) app.preferences.savePrefAsString(secs[i], "Frame Rate", "Auto", T);
          app.preferences.saveToDisk(); app.preferences.reload(); } catch (e) { log("WARNING preview frame rate: " + e); }

    C.workAreaStart = 0; C.workAreaDuration = dur;
    C.openInViewer();
    P.save(new File(ROOT + "/reel-21-before-after.aep"));
    log("saved reel-21-before-after.aep: " + C.frameRate.toFixed(3) + " fps, " + dur.toFixed(3) + " s, " + C.numLayers + " layers (preview: Auto)");
    var dir = new Folder(ROOT + "/stills"); if (!dir.exists) dir.create();
    for (var t = 0; t < dur; t += 2.5) C.saveFrameToPng(t, new File(ROOT + "/stills/t" + ("000" + Math.round(t * 10)).slice(-4) + ".png"));
    C.saveFrameToPng(dur - 1 / fps, new File(ROOT + "/stills/t_last.png"));
    log("stills requested");
} catch (e) { log("ERROR " + e.toString() + (e.line ? " line " + e.line : "")); }
LOG.close();
