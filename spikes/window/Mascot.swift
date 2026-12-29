// Mascot [--pid PID]: the ghost in a see-through macOS window of its own, over a window of Ghostty, which it follows.
// It asks for no permission, is in no Dock and never takes the focus. Click: bubble away and back. Drag: move it.
// MASCOT_GHOST is the folder of its pictures. MASCOT_SAY is the file with its words, and MASCOT_WAITS, if there is one, a file whose
// words come first. MASCOT_AT is the file that keeps its place.
import AppKit

let env = ProcessInfo.processInfo.environment
let ghosts = env["MASCOT_GHOST"] ?? "ghost", atFile = env["MASCOT_AT"]
let sayFiles = [env["MASCOT_WAITS"], env["MASCOT_SAY"] ?? "say.txt"].compactMap { $0 }
let frames = (0..<24).compactMap { NSImage(contentsOfFile: String(format: "%@/%02d.png", ghosts, $0)) }
let only = CommandLine.arguments.firstIndex(of: "--pid").flatMap { CommandLine.arguments.dropFirst($0 + 1).first }.flatMap { Int($0) }
guard frames.count == 24 else { print("no pictures in \(ghosts)"); exit(1) }

struct Target { var id: Int, frame: CGRect }

/// The window of Ghostty that is furthest in front, in the coordinates of the screen's top. Bounds need no permission; titles would.
func target() -> Target? {
    let all = CGWindowListCopyWindowInfo([.optionOnScreenOnly, .excludeDesktopElements], kCGNullWindowID) as? [[String: Any]] ?? []
    for w in all where w[kCGWindowLayer as String] as? Int == 0 {
        let pid = w[kCGWindowOwnerPID as String] as? Int
        guard only != nil ? pid == only : w[kCGWindowOwnerName as String] as? String == "Ghostty" else { continue }
        guard let b = w[kCGWindowBounds as String] as? NSDictionary, let r = CGRect(dictionaryRepresentation: b), r.height > 100 else { continue }
        return Target(id: w[kCGWindowNumber as String] as! Int, frame: r)
    }
    return nil
}

final class Ghost: NSView {
    static let side: CGFloat = 84, font = NSFont(descriptor: NSFont.systemFont(ofSize: 13).fontDescriptor.withDesign(.rounded)!, size: 13)!
    var n = 0, text = "", open = true, left = true, bubble = CGRect.zero
    var grabbed: NSPoint?, moved = false
    var dropped: () -> Void = {}, woken: () -> Void = {}
    override var isFlipped: Bool { true }
    override func acceptsFirstMouse(for event: NSEvent?) -> Bool { true }

    var words: NSAttributedString { NSAttributedString(string: text, attributes: [.font: Ghost.font, .foregroundColor: NSColor(red: 0.945, green: 0.918, blue: 1, alpha: 1)]) }
    var ghost: CGRect { CGRect(x: left ? bounds.width - Ghost.side : 0, y: bounds.height - Ghost.side, width: Ghost.side, height: Ghost.side) }

    /// The size of the window that ghost and bubble need, and where the bubble is in it.
    func fit() -> CGSize {
        guard open, !text.isEmpty else { bubble = .zero; return CGSize(width: Ghost.side, height: Ghost.side) }
        let r = words.boundingRect(with: CGSize(width: 240, height: 200), options: [.usesLineFragmentOrigin])
        let b = CGSize(width: ceil(r.width) + 24, height: ceil(r.height) + 18)
        let w = b.width + Ghost.side * 0.75
        bubble = CGRect(x: left ? 1 : w - b.width - 1, y: 1, width: b.width, height: b.height)
        return CGSize(width: w + 1, height: b.height + Ghost.side + 2)
    }

    override func draw(_ dirty: NSRect) {
        frames[n].draw(in: ghost, from: .zero, operation: .sourceOver, fraction: 1, respectFlipped: true, hints: [.interpolation: NSImageInterpolation.high.rawValue])
        guard bubble.width > 0 else { return }
        let p = NSBezierPath(roundedRect: bubble, xRadius: 11, yRadius: 11), x = left ? bubble.maxX - 22 : bubble.minX + 22, d: CGFloat = left ? 1 : -1
        let t = NSBezierPath()
        t.move(to: NSPoint(x: x - 7 * d, y: bubble.maxY - 0.5)); t.line(to: NSPoint(x: x + 11 * d, y: bubble.maxY + 11)); t.line(to: NSPoint(x: x + 7 * d, y: bubble.maxY - 0.5))
        let line = NSColor(red: 0.66, green: 0.44, blue: 1, alpha: 1), ground = NSColor(red: 0.094, green: 0.051, blue: 0.173, alpha: 1)
        line.setStroke(); ground.setFill()
        p.lineWidth = 1.5; p.fill(); p.stroke(); t.fill(); t.lineWidth = 1.5; t.stroke()
        words.draw(with: bubble.insetBy(dx: 12, dy: 9), options: [.usesLineFragmentOrigin])
    }

    override func mouseDown(with e: NSEvent) { grabbed = e.locationInWindow; moved = false; woken() }
    override func mouseDragged(with e: NSEvent) {
        guard let g = grabbed, let w = window else { return }
        let p = e.locationInWindow, o = w.frame.origin
        guard moved || hypot(p.x - g.x, p.y - g.y) > 2 else { return }
        moved = true
        w.setFrameOrigin(NSPoint(x: o.x + p.x - g.x, y: o.y + p.y - g.y))
        woken()
    }
    override func mouseUp(with e: NSEvent) {
        grabbed = nil
        if !moved { open.toggle() }
        dropped()
    }
}

final class App: NSObject, NSApplicationDelegate {
    let panel = NSPanel(contentRect: CGRect(x: 0, y: 0, width: 84, height: 84), styleMask: [.borderless, .nonactivatingPanel], backing: .buffered, defer: false)
    let view = Ghost()
    var at = CGPoint(x: 0.93, y: 0.9)      // the middle of the ghost, in parts of Ghostty's window
    var over: Target?, awake = Date(), motion: Timer?, watch: [DispatchSourceFileSystemObject] = []

    func applicationDidFinishLaunching(_: Notification) {
        panel.isOpaque = false; panel.backgroundColor = .clear; panel.hasShadow = false; panel.hidesOnDeactivate = false
        panel.collectionBehavior = [.fullScreenAuxiliary, .ignoresCycle]
        panel.contentView = view
        view.dropped = { [self] in dropped() }
        view.woken = { [self] in wake() }
        let kept = atFile.flatMap { try? String(contentsOfFile: $0, encoding: .utf8) }?.split(separator: " ").compactMap { Double($0) } ?? []
        if kept.count == 2 { at = CGPoint(x: min(max(kept[0], 0), 1), y: min(max(kept[1], 0), 1)) }
        for f in sayFiles {
            try? FileManager.default.createDirectory(atPath: (f as NSString).deletingLastPathComponent, withIntermediateDirectories: true)
            if !FileManager.default.fileExists(atPath: f) { FileManager.default.createFile(atPath: f, contents: nil) }
            let s = DispatchSource.makeFileSystemObjectSource(fileDescriptor: open(f, O_EVTONLY), eventMask: [.write, .extend, .attrib]  /* to empty a file is only that */, queue: .main)
            s.setEventHandler { [self] in say() }
            s.resume(); watch.append(s)
        }
        say()
        // Nobody tells a program without the accessibility permission that another's window moved, so we look: 10 times a second.
        let t = Timer(timeInterval: 0.1, repeats: true) { [self] _ in follow() }
        t.tolerance = 0.03
        RunLoop.main.add(t, forMode: .common)
        if env["MASCOT_TEST"] != nil { signal(SIGUSR1) { _ in DispatchQueue.main.async { me.test() } } }
    }

    /// For a test: a hand inside this app, so that the real pointer is not touched. Says too who would get a click.
    func test() {
        func hit(_ p: NSPoint) -> String {
            var n = 0
            for _ in 0..<60 {
                n = NSWindow.windowNumber(at: p, belowWindowWithWindowNumber: n)
                if n == panel.windowNumber { return "the mascot" }
                if n == over?.id { return "Ghostty" }
                if n == 0 { break }
            }
            return "nobody"
        }
        let f = panel.frame, g = view.ghost
        let body = NSPoint(x: f.minX + g.midX, y: f.minY + g.height / 2), corner = NSPoint(x: f.minX + g.minX + 3, y: f.minY + g.height - 3)
        pointer = body
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.3) { [self] in print("a click on the ghost goes to \(hit(body))"); pointer = corner }
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.6) { [self] in print("a click on its clear corner goes to \(hit(corner))"); pointer = nil; fflush(stdout); drag() }
    }

    func drag() {
        let g = view.ghost
        func hand(_ t: NSEvent.EventType, _ p: NSPoint) {
            panel.sendEvent(NSEvent.mouseEvent(with: t, location: p, modifierFlags: [], timestamp: 0, windowNumber: panel.windowNumber, context: nil, eventNumber: 0, clickCount: 1, pressure: 1)!)
        }
        let start = NSPoint(x: g.midX, y: g.height / 2)
        hand(.leftMouseDown, start)
        var i = 0
        Timer.scheduledTimer(withTimeInterval: 0.02, repeats: true) { t in
            hand(.leftMouseDragged, NSPoint(x: start.x - 7, y: start.y + 4)); i += 1
            if i == 60 { t.invalidate(); hand(.leftMouseUp, start); print("dropped at \(me.at)"); fflush(stdout) }
        }
    }

    func say() {
        let all = sayFiles.map { ((try? String(contentsOfFile: $0, encoding: .utf8)) ?? "").trimmingCharacters(in: .whitespacesAndNewlines) }
        view.text = all.first { !$0.isEmpty } ?? ""
        view.open = true
        place(); wake()
    }

    /// It moves for 6 seconds after something happened, and then stands still with no timer of its own.
    func wake() {
        awake = Date().addingTimeInterval(6)
        guard motion == nil else { return }
        let t = Timer(timeInterval: 1 / 12, repeats: true) { [self] _ in
            view.n = (view.n + 2) % 24
            view.setNeedsDisplay(view.ghost)
            if Date() > awake { motion?.invalidate(); motion = nil }
        }
        RunLoop.main.add(t, forMode: .common); motion = t
    }

    /// Whether a place on the screen is on the ghost or its bubble. macOS gives a window every click in its box, clear or not,
    /// so while the pointer is on nothing of ours the window lets the mouse through.
    func ours(_ p: NSPoint) -> Bool {
        let q = CGPoint(x: p.x - panel.frame.minX, y: panel.frame.maxY - p.y)
        if view.bubble.contains(q) { return true }
        guard view.ghost.contains(q) else { return false }
        let k = CGFloat(solid.pixelsWide) / Ghost.side
        return (solid.colorAt(x: Int((q.x - view.ghost.minX) * k), y: Int((q.y - view.ghost.minY) * k))?.alphaComponent ?? 0) > 0.15
    }
    var pointer: NSPoint?  // of a test
    let solid = NSBitmapImageRep(data: frames[0].tiffRepresentation!)!

    func follow() {
        guard view.grabbed == nil else { return }
        panel.ignoresMouseEvents = !ours(pointer ?? NSEvent.mouseLocation)
        let now = target()
        if now?.id != over?.id || now?.frame != over?.frame { over = now; place() }
        else if let o = over { panel.order(.above, relativeTo: o.id) }
    }

    var top: CGFloat { NSScreen.screens[0].frame.maxY }

    func place() {
        guard let o = over else { panel.orderOut(nil); return }
        view.left = at.x > 0.5
        let size = view.fit(), h = Ghost.side / 2
        let x = min(max(o.frame.minX + at.x * o.frame.width, o.frame.minX + h), o.frame.maxX - h)
        let y = min(max(o.frame.minY + at.y * o.frame.height, o.frame.minY + h), o.frame.maxY - h)
        panel.setFrame(CGRect(x: view.left ? x + h - size.width : x - h, y: top - (y + h), width: size.width, height: size.height), display: true)
        view.needsDisplay = true
        panel.order(.above, relativeTo: o.id)  // just over that window, and under all that is over it
    }

    func dropped() {
        guard let o = over else { return }
        let g = view.ghost, f = panel.frame
        at = CGPoint(x: (f.minX + g.midX - o.frame.minX) / o.frame.width, y: (top - f.maxY + g.midY - o.frame.minY) / o.frame.height)
        at = CGPoint(x: min(max(at.x, 0), 1), y: min(max(at.y, 0), 1))
        if let f = atFile { try? "\(at.x) \(at.y)".write(toFile: f, atomically: true, encoding: .utf8) }
        place()
    }
}

let app = NSApplication.shared, me = App()
app.delegate = me
app.setActivationPolicy(.accessory)
app.run()
