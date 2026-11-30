// Change only the bottom line of the open reel-21 showcase, then save it and write one still.
var ROOT = "/Users/seraphae/Desktop/vibe_editing/projects/reel-21/showcase";
var LOG = new File(ROOT + "/set_cta_log.txt"); LOG.open("w");
try {
    var P = app.project;
    if (!P.file || P.file.name != "reel-21-before-after.aep") throw "ABORT: open project is " + (P.file ? P.file.name : "untitled");
    var C = null; for (var i = 1; i <= P.numItems; i++) if (P.item(i) instanceof CompItem && P.item(i).name == "SHOWCASE before-after (reel-21)") C = P.item(i);
    var done = 0;
    for (var j = 1; j <= C.numLayers; j++) {
        var L = C.layer(j);
        if (L.name.indexOf("Label: @") == 0 || L.name.indexOf("Label: DM") == 0) {
            var sp = L.property("ADBE Text Properties").property("ADBE Text Document"), td = sp.value;
            td.text = 'DM "Reels" to get started'; sp.setValue(td); L.name = 'Label: DM "Reels" to get started'; done++;
        }
    }
    P.save();
    C.saveFrameToPng(27.5, new File(ROOT + "/stills/cta_27.5.png"));
    LOG.writeln("changed " + done + " layer(s), saved");
} catch (e) { LOG.writeln("ERROR " + e); }
LOG.close();
