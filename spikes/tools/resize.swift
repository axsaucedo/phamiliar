// Resize the only window of one process in small steps, as a hand on its corner would: resize <pid> in|out.
// Uses the accessibility API on that pid alone; it neither raises nor focuses anything.
import ApplicationServices
import Foundation
guard AXIsProcessTrusted() else { print("not trusted for accessibility: resize not tested"); exit(0) }
let app = AXUIElementCreateApplication(pid_t(CommandLine.arguments[1])!)
var v: CFTypeRef?
AXUIElementCopyAttributeValue(app, kAXWindowsAttribute as CFString, &v)
guard let w = (v as? [AXUIElement])?.first else { print("no window"); exit(0) }
AXUIElementCopyAttributeValue(w, kAXSizeAttribute as CFString, &v)
var size = CGSize.zero
AXValueGetValue(v as! AXValue, .cgSize, &size)
let from = size, sign: CGFloat = CommandLine.arguments[2] == "in" ? -1 : 1
for i in 1...40 {
    size = CGSize(width: from.width + sign * CGFloat(i) * 7, height: from.height + sign * CGFloat(i) * 4)
    AXUIElementSetAttributeValue(w, kAXSizeAttribute as CFString, AXValueCreate(.cgSize, &size)!)
    usleep(30000)
}
print("resized from \(from.width)x\(from.height) to \(size.width)x\(size.height) in 40 steps")
