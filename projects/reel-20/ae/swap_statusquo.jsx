// reel-20 v5: swap the AI (Codex) status quo image in the OPEN reel-20.aep for the licensed Adobe Stock clip 563426743.
// Touches only the layer "Status quo (Codex image)" in "Scene 9  status quo (17.25-20.35)", then removes the unused
// Codex footage item (its C2PA "made by ChatGPT" credentials travel into After Effects renders). One undo step. Does not save.
// Run: osascript -e 'tell application "Adobe After Effects 2027" to DoScriptFile "<this file>"'
(function () {
    var LOG = new File("/Users/seraphae/Desktop/vibe_editing/projects/reel-20/ae/swap_log.txt"); LOG.open("w");
    function log(s) { LOG.writeln(s); }
    try {
        var P = app.project;
        if (!P.file || P.file.name != "reel-20.aep") { log("ABORT: open project is " + (P.file ? P.file.name : "untitled")); LOG.close(); return; }
        var S9 = null, CODEX = null, FOLDER = null;
        for (var i = 1; i <= P.numItems; i++) {
            var it = P.item(i);
            if (it instanceof CompItem && it.name.indexOf("Scene 9") == 0) S9 = it;
            if (it instanceof FootageItem && it.name == "statusquo.png") CODEX = it;
            if (it instanceof FolderItem && it.name == "Footage, stills and audio") FOLDER = it;
        }
        if (!S9) { log("ABORT: Scene 9 comp not found"); LOG.close(); return; }
        var L = null;
        for (var j = 1; j <= S9.numLayers; j++) if (S9.layer(j).source == CODEX || S9.layer(j).name.indexOf("Status quo") == 0) L = S9.layer(j);
        if (!L) { log("ABORT: status quo layer not found"); LOG.close(); return; }

        app.beginUndoGroup("Swap status quo to Adobe Stock clip");
        var clip = P.importFile(new ImportOptions(new File("/Users/seraphae/Desktop/vibe_editing/projects/reel-20/assets/stock/563426743-shibuya-crowd.mov")));
        clip.name = "AdobeStock 563426743 Shibuya crowd.mov";
        if (FOLDER) clip.parentFolder = FOLDER;
        L.replaceSource(clip, false);
        L.name = "Status quo: Shibuya crowd (Adobe Stock 563426743, from 3.15 s)";
        var T = L.property("ADBE Transform Group");
        var props = ["ADBE Scale", "ADBE Position", "ADBE Anchor Point"];
        for (var k = 0; k < props.length; k++) { var p = T.property(props[k]); while (p.numKeys > 0) p.removeKey(1); }
        T.property("ADBE Anchor Point").setValue([540, 960]);
        T.property("ADBE Position").setValue([540, 960]);
        T.property("ADBE Scale").setValue([100, 100]);
        L.startTime = -3.19;                       // clip time 3.15 s at the scene's first frame (-3.19 matches the video frame for frame; its reader lands about 2 frames late)
        L.inPoint = 0; L.outPoint = S9.duration;
        if (L.hasAudio) L.audioEnabled = false;

        var removed = false;
        if (CODEX && CODEX.usedIn.length == 0) { CODEX.remove(); removed = true; }
        app.endUndoGroup();
        S9.openInViewer();
        log("swapped layer in " + S9.name + "; Codex item removed=" + removed + "; project not saved (dirty=" + P.dirty + ")");
    } catch (e) { log("ERROR " + e.toString() + " line " + e.line); }
    LOG.close();
})();
