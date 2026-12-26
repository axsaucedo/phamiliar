// A window of our own that stands behind all others, moves after 2 s, shrinks after 4 and goes away after 6. To try what follows a window.
import AppKit
let app = NSApplication.shared
app.setActivationPolicy(.accessory)
let w = NSWindow(contentRect: CGRect(x: 300, y: 300, width: 700, height: 420), styleMask: [.borderless], backing: .buffered, defer: false)
w.backgroundColor = .black
w.orderBack(nil)
func after(_ s: Double, _ f: @escaping () -> Void) { DispatchQueue.main.asyncAfter(deadline: .now() + s, execute: f) }
after(2) { w.setFrameOrigin(NSPoint(x: 420, y: 360)) }
after(4) { w.setFrame(CGRect(x: 420, y: 360, width: 400, height: 260), display: true) }
after(6) { w.orderOut(nil) }
after(8) { exit(0) }
app.run()
