// The ghost and its bubble as a scene of e2d: e2d mascot.js FILE   (FILE holds what it says; default ../../tmp/say.txt)
// It fills the pane it is in, and only that pane. q ends it.
const say = args[0] || here + "/../../tmp/say.txt";
stage.background = "#0d0718";
const ghost = group({ id: "ghost", draggable: true });
const image_ = stage.add(ghost).add(image({ id: "body", src: here + "/../../plugins/phamiliar/ghost/00.png", x: -84, y: -84, width: 168, height: 168 }));
const bubble = stage.add(group({ id: "bubble", visible: false }));
let words = "", side = 1, n = 0, until = 0;

function layout() {
  stage.width = screen.width; stage.height = screen.height;
  const p = ghost.x ? ghost : { x: screen.width - 120, y: screen.height - 110 };
  ghost.x = Math.max(84, Math.min(p.x, screen.width - 84)); ghost.y = Math.max(84, Math.min(p.y, screen.height - 84));
  talk();
}
// The bubble stands beside the ghost, on the side with more room, and is as large as its words.
function talk() {
  for (const c of [...bubble.children]) c.remove();
  if (!words) return;
  const wide = Math.min(420, Math.max(120, screen.width - 200)), w = Math.min(wide, textWidth(words, 28, 400) + 4), h = textHeight(words, 28, w, 400);
  side = ghost.x > screen.width / 2 ? -1 : 1;
  const x = side < 0 ? -w - 90 : 50, y = -h - 90;
  const line = { type: "linear", x1: 0, y1: 0, x2: 1, y2: 0, stops: [[0, "#00b0ff"], [0.5, "#a870ff"], [1, "#ff5e87"]] };
  bubble.add(rect({ x, y, width: w + 44, height: h + 32, radius: 20, fill: "#180d2c", stroke: line, strokeWidth: 3 }));
  bubble.add(text({ x: x + 22, y: y + 16, width: w + 2, text: words, fontSize: 28, fill: "#f1eaff" }));
  follow();
}
function follow() { bubble.x = ghost.x; bubble.y = Math.max(ghost.y, textHeight(words || " ", 28, 420, 400) + 95); }
function wake() { until = performance.now() + 6000; if (!moving) moving = onFrame(turn); }
let moving = null, last = 0;
function turn(t) {
  if (performance.now() > until) { moving(); moving = null; return; }
  if (t - last > 0.08) { last = t; n = (n + 2) % 24; image_.src = here + "/../../plugins/phamiliar/ghost/" + String(n).padStart(2, "0") + ".png"; }
}
ghost.on("drag", () => { follow(); wake(); });
ghost.on("drop", talk);
ghost.on("click", () => { bubble.visible = !bubble.visible; wake(); });
onFile(say, (s) => { words = s.trim(); bubble.visible = words !== ""; talk(); wake(); });
on("resize", layout);
on("key", ({ key }) => { if (key === "q") quit(0); });
layout(); wake();
