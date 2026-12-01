// Shared After Effects builder (ExtendScript, ES3). tools/ae_export/ae_export.py writes
//   <bundle>/build.jsx = "var D = <manifest json>;" + this file
// and After Effects runs it (osascript DoScriptFile, or File > Scripts > Run Script File).
// Manifest format: tools/ae_export/README.md. Relative file paths resolve against the bundle folder.
var ROOT = File($.fileName).parent.fsName;
var LOG = [];
function log(s) { LOG.push(s); }
function writeLog() { var f = new File(ROOT + "/build_log.txt"); f.open("w"); f.write(LOG.join("\n")); f.close(); }
function abs(p) { return (p.charAt(0) == "/" || p.indexOf(":") == 1) ? p : ROOT + "/" + p; }
var MARK = "_built by ae_export";
var FOLDERS = {}, ITEMS = {}, COMPS = {};
function folderFor(name) {
    if (!name) return null;
    if (!FOLDERS[name]) FOLDERS[name] = app.project.items.addFolder(name);
    return FOLDERS[name];
}
function imp(path) {
    var a = abs(path);
    if (ITEMS[a]) return ITEMS[a];
    var f = new File(a), it;
    if (f.exists) it = app.project.importFile(new ImportOptions(f));
    else {   // raw footage not shipped with the bundle: a stand-in to relink (File > Replace Footage > File)
        it = app.project.importPlaceholder(f.name, 1920, 1080, 30, 3600);
        log("STAND-IN for missing " + a + " (relink it with File > Replace Footage > File)");
    }
    it.parentFolder = folderFor("Footage, stills and audio"); ITEMS[a] = it; return it;
}
var INF = 33.3333;
var PROPS = {
    anchor: ["ADBE Transform Group", "ADBE Anchor Point"], position: ["ADBE Transform Group", "ADBE Position"],
    scale: ["ADBE Transform Group", "ADBE Scale"], rotation: ["ADBE Transform Group", "ADBE Rotate Z"],
    opacity: ["ADBE Transform Group", "ADBE Opacity"], audio: ["ADBE Audio Group", "ADBE Audio Levels"]
};
function prop(L, key) { var p = PROPS[key]; return L.property(p[0]).property(p[1]); }
function fit(p, v) {          // pad 2D values for 3D properties (text layer positions are 3D)
    if (v instanceof Array && p.value instanceof Array && p.value.length == 3 && v.length == 2) return [v[0], v[1], p.value[2]];
    return v;
}
// spec: {interp: "bezier"|"linear"|"hold", k: [[t, v, inSpeed, outSpeed, inInfluence, outInfluence], ...]}
function setKeys(p, spec) {
    var k = spec.k, interp = spec.interp || "linear", spatial = p.isSpatial;
    for (var i = 0; i < k.length; i++) p.setValueAtTime(k[i][0], fit(p, k[i][1]));
    for (var i = 0; i < k.length; i++) {
        var idx = p.nearestKeyIndex(k[i][0]);
        if (interp == "hold") { p.setInterpolationTypeAtKey(idx, KeyframeInterpolationType.HOLD, KeyframeInterpolationType.HOLD); continue; }
        if (interp == "linear") { p.setInterpolationTypeAtKey(idx, KeyframeInterpolationType.LINEAR, KeyframeInterpolationType.LINEAR); continue; }
        p.setInterpolationTypeAtKey(idx, KeyframeInterpolationType.BEZIER, KeyframeInterpolationType.BEZIER);
        var dims = (spatial || !(p.value instanceof Array)) ? 1 : p.value.length;
        var ein = [], eout = [];
        for (var d = 0; d < dims; d++) {
            ein.push(new KeyframeEase(k[i][2] || 0, k[i].length > 4 ? k[i][4] : INF));
            eout.push(new KeyframeEase(k[i][3] || 0, k[i].length > 5 ? k[i][5] : INF));
        }
        p.setTemporalEaseAtKey(idx, ein, eout);
        if (spatial) { var z = p.value.length == 3 ? [0, 0, 0] : [0, 0]; p.setSpatialTangentsAtKey(idx, z, z); }
    }
}
function setEffectProp(e, name, v, L) {
    var p = e.property(name);
    if (p === null) throw new Error("effect " + e.matchName + " has no property " + name);
    if (v === "$self") v = L.index;
    p.setValue(v);
}
function addEffects(L, list) {
    for (var i = 0; i < list.length; i++) {
        var s = list[i], e = L.property("ADBE Effect Parade").addProperty(s.match);
        if (s.name) e.name = s.name;
        for (var n in s.props) setEffectProp(e, n, s.props[n], L);
        if (s.keys) for (var n in s.keys) setKeys(e.property(n), s.keys[n]);
        if (s.enabled === false) e.enabled = false;
    }
}
function addMasks(L, list) {
    for (var i = 0; i < list.length; i++) {
        var m = list[i], s = new Shape();
        if (m.rounded) {
            var x = m.rounded[0], y = m.rounded[1], w = m.rounded[2], h = m.rounded[3], r = m.rounded[4], k = 0.5523 * r;
            s.vertices = [[x + r, y], [x + w - r, y], [x + w, y + r], [x + w, y + h - r], [x + w - r, y + h], [x + r, y + h], [x, y + h - r], [x, y + r]];
            s.inTangents = [[-k, 0], [0, 0], [0, -k], [0, 0], [k, 0], [0, 0], [0, k], [0, 0]];
            s.outTangents = [[0, 0], [k, 0], [0, 0], [0, k], [0, 0], [-k, 0], [0, 0], [0, -k]];
        } else { s.vertices = m.points; }
        s.closed = true;
        var M = L.property("ADBE Mask Parade").addProperty("ADBE Mask Atom"); if (m.name) M.name = m.name;
        M.property("ADBE Mask Shape").setValue(s);
        if (m.feather) M.property("ADBE Mask Feather").setValue([m.feather, m.feather]);
        if (m.mode == "subtract") M.maskMode = MaskMode.SUBTRACT;
    }
}
var BLEND = { add: "ADD", screen: "SCREEN", multiply: "MULTIPLY", overlay: "OVERLAY", soft_light: "SOFT_LIGHT", normal: "NORMAL" };
var JUST = { left: "LEFT_JUSTIFY", center: "CENTER_JUSTIFY", right: "RIGHT_JUSTIFY" };

function addLayer(C, s) {
    var L;
    if (s.type == "footage" || s.type == "image" || s.type == "audio") L = C.layers.add(imp(s.file));
    else if (s.type == "comp") L = C.layers.add(COMPS[s.comp]);
    else if (s.type == "solid" || s.type == "adjustment") {
        L = C.layers.addSolid(s.color || [1, 1, 1], s.name || "Solid", s.w || C.width, s.h || C.height, 1, C.duration);
        if (s.type == "adjustment") L.adjustmentLayer = true;
    } else if (s.type == "text") {
        L = C.layers.addText(s.text);
        var sp = L.property("ADBE Text Properties").property("ADBE Text Document"), td = sp.value;
        td.resetCharStyle(); td.resetParagraphStyle();
        td.font = s.font; td.fontSize = s.size; td.tracking = s.tracking || 0;
        if (s.fill === null) td.applyFill = false; else { td.applyFill = true; td.fillColor = s.fill || [1, 1, 1]; }   // fill: null = outline only
        if (s.stroke) { td.applyStroke = true; td.strokeColor = s.stroke.color; td.strokeWidth = s.stroke.width; td.strokeOverFill = !!s.stroke.over; }
        else td.applyStroke = false;
        if (s.leading) { td.autoLeading = false; td.leading = s.leading; }
        td.justification = ParagraphJustification[JUST[s.justify || "left"]];
        sp.setValue(td);
        if (sp.value.font != s.font) log("FONT MISSING " + s.font + " (got " + sp.value.font + ") on " + s.text);
    } else throw new Error("unknown layer type " + s.type);
    if (s.name) L.name = s.name;
    if (s.start !== undefined) L.startTime = s.start;
    if (s.freeze !== undefined) {                       // hold one source frame for the whole layer
        L.timeRemapEnabled = true;
        var tr = L.property("ADBE Time Remapping");
        for (var k = 1; k <= tr.numKeys; k++) tr.setValueAtKey(k, s.freeze);
    }
    if (s["in"] !== undefined) L.inPoint = s["in"];
    if (s.out !== undefined) L.outPoint = s.out;
    var T = s.transform || {};
    for (var key in T) { if (key == "audio" && !L.hasAudio) continue; prop(L, key).setValue(fit(prop(L, key), T[key])); }
    if (s.keys) for (var key in s.keys) { if (key == "audio" && !L.hasAudio) continue; setKeys(prop(L, key), s.keys[key]); }
    if (s.blend) L.blendingMode = BlendingMode[BLEND[s.blend]];
    if (s.effects) addEffects(L, s.effects);
    if (s.masks) addMasks(L, s.masks);
    if (s.audio === false && L.hasAudio) L.audioEnabled = false;   // stand-ins have no audio: relinking brings it back
    if (s.enabled === false) L.enabled = false;
    if (s.label) L.label = s.label;
    return L;
}

function prepareProject() {
    var mine = false;
    for (var i = 1; i <= app.project.numItems; i++) if (app.project.item(i).name == MARK) mine = true;
    var target = new File(abs(D.aep)).fsName;
    var ours = app.project.file !== null && app.project.file.fsName == target;
    if (mine || ours) { app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES); }
    else if (app.project.file === null) {
        for (var i = 1; i <= app.project.numItems; i++)
            if (!(app.project.item(i) instanceof FolderItem)) { log("ABORT: an unsaved project with content is open; save or close it first"); return false; }
        app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES);
    } else if (app.project.dirty) { log("ABORT: the open project has unsaved changes; save or close it first"); return false; }
    app.newProject();
    app.project.bitsPerChannel = D.bpc || 8;
    app.project.items.addFolder(MARK);
    return true;
}

// His rule (reel-21): the preview must play at the comp's own frame rate. A fixed preview rate left from another
// reel (30 from a 29.97 one) played a 23.976 comp 25 % fast with chipmunk audio. Both preview shortcuts -> Auto.
function previewFollowsComp() {
    var T = PREFType.PREF_Type_MACHINE_SPECIFIC, secs = ["Unified Preview Options Spacebar", "Unified Preview Options Shift-Spacebar"];
    try {
        for (var i = 0; i < secs.length; i++) {
            var was = app.preferences.getPrefAsString(secs[i], "Frame Rate", T);
            if (was != "Auto") { app.preferences.savePrefAsString(secs[i], "Frame Rate", "Auto", T); log("preview frame rate " + secs[i] + ": " + was + " -> Auto"); }
        }
        app.preferences.saveToDisk(); app.preferences.reload();
    } catch (e) { log("WARNING could not set the preview frame rate to Auto: " + e.toString()); }
    for (var c in COMPS) log("comp frame rate " + COMPS[c].name + ": " + COMPS[c].frameRate.toFixed(3) + " fps (preview: Auto)");
}

function build() {
    if (!prepareProject()) return;
    for (var i = 0; i < D.comps.length; i++) {          // precomps first: the manifest lists them before their users
        var c = D.comps[i];
        var C = app.project.items.addComp(c.name, c.w, c.h, 1, c.dur, c.fps);
        C.parentFolder = folderFor(c.folder || "Comps");
        if (c.bg) C.bgColor = c.bg;
        COMPS[c.id] = C;
        for (var j = 0; j < c.layers.length; j++) {        // bottom to top
            try { addLayer(C, c.layers[j]); }
            catch (e) { throw new Error(c.name + " / layer " + (j + 1) + " (" + (c.layers[j].name || c.layers[j].type) + "): " + e.toString()); }
        }
        if (c.markers) for (var j = 0; j < c.markers.length; j++)
            C.markerProperty.setValueAtTime(c.markers[j][0], new MarkerValue(c.markers[j][1]));
        log("comp " + c.name + ": " + C.numLayers + " layers");
    }
    if (D.open) COMPS[D.open].openInViewer();
    previewFollowsComp();
    app.project.save(new File(abs(D.aep)));
    log("saved " + abs(D.aep));
    if (D.check && D.check.times && D.check.times.length) {
        var dir = new Folder(ROOT + "/check"); if (!dir.exists) dir.create();
        for (var i = 0; i < D.check.comps.length; i++) for (var j = 0; j < D.check.times.length; j++) {
            var t = D.check.times[j], tag = ("0000" + Math.round(t * 10)).slice(-5);
            COMPS[D.check.comps[i]].saveFrameToPng(t, new File(ROOT + "/check/" + D.check.comps[i] + "_" + tag + ".png"));
        }
        log("check frames: " + D.check.comps.length * D.check.times.length);
    }
}
try { build(); } catch (e) { log("ERROR " + e.toString() + (e.line ? " (script line " + e.line + ")" : "")); }
writeLog();
