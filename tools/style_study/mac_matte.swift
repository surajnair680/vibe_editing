// mac_matte.swift: person matte with Apple Vision (no installs) for testing a child kit on a Mac.
//   swift tools/style_study/mac_matte.swift <dir of PNG frames> <out dir>   -> one white-on-black mask PNG per frame

import Vision; import AppKit; import CoreImage
let args = CommandLine.arguments; let inDir = args[1], outDir = args[2]
let files = try! FileManager.default.contentsOfDirectory(atPath: inDir).filter { $0.hasSuffix(".png") }.sorted()
let ctx = CIContext()
for f in files {
  let url = URL(fileURLWithPath: inDir + "/" + f)
  guard let ci = CIImage(contentsOf: url) else { continue }
  let req = VNGeneratePersonSegmentationRequest(); req.qualityLevel = .accurate; req.outputPixelFormat = kCVPixelFormatType_OneComponent8
  try! VNImageRequestHandler(ciImage: ci).perform([req])
  guard let pb = req.results?.first?.pixelBuffer else { continue }
  var m = CIImage(cvPixelBuffer: pb)
  m = m.transformed(by: CGAffineTransform(scaleX: ci.extent.width / m.extent.width, y: ci.extent.height / m.extent.height))
  let cg = ctx.createCGImage(m, from: ci.extent)!
  let rep = NSBitmapImageRep(cgImage: cg); try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: outDir + "/" + f))
}
print("masks:", files.count)
