# Week 09 Labs: A Living Factory Cell

![course](https://img.shields.io/badge/course-KMUTT%20ND69-1a2f5a?style=flat-square)
![track](https://img.shields.io/badge/track-ND03-6d28d9?style=flat-square)
![week](https://img.shields.io/badge/week-09-334155?style=flat-square)
![lang](https://img.shields.io/badge/lang-EN-2563eb?style=flat-square)
![kind](https://img.shields.io/badge/kind-labs-2e8b57?style=flat-square)

[Week 09 index](../README.md) · Lessons: [01 — Animation on a small screen](../lessons/01-animation-on-a-small-screen.md) · [02 — Robot arm kinematics](../lessons/02-robot-arm-kinematics.md)

Five labs, 25–35 minutes each. Each script in `labs/python/` is a **complete, working demo**: run it, follow what it prints, and read the code. The table under each lab explains the key parts, marked `# Step 1`–`# Step 3` in the code. Every lab

> **Exercises (optional):** the same labs with parts of the code left for you to write are in a separate folder, [`python/exercises/`](python/exercises/README.md). The demos here are complete and unchanged. draws on the board's screen, so **a board is needed** (ws28p or es3c28p).

| You have | Run labs with |
|---|---|
| **ws28p** (IMU + screen) | no flag — Labs 9.3 and 9.5 use the board's live motion |
| **es3c28p** (mic + screen) | `--replay` for Labs 9.3 and 9.5 — recorded motion drives them |

---

## 1. Setup (20 min)

### 1a. Python environment

Week 09 is **self-contained**: you need nothing from earlier weeks. Do this setup **before class** if you can: the first install downloads about 600 MB (TensorFlow).

**Python 3.11 is required** (the `robotos_edge` wheel is built for 3.11). Check, and install it if missing:

| | Check | Install |
|---|---|---|
| macOS | `python3.11 --version` | `brew install python@3.11` |
| Windows | `py -3.11 --version` | `winget install Python.Python.3.11` |

> **What is `.venv`?** A *virtual environment*: a private folder of Python packages for this week's labs only. While it is activated, `python`, `pip` and the `robotos` commands use that folder, so nothing clashes with other projects or other weeks. To start over, delete the `.venv` folder and create it again.

**Create the environment** (once):

```bash
cd nd3/docs/week09/labs/python
```

- **macOS / Linux:**
  ```bash
  python3.11 -m venv .venv
  source .venv/bin/activate
  ```
- **Windows (PowerShell):**
  ```powershell
  py -3.11 -m venv .venv
  .\.venv\Scripts\Activate.ps1
  ```
- **Windows (Git Bash):**
  ```bash
  py -3.11 -m venv .venv
  source .venv/Scripts/activate
  ```

Your prompt now starts with `(.venv)`. Then install everything with **one line** (copy the whole line). It first downloads the libraries (numpy, TensorFlow, pyserial; a few minutes the first time), then installs the course SDK `robotos_edge` from `labs/dist`. The second part only works after the first:

```bash
pip install -r requirements.txt; pip install -U --no-index -f ../dist robotos_edge
python -c "import robotos_edge as rk; from robotos_edge import scene; print(rk.__version__)"   # 0.2.2 or newer
```

**What the install line does:**

| Part | Meaning |
|---|---|
| `pip install -r requirements.txt` | install every library listed in `requirements.txt`, from the internet |
| `pip install -U --no-index -f ../dist robotos_edge` | install the course SDK `robotos_edge`: `-U` upgrades an older copy, `--no-index` means *do not look on the internet*, `-f ../dist` means *look in the `labs/dist` folder* |
| `python -c "import robotos_edge …"` | a check: prints the SDK version if everything is installed |

The SDK is not on the internet (only in `labs/dist`), which is why its libraries must be installed first.

Next time, only activate it again (`source .venv/bin/activate`, or `.\.venv\Scripts\Activate.ps1` on Windows).

> **Windows:** if the second `pip install` says *No matching distribution found for robotos_edge*, the Windows wheel is not in `labs/dist` yet: run `git pull` in the course folder and try again.

### 1b. Board firmware: update to 0.3.2

Week 09 needs board firmware **0.3.2** (0.3.1 also works): it draws the robot arm's thick links on the board itself, so the arm moves without blinking. Check what your board has:

```bash
robotos detect          # look for:  Firmware: robotos-fw/0.3.2 (protocol 3)
```

If it shows an older version (or says *older firmware; update*), flash the new one — **always pass your board**:

```bash
robotos flash-firmware --board ws28p                    # or: --board es3c28p
# robotos flash-firmware --port COM17 --board ws28p     # or: --board es3c28p
# robotos flash-firmware --port COM5 --board es3c28p    # or: --board es3c28p
```

It downloads the newest firmware, flashes it (about 1 minute), and checks the board. Run `robotos detect` again and confirm `robotos-fw/0.3.2`.

> All Week 09 labs use one screen page called **CELL**, so you can run them in any order and stop them with Ctrl+C at any time.

---

## 2. Options every lab takes

| Option | Meaning | Example |
|---|---|---|
| *(none)* | live: use the board that is plugged in | `python lab9_1_….py` |
| `--replay` | no ws28p: play the recorded motion in `samples/` (idle, shake, circle, lift) instead | `… --replay` |
| `--replay FILE …` | play only these recording(s) (CSV files with columns t_s,ax,ay,az,gx,gy,gz) | `… --replay samples/shake.csv` |
| `--seconds N` | stop after N seconds (each lab has its own default) | `… --seconds 10` |
| `--port PORT` | use this serial port instead of finding the board automatically (two boards plugged in, or detection fails; see `robotos detect`) | `… --port COM5` · `… --port /dev/cu.usbmodem101` |
| `--help` | print the lab's options and exit | `… --help` |
| `--fps N` | Lab 9.2 only: frames per second of the animation (default 15) | `python lab9_2_animation_loop.py --fps 5` |
| `--auto-reset` | Lab 9.5 only: after an emergency stop, resume by itself after 3 s of calm (useful with `--replay`, where nobody taps) | `python lab9_5_digital_twin.py --replay --auto-reset` |

**What `--replay` does.** `samples/` holds four example motions: `idle`, `shake`, `circle` and `lift`, each 2 seconds at 50 Hz (100 rows). They are *simulated* (generated from simple motion formulas with sensor noise, like the synthetic model's data), not recorded on a board. Each row has the same six values the board sends: `t_s,ax,ay,az,gx,gy,gz` (time in s, acceleration in m/s², rotation in rad/s). With `--replay` the lab reads these rows instead of the board's motion sensor. Everything after that step is the same code as with a live board.

- Only **Labs 9.3 (conveyor) and 9.5 (digital twin)** use motion. With `--replay` they play the files at real speed, 50 samples per second, and loop until the lab ends. The motion comes from the files; the drawing still goes to the board's screen, so an es3c28p can run them.
- Labs 9.1, 9.2 and 9.4 do not use motion; `--replay` changes nothing there.

Stop any lab with **Ctrl+C**.

---

## Lab 9.1 — A static cell (30 min)

**Script:** `lab9_1_static_cell.py` · **Lesson:** [01 — Animation on a small screen](../lessons/01-animation-on-a-small-screen.md)

```bash
python lab9_1_static_cell.py  # py lab9_1_static_cell.py
# python lab9_1_static_cell.py --port COM17
```

A **CELL** tab appears on the board's screen. Your drawing area is x 0–319, **y 46–221** (the tabs are above it). y grows **down**.

| Step | What the code does |
|---|---|
| 1 | Draw the conveyor: a belt top, a return belt and 3 rollers |
| 2 | Put 3 boxes **on** the belt: a box's y = belt top − box height |
| 3 | Add a stack light (red, yellow, green) and the robot arm with `d.line(x0, y0, x1, y1, color, width)` |

**Observe:** the script prints how many drawing operations the picture needed. The board draws at most **32 operations per screen update** — keep that number in mind for animation.

**Answer in your notes:** (1) A box is 14 px high and the belt top is at y = 172. What is the box's y, and why? (2) Link 1 points at 120°. Why is its end *above* the shoulder on screen even though sin 120° is positive?

---

## Lab 9.2 — The animation loop (25 min)

**Script:** `lab9_2_animation_loop.py`

```bash
python lab9_2_animation_loop.py     
# python lab9_2_animation_loop.py --port COM17

python lab9_2_animation_loop.py --fps 5      # fewer frames: is the box slower?
```

| Step | What the code does |
|---|---|
| 1 | Move the box by `speed × dt`, not a fixed number of pixels |
| 2 | Bounce at both ends of the track |
| 3 | Erase only the old box and draw the new one, so it never flickers |

**Observe:** the box crosses the track in the same time at 15 fps and at 5 fps — only smoother at 15 — because it moves by `speed × dt`. It never flickers: each frame redraws only the old and the new box position.

**Answer in your notes:** (1) Why does `x += 4` per frame make the speed depend on the computer? (2) Why does clearing and redrawing flicker, while erase-old + draw-new does not?

---

## Lab 9.3 — A working conveyor (30 min)

**Script:** `lab9_3_conveyor.py`

```bash
python lab9_3_conveyor.py            # ws28p: tilt it left / right
# py lab9_3_conveyor.py --port COM17

python lab9_3_conveyor.py --replay   # es3c28p: recorded motion
# py lab9_3_conveyor.py --port COM17 --replay
```

| Step | What the code does |
|---|---|
| 1 | Belt speed from tilt: `ax / g` (about −1…1) × `V_MAX` |
| 2 | Spawn a box every 2 s, move all boxes, remove the ones that leave the belt |
| 3 | Turn the rollers: angle += speed × dt / R, and draw a dot on each roller at that angle |

**Observe:** tilt the ws28p: the belt runs forward, stops when level, and runs backward the other way. The roller dots should turn exactly as fast as the belt moves (rolling without slipping).

**Answer in your notes:** (1) Where does a tilted board's `ax` come from, if the board is not moving? (2) A real conveyor has a speed limit and a ramp. Where would you add a ramp (a maximum change of speed per second)?

---

## Lab 9.4 — A robot arm (30 min)

**Script:** `lab9_4_robot_arm.py` · **Lesson:** [02 — Robot arm kinematics](../lessons/02-robot-arm-kinematics.md)

```bash
python lab9_4_robot_arm.py           # tap a point on the screen; the arm reaches for it
# py lab9_4_robot_arm.py --port COM17
```

| Step | What the code does |
|---|---|
| 1 | Forward kinematics: joint angles → elbow and gripper positions |
| 2 | Move the arm as a `Sprite` (`arm.move(arm_shapes(pose))`): no trail and no blink |
| 3 | Inverse kinematics: a tapped point → joint angles (law of cosines), or `None` if it is out of reach |

**Observe:** without taps the arm visits four preset targets. Tap far away from the base: the screen says *out of reach!*. The two joints turn at a limited speed, so the arm moves smoothly, like a real one.

**Answer in your notes:** (1) What is the largest distance from the shoulder the gripper can reach, and the smallest? (2) Most targets have **two** arm poses (elbow up and elbow down). Which sign of q2 gives elbow up here?

---

## Lab 9.5 — The digital-twin cell (35 min)

**Script:** `lab9_5_digital_twin.py`

```bash
python lab9_5_digital_twin.py                         # ws28p: shake it hard = EMERGENCY STOP, tap = reset
# py lab9_5_digital_twin.py --port COM17
python lab9_5_digital_twin.py --replay --auto-reset   # es3c28p: recorded motion, resets by itself
```

Boxes ride the conveyor; the arm picks each one at the end of the belt and drops it in the bin; the stack light shows the state.

| Step | What the code does |
|---|---|
| 1 | Emergency stop: a shake in any state → `ESTOP`; a tap (or `--auto-reset` after 3 s of calm) resumes the state it stopped |
| 2 | The arm's state machine: RUN → PICK → CARRY → RETURN → RUN |
| 3 | The stack light (green RUN, yellow arm busy, red ESTOP) and stop the belt in ESTOP |

**Observe:** shake the ws28p while the arm carries a box: everything freezes, the light turns red, and after a tap the arm carries on from where it stopped. Count the placed boxes.

**Answer in your notes:** (1) Why does the e-stop check come **before** the state machine in the loop? (2) The shake test needs a large acceleration **and** a fast rotation. Which normal motion would trigger a false e-stop if it used acceleration alone?

---

## Troubleshooting

| Symptom | Fix |
|---|---|
| `No matching distribution found for numpy>=1.26` (or tensorflow) when installing `robotos_edge` | The libraries were not installed first. Run the whole line from Setup: `pip install -r requirements.txt; pip install -U --no-index -f ../dist robotos_edge` |
| `ModuleNotFoundError: robotos_edge` | Activate the `.venv` in `labs/python` first (Setup 1a) |
| `ImportError: … 'scene'` / `AttributeError: … 'Sprite'` | Old wheel: run the `pip install -U …` line in Setup 1a |
| The robot arm **blinks** while it moves | Board firmware older than 0.3.1: Setup 1b |
| `could not create page … (rc=-12)` | The screen's page slots are full (old pages from other weeks): press RESET on the board |
| `no IMU samples …` | Not a ws28p: use `--replay` |
| The screen shows `?` instead of a symbol | The board's font has plain ASCII only. `d.text()` converts common symbols (`° → deg`, `² → 2`, `— → -`); avoid others (including Thai) in screen text |
| Nothing appears on the screen | Tap the **CELL** tab at the top of the screen |
| The board restarts again and again | Unplug it, close every other program that uses the port (Serial Monitor, another lab), plug it back in |
