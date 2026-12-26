// Windows of one process, front to back: winid PID   prints number x y width height
import CoreGraphics
import Foundation
let pid = Int(CommandLine.arguments[1])!
for w in CGWindowListCopyWindowInfo([.optionAll], kCGNullWindowID) as! [[String: Any]] where (w[kCGWindowOwnerPID as String] as? Int) == pid {
    let b = w[kCGWindowBounds as String] as! [String: Any]
    if (b["Height"] as! Double) > 60 { print(w[kCGWindowNumber as String]!, b["X"]!, b["Y"]!, b["Width"]!, b["Height"]!, (w[kCGWindowIsOnscreen as String] as? Bool ?? false) ? "shown" : "hidden") }
}
