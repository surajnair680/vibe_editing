// reel-20: add a before/after showcase comp to the OPEN reel-20.aep (style from his reference screenshot).
// Adds only: a new comp "SHOWCASE before-after (reel-20)", two stills. Touches no existing layer and does not save.
// Run: osascript -e 'tell application "Adobe After Effects 2027" to DoScriptFile "<this file>"'
(function () {
    var LOG = new File("/Users/seraphae/Desktop/vibe_editing/projects/reel-20/ae/showcase_log.txt"); LOG.open("w");
    function log(s) { LOG.writeln(s); }
    try {
        var P = app.project, NAME = "SHOWCASE before-after (reel-20)";
        if (!P.file || P.file.name != "reel-20.aep") { log("ABORT: open project is " + (P.file ? P.file.name : "untitled")); LOG.close(); return; }
        var MAIN = null, TALK = null, FOLDER = null, old = null;
        for (var i = 1; i <= P.numItems; i++) {
            var it = P.item(i);
            if (it instanceof CompItem && it.name.indexOf("MAIN reel-20") == 0) MAIN = it;
            if (it instanceof CompItem && it.name.indexOf("Talk (9:16") == 0) TALK = it;
            if (it instanceof CompItem && it.name == NAME) old = it;
            if (it instanceof FolderItem && it.name == "Footage, stills and audio") FOLDER = it;
        }
        if (!MAIN || !TALK) { log("ABORT: MAIN or Talk comp not found"); LOG.close(); return; }
        app.beginUndoGroup("Add before-after showcase");
        if (old) old.remove();                                    // re-running replaces only this comp
        var A = "/Users/seraphae/Desktop/vibe_editing/projects/reel-20/ae/assets/";
        function still(name) {
            for (var i = 1; i <= P.numItems; i++) if (P.item(i) instanceof FootageItem && P.item(i).name == name) return P.item(i);
            var f = P.importFile(new ImportOptions(new File(A + name))); if (FOLDER) f.parentFolder = FOLDER; return f;
        }
        var C = P.items.addComp(NAME, 1080, 1920, 1, MAIN.duration, MAIN.frameRate);
        C.bgColor = [0.96, 0.96, 0.96];

        var paper = C.layers.add(still("showcase_paper.png")); paper.name = "Paper (light grey)";
        var vig = C.layers.add(still("showcase_vignette.png")); vig.name = "Vignette (darker top-left)";

        function rounded(L, w, h, r) {
            var s = new Shape(), k = 0.5523 * r;
            s.vertices = [[r, 0], [w - r, 0], [w, r], [w, h - r], [w - r, h], [r, h], [0, h - r], [0, r]];
            s.inTangents = [[-k, 0], [0, 0], [0, -k], [0, 0], [k, 0], [0, 0], [0, k], [0, 0]];
            s.outTangents = [[0, 0], [k, 0], [0, 0], [0, k], [0, 0], [-k, 0], [0, 0], [0, -k]];
            s.closed = true;
            var M = L.property("ADBE Mask Parade").addProperty("ADBE Mask Atom"); M.name = "Rounded corners";
            M.property("ADBE Mask Shape").setValue(s); M.property("ADBE Mask Feather").setValue([1, 1]);
        }
        function panel(comp, name, x, y, w, radius, audio) {
            var L = C.layers.add(comp); L.name = name;
            var s = w / 1080 * 100, T = L.property("ADBE Transform Group");
            T.property("ADBE Anchor Point").setValue([0, 0]); T.property("ADBE Position").setValue([x, y]);
            T.property("ADBE Scale").setValue([s, s]);
            rounded(L, 1080, 1920, radius * 100 / s);
            if (!audio && L.hasAudio) L.audioEnabled = false;
            return L;
        }
        // measured from the reference (378 x 649 screenshot, scaled x 2.857): before 360 x 640, after 540 x 960
        panel(TALK, "BEFORE: raw cut (Talk comp, audio off)", 51, 644, 360, 28, false);
        panel(MAIN, "AFTER: final reel (MAIN comp, with sound)", 451, 427, 540, 28, true);

        function label(text, font, size, x, base, col, just) {
            var L = C.layers.addText(text), sp = L.property("ADBE Text Properties").property("ADBE Text Document"), td = sp.value;
            td.resetCharStyle(); td.resetParagraphStyle(); td.font = font; td.fontSize = size; td.applyFill = true; td.fillColor = col;
            td.applyStroke = false; td.tracking = -10; td.justification = just; sp.setValue(td);
            L.property("ADBE Transform Group").property("ADBE Position").setValue([x, base, 0]); L.name = "Label: " + text;
            if (sp.value.font != font) log("FONT MISSING " + font);
            return L;
        }
        var INK = [0.07, 0.07, 0.07];
        label("before", "Inter-SemiBold", 52, 55, 630, INK, ParagraphJustification.LEFT_JUSTIFY);
        label("after", "Inter-SemiBold", 60, 457, 412, INK, ParagraphJustification.LEFT_JUSTIFY);
        label("@yourhandle", "Inter-Medium", 36, 540, 1521, [0.22, 0.22, 0.22], ParagraphJustification.CENTER_JUSTIFY);

        app.endUndoGroup();
        C.openInViewer();
        log("added " + NAME + " with " + C.numLayers + " layers; project not saved (dirty=" + P.dirty + ")");
    } catch (e) { log("ERROR " + e.toString() + " line " + e.line); }
    LOG.close();
})();
