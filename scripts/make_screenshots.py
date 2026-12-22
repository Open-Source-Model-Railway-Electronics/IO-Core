"""The screenshots in docs/images, made by the program itself (dark theme, English, Expert level).

    python scripts/make_screenshots.py <IOcoreGUI.exe> [names...]

Each shot opens an example board file offline (Configure mode) or opens a menu or dialog, and saves the
picture with --screenshot / --part / --crop (see main.cpp). The program uses its own fresh settings for this,
your own settings stay as they are. Qt's bin folder must be on PATH. The open drop-down lists are made by hand
and are not in this list.
"""
import subprocess, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
exe = sys.argv[1]
ex = os.path.join(ROOT, "software", "IOcore-Configurator", "examples")
out = os.path.join(ROOT, "docs", "images")
only = set(sys.argv[2:])
BASE = ["--lang", "en", "--theme", "dark", "--level", "expert", "--size", "1680x900"]
def f(name): return os.path.join(ex, name + ".json")
tut = os.path.join(ROOT, "docs", "tutorial")
def t(name): return os.path.join(tut, name + ".json")
SHOTS = {
  # name: (open file or None, extra args)
  "follow-input":        ("joystick-motor-servo", ["--part", "inputs", "--tab", "inputs", "--select", "0", "--crop", "0,0,500,500"]),
  "PWM":                 ("joystick-motor-servo", ["--part", "outputs", "--select", "0", "--crop", "0,0,500,400"]),
  "servo-explained":     ("servo-decoder-8-unifrog", ["--part", "outputs", "--select", "0", "--crop", "0,0,500,640"]),
  "detector-explained":  ("block-signals-3-colour", ["--part", "inputs", "--tab", "inputs", "--select", "1", "--crop", "0,0,500,300"]),   # input 2 = a plain Sensor
  "blockSignals_explained": ("block-signals-3-colour", ["--part", "outputs", "--select", "0", "--crop", "0,0,500,665"]),
  "analogInputs":        ("ladder-16-routes-a6-a7", ["--part", "inputs", "--tab", "inputs", "--select", "0", "--crop", "0,0,500,575"]),
  "joystick-canvas":     ("joystick-motor-servo", ["--tab", "inputs", "--select", "0", "--crop", "512,150,650,205"]),
  "routes_explained":    ("routes-demo", ["--tab", "inputs", "--select", "2", "--crop", "0,105,1170,765"]),
  "inputs_explained_2":  ("routes-demo", ["--tab", "inputs", "--select", "0", "--crop", "0,105,1170,765"]),
  "TX-link-output":      ("controller-board-link", ["--select", "0", "--crop", "508,105,1172,765"]),
  "TX-link-route":       ("controller-board-link", ["--tab", "inputs", "--select", "0", "--crop", "0,105,1170,765"]),
  # servo-output.png was made when this example still had DCC inputs; it has none now (import them), so the input side is empty
  "servo-output":        ("servo-decoder-8-unifrog", ["--select", "0", "--crop", "0,0,1680,872"]),
  "route-input":         ("routes-demo", ["--tab", "inputs", "--select", "2", "--crop", "0,0,1680,872"]),
  "signal-output":       ("routes-demo", ["--select", "4", "--crop", "0,0,1680,872"]),
  "flashTime":           ("coil-decoder-8", ["--part", "outputs", "--select", "0", "--crop", "0,0,500,500"]),
  "inputs_explained":    ("routes-demo", ["--part", "inputs", "--tab", "inputs", "--select", "0", "--crop", "0,0,500,300"]),
  "gui-elements":        ("routes-demo", ["--crop", "0,0,1100,110"]),
  "File":                (None, ["--part", "menu:File"]),
  "Board":               (None, ["--part", "menu:Board"]),
  "view":                (None, ["--part", "menu:View"]),
  "board-settings":      ("routes-demo", ["--part", "dialog", "--action", "Board settings"]),
  "update-firmware":     (None, ["--part", "dialog", "--action", "Flash firmware"]),
  # the steps of the lessons (docs/Tutorial.md): one panel of the lesson file, "Set it up"
  "tutorial/step-1-output":   ("T:lesson-01-coils-dcc", ["--part", "outputs", "--select", "0", "--crop", "0,0,500,500"]),
  "tutorial/step-1-input":    ("T:lesson-01-coils-dcc", ["--part", "inputs", "--tab", "inputs", "--select", "0", "--crop", "0,0,500,520"]),
  "tutorial/step-2-input":    ("T:lesson-02-coils-ladder", ["--part", "inputs", "--tab", "inputs", "--select", "0", "--crop", "0,0,500,520"]),
  "tutorial/step-3-servo":    ("T:lesson-03-servo-turnouts", ["--part", "outputs", "--select", "0", "--crop", "0,0,500,640"]),
  "tutorial/step-5-bounce":   ("T:lesson-05-servo-extras", ["--part", "outputs", "--select", "3", "--crop", "0,0,500,700"]),
  "tutorial/step-5-angles":   ("T:lesson-05-servo-extras", ["--part", "inputs", "--tab", "inputs", "--select", "4", "--crop", "0,0,500,640"]),
  "tutorial/step-6-action":   ("T:lesson-06-actions", ["--tab", "inputs", "--select", "5", "--crop", "0,105,1170,765"]),
  "tutorial/step-6-interlock": ("T:lesson-06-actions", ["--part", "dialog", "--action", "Board settings"]),
  "tutorial/step-7-signal":   ("T:lesson-07-signal-nl", ["--part", "outputs", "--select", "1", "--crop", "0,0,500,640"]),
  "tutorial/step-8-head":     ("T:lesson-08-signal-austria", ["--part", "outputs", "--select", "0", "--crop", "0,0,500,640"]),
  "tutorial/step-8-action":   ("T:lesson-08-signal-austria", ["--tab", "inputs", "--select", "1", "--crop", "0,105,1170,765"]),
  "tutorial/step-10-sender":  ("T:lesson-10a-sender", ["--tab", "inputs", "--select", "0", "--crop", "0,105,1170,765"]),
}
for name, (file, extra) in SHOTS.items():
    if only and name not in only: continue
    args = [exe] + BASE + (["--open", t(file[2:]) if file.startswith("T:") else f(file)] if file else []) + ["--screenshot", os.path.join(out, name + ".png")] + extra
    r = subprocess.run(args, timeout=60)
    print(name, r.returncode)
