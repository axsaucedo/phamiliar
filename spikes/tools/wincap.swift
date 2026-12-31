// From ph's own spikes (looks-shader-2/tools), with one thing added: NUMBER,NUMBER records several windows together, over the first one's place.
// Record ONE window (by CGWindowID) with ScreenCaptureKit and nothing else on screen.
// usage: wincap <windowid> <seconds> <outdir>   writes outdir/f00000.jpg ... at up to 60 fps,
// plus outdir/times.txt with one capture timestamp per frame (for frame pacing).
import Foundation
import ScreenCaptureKit
import CoreImage
import CoreMedia

let args = CommandLine.arguments
let wids = args[1].split(separator: ",").map { CGWindowID(UInt32($0)!) }, wid = wids[0]
let secs = Double(args[2])!
let times_only = args.count > 4   // any 4th argument: up to 120 fps, timestamps only
let out = URL(fileURLWithPath: args[3])
try? FileManager.default.createDirectory(at: out, withIntermediateDirectories: true)

final class Sink: NSObject, SCStreamOutput {
    var n = 0
    var times: [String] = []
    let ctx = CIContext()
    func stream(_ s: SCStream, didOutputSampleBuffer sb: CMSampleBuffer, of type: SCStreamOutputType) {
        guard type == .screen, let px = sb.imageBuffer else { return }
        // skip frames ScreenCaptureKit marks as unchanged (idle/blank) so the timing log shows real updates
        if let att = CMSampleBufferGetSampleAttachmentsArray(sb, createIfNecessary: false) as? [[SCStreamFrameInfo: Any]],
           let raw = att.first?[.status] as? Int, SCFrameStatus(rawValue: raw) != .complete { return }
        if times_only { times.append(String(format: "%.4f", CMSampleBufferGetPresentationTimeStamp(sb).seconds)); n += 1; return }
        let img = CIImage(cvPixelBuffer: px)
        let url = out.appendingPathComponent(String(format: "f%05d.jpg", n))
        try? ctx.writeJPEGRepresentation(of: img, to: url, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!, options: [:])
        times.append(String(format: "%.4f", CMSampleBufferGetPresentationTimeStamp(sb).seconds))
        n += 1
    }
}

nonisolated(unsafe) var stop = false
let sink = Sink()
let sem = DispatchSemaphore(value: 0)
_ = Task {
    let content = try await SCShareableContent.excludingDesktopWindows(false, onScreenWindowsOnly: false)
    guard let win = content.windows.first(where: { $0.windowID == wid }) else { print("window not found"); exit(1) }
    let several = wids.count > 1, screen = content.displays.first { $0.frame.contains(CGPoint(x: win.frame.midX, y: win.frame.midY)) } ?? content.displays[0]
    let filter = several ? SCContentFilter(display: screen, including: content.windows.filter { wids.contains($0.windowID) }) : SCContentFilter(desktopIndependentWindow: win)
    let cfg = SCStreamConfiguration()
    cfg.width = Int(win.frame.width * 2); cfg.height = Int(win.frame.height * 2)
    cfg.minimumFrameInterval = CMTime(value: 1, timescale: times_only ? 120 : 60)
    cfg.showsCursor = false
    if several { cfg.sourceRect = win.frame.offsetBy(dx: -screen.frame.minX, dy: -screen.frame.minY) }
    let stream = SCStream(filter: filter, configuration: cfg, delegate: nil)
    try stream.addStreamOutput(sink, type: .screen, sampleHandlerQueue: DispatchQueue(label: "cap"))
    try await stream.startCapture()
    // SIGINT ends the recording early and still writes times.txt
    signal(SIGINT) { _ in stop = true }
    let end = Date().addingTimeInterval(secs)
    while !stop && Date() < end { try await Task.sleep(nanoseconds: 50_000_000) }
    try await stream.stopCapture()
    try sink.times.joined(separator: "\n").write(to: out.appendingPathComponent("times.txt"), atomically: true, encoding: .utf8)
    print("frames", sink.n)
    sem.signal()
}
sem.wait()
