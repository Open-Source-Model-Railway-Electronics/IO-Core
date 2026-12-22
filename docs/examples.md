# IOcore examples: what you can build with it

These are ready-made ideas, from simple to clever. Each example tells you **what you need**, **how to wire it** and
**what to set in the IOcore program**. The [manual](Manual.md) explains words like *input*, *output* and *action*.
The [board guide](Board.md) shows where the wires go on the board.

**New here?** Follow the [tutorial](Tutorial.md). It has ten lessons, from a single coil turnout to signals and joysticks.
You can find all possibilities on one page: [Features](Features.md).

Quick reminder:

- An **output** is something the board switches: a servo, a lamp, a turnout coil or a sound.
- An **input** is something that tells the board to act: a push button, a switch, a sensor, or a DCC
  address from your command station.
- An **action** is a list of steps. The board does the steps one after another, with a wait time after each step.
  Think of it as a little script.

> **No DCC? No problem.** Every example works with only buttons and sensors. DCC is optional.

## Contents

- [Ready-made example files](#ready-made-example-files)
- [Wiring rules](#wiring-rules)
- Recipes:
  [1. Servo decoder](#1-servo-decoder) ·
  [2. Servos with frog relays](#2-servos-with-frog-relays) ·
  [3. Coil decoder](#3-coil-decoder) ·
  [4. Coils with frog relays](#4-coils-with-frog-relays) ·
  [5. Point motors with 3 wires](#5-point-motors-with-3-wires-mtb-mp1) ·
  [6. Several turnouts with one button](#6-throw-several-turnouts-with-one-button) ·
  [7. Many buttons on one pin](#7-many-buttons-on-one-pin-resistor-ladder) ·
  [8. Water crane](#8-water-crane-a-train-arrives-the-crane-swings-out-and-back) ·
  [9. Engine shed doors](#9-engine-shed-doors-that-open-and-close-by-themselves) ·
  [10. Crane](#10-a-crane-with-several-servos) ·
  [11. Lights at dusk](#11-street-and-house-lights-that-come-on-when-it-gets-dark) ·
  [12. Level crossing with sensors](#12-level-crossing-started-by-track-sensors) ·
  [13. Sounds](#13-playing-sounds) ·
  [14. Light effects](#14-light-effects) ·
  [15. A signal](#15-a-signal) ·
  [16. Day and night](#16-day-and-night-lights-that-fade-slowly) ·
  [17. Block signals](#17-automatic-block-signals) ·
  [18. Semaphores](#18-semaphore-signals-that-follow-the-track) ·
  [19. Joystick](#19-a-joystick-drives-a-motor-and-a-crane) ·
  [20. A day that runs by itself](#20-a-day-that-runs-by-itself) ·
  [21. Analog shuttle train](#21-an-analog-shuttle-train) ·
  [22. Two servos on a joystick](#22-two-servos-on-a-joystick-pan-and-tilt) ·
  [23. Servo turnouts and a joystick on one board](#23-servo-turnouts-and-a-joystick-on-one-board)
- [Wiring diagrams](#wiring-diagrams)

---

## Ready-made example files

Open them with **File → Open example…**. The examples are in `Documents\IOcore\examples`, next to your `boards`
folder. Change what you like and save the file under your own name. Every file runs in **Simulate**, so you can try
it without a board.

**A decoder example works at once.** The decoder files (relays, servos, coils, point motors) have a DCC input on
every output: DCC 1 drives output 1, DCC 2 drives output 2, and so on. The board setting **Teach the DCC address**
is on as well: press the config button twice, send a turnout command from your command station, and that address
becomes the first one. The others follow.

You can also **import** a decoder into a board of your own. Tick all three parts in **File → Import…**: *Outputs*,
*Inputs* and *Board settings*. You get the same working decoder.

Two files are only made for importing, to add something to your own board: `ladder-8-button-addon` (the 8 buttons
of a Button Addon) and `dcc-inputs-8-sequential` or `dcc-inputs-16-sequential` (DCC inputs for outputs you made
yourself).

Each file is made for one of the two IOcore boards (see the [board guide](Board.md#which-board-do-i-need)).
The program warns you when a file asks for something the board cannot do. Pins are called P1–P18, like on the board.

| File | What it is | DCC | Board | Wiring |
|---|---|---|---|---|
| `relay-decoder-16` | 16 relays (single steady) on two 8-channel relay modules that switch on HIGH | 1–16 | IO-Core Basic | [relays][B-rel] |
| `servo-decoder-16` | 16 servos | 1–16 | IO-Core Basic | [wiring](wiring/examples/servo-decoder-16.png) |
| `servo-decoder-8-unifrog` | 8 servos on P1–P8, their unifrog relays on P9–P16 (one 8-channel relay module) | 1–8 | IO-Core Basic | [wiring](wiring/examples/servo-decoder-8-unifrog.png) |
| `servo-decoder-5-electrofrog` | 5 servos on P1–P5, 2 electrofrog relays each on P6–P15; P16 free | 1–5 | IO-Core Basic | [wiring](wiring/examples/servo-decoder-5-electrofrog.png) |
| `mp1-decoder-8` | 8 point motors with 3 wires (MTB MP1), directly on the outputs (double steady) | 1–8 | Power-Core | [wiring](wiring/examples/mp1-decoder-8.png) |
| `coil-decoder-8` | 8 coil turnouts (double pulse, 200 ms); also 8 bistable relays | 1–8 | Power-Core | [wiring](wiring/examples/coil-decoder-8.png) |
| `coil-decoder-4-electrofrog` | 4 coil turnouts on P1–P8, 2 electrofrog relays (12 V) each on P9–P16 | 1–4 | Power-Core | [wiring](wiring/examples/coil-decoder-4-electrofrog.png) |
| `coil-decoder-5-unifrog` | 5 coil turnouts on P1–P10, a unifrog relay (12 V) each on P11–P15; P16 free | 1–5 | Power-Core | [wiring](wiring/examples/coil-decoder-5-unifrog.png) |
| `signals-8x2-lamps` | 8 signals red / green, common + | 1–8 | Power-Core | [wiring](wiring/examples/signals-8x2-lamps.png) |
| `signals-5x3-lamps` | 5 signals red / yellow / green; P16 free | 1–5 | Power-Core | [wiring](wiring/examples/signals-5x3-lamps.png) |
| `signals-4x4-lamps` | 4 signals red / yellow / green / white | 1–4 | Power-Core | [wiring](wiring/examples/signals-4x4-lamps.png) |
| `day-night-rgbw` | An RGBW strip on P1 / P3 / P4 / P7: morning, day, evening, night with slow fades | 101–104 | Power-Core | [wiring](wiring/examples/day-night-rgbw.png) |
| `level-crossing-nl-ahob` | Dutch AHOB: red lights in turn, bell, half barriers with a steady barrier light; the bell stops when the barriers are down | 50 | IO-Core Basic | [wiring](wiring/examples/level-crossing-nl-ahob.png) |
| `level-crossing-nl-aki` | Dutch AKI: red lights in turn and the bell, no barriers | 51 | IO-Core Basic | [wiring](wiring/examples/level-crossing-nl-aki.png) |
| `level-crossing-de` | Germany: yellow for 3 s, then steady red, then the half barriers; no bell | 52 | IO-Core Basic | [wiring](wiring/examples/level-crossing-de.png) |
| `level-crossing-be` | Belgium: a white light flashes while open; closing: red lights in turn, bell, barriers | 53 | IO-Core Basic | [wiring](wiring/examples/level-crossing-be.png) |
| `joystick-motor-servo` | A joystick: P17 drives a motor through a motor driver (forward on P1, reverse on P9), P18 a crane servo | – | IO-Core Basic | [wiring](wiring/examples/joystick-motor-servo.png) |
| `ladder-16-routes-a6-a7` | 16 actions from two Button Addons (8 buttons on P17, 8 on P18), one step each to fill in. Import the **inputs** into your own board | – | IO-Core Basic | [wiring](wiring/examples/ladder-16-routes-a6-a7.png) |
| `wait-for-input-demo` | An action that waits: LED 1 on, wait for DCC 11 straight, LED 2 on, wait for DCC 11 curved, LED 3 on. Try it in Simulate | 10, 11 | IO-Core Basic | [wiring](wiring/examples/wait-for-input-demo.png) |
| `ladder-8-button-addon` | The 8 buttons of one Button Addon (1 kΩ steps, 10 kΩ pull-up) on P17, as 8 actions without steps. For importing: tick **Inputs** only | – | IO-Core Basic | [Button Addon](Board.md#button-addon) |
| `dcc-inputs-8-sequential` | 8 inputs on DCC 1–8, input *k* drives output *k*, with the board setting **teach the address**: teach the first address with the config button and the other seven follow. For your own outputs: the decoder files above have their inputs already. For importing: tick **Inputs** (and **Board settings** for the teach option; that also sets the board type to IO-Core Basic) | 1–8 | IO-Core Basic | – |
| `dcc-inputs-16-sequential` | The same with 16 inputs on DCC 1–16 | 1–16 | IO-Core Basic | – |
| `controller-board-link` | A controller for linked boards: the same 16 ladder actions, also on DCC 201–216, each sending one command over the board link | 201–216 | IO-Core Basic | [wiring](wiring/examples/controller-board-link.png) |
| `block-signals-3-colour` | 3 block signals red / yellow / green on linked blocks, one Block Addon each; block 4 is the first block of the next board, on LINK IN (D0) | – | IO-Core Basic | [wiring](wiring/examples/block-signals-3-colour.png) |
| `block-signals-main-distant` | 3 main signals (red / green) with their distant signals (yellow / green), one Block Addon each; the last Addon looks at the next board | LINK IN (D0) | IO-Core Basic | [wiring](wiring/examples/block-signals-main-distant.png) |
| `block-signals-semaphore` | 3 main and 3 distant semaphore arms on the servo headers of the Block Addons, 90° = stop, 135° = clear; the arms of the last post follow block 4 on LINK IN (D0), block 1 goes out on LINK OUT (D1) | – | IO-Core Basic | [wiring](wiring/examples/block-signals-semaphore.png) |
| `joystick-2-servos-pan-tilt` | A joystick drives two servos: pan on P17, tilt on P18 | – | IO-Core Basic | [wiring](wiring/examples/joystick-2-servos-pan-tilt.png) |
| `servos-2-turnouts-joystick` | Two servo turnouts (DCC 1–2), a joystick that drives a motor (P17) and a crane (P18) | 1–2 | IO-Core Basic | [wiring](wiring/examples/servos-2-turnouts-joystick.png) |
| `routes-demo` | A bit of everything: servo turnouts with frog relays, a signal, a lamp and a crane, with two actions | 1–3, 10–11 | IO-Core Basic | [wiring](wiring/examples/routes-demo.png) |

The files of the [tutorial](Tutorial.md) lessons are in the folder [`tutorial`](tutorial/); open them with **File → Open…**.

[B-srv]: wiring/io-core-basic/servos-16.png
[B-rel]: wiring/io-core-basic/relays-16.png

The *Wiring* links open the complete wiring of that file on the real board. Every pin of the file is wired pad by pad.
Each servo or coil sits next to its turnout, and each frog relay is wired to its turnout (all
[wiring diagrams](wiring/README.md)).

Do you want sound with the day and night, or servos next to coils? Use an IO-Core Basic and a Power-Core, and link them
with two wires. See [board link](Manual.md#board-link-let-boards-work-together).

## Wiring rules

- **Servos, relay modules, buttons, sensors, joysticks and ladders** go on the **pin header** of the **IO-Core
  Basic**. Each pin has three contacts: TTL (signal), 5V and GND.
- **LEDs** go straight from a TTL pin to GND on the IO-Core Basic. A 330 Ω resistor is already on the board.
  You can connect about 8 LEDs at a time.
- **Coils, bistable relays, lamps, signals with a common + and LED strips** go on the **amplified outputs** of the
  **Power-Core**. Connect the part's **+** to **VCC (+)** and its **−** to **OUT**. OUT switches to GND.
- **Relays for turnouts** sit on the pins right after the turnouts. That way one relay module takes one row of the
  pin header (P1–P8 servos, P9–P16 relays).
  - The common blue relay modules switch on LOW, so the servo examples have **Relays switch on LOW** ticked.
  - On the Power-Core, frog relays are 12 V relays on the outputs (coil on VCC (+) and OUT). They switch on when
    the output is on, so that box is not ticked.
- **A plain relay decoder** (`relay-decoder-16`) uses modules that switch on HIGH (jumper H / L on **H**).
- **Buttons on the Power-Core** only work through a Button Addon on its P18 header. P1–P16 are outputs and P17
  measures the current.

**Level crossings:** a crossing uses one DCC address. *Straight* closes the crossing and *curved* opens it. The bell
is track 1 on the DFPlayer. The timings of the German and Belgian crossings look right, but they are not taken from
a rulebook.

**Signals:** the lamps are A green, B yellow, C white and **D red**. Red (stop) is always on D, also on a 2- or
3-lamp signal (A + D, or A + B + D). A normal turnout command shows red (curved) or green (straight). For any other
aspect, use DCC extended and add up the lamp numbers: lamp A = 1, B = 2, C = 4, D = 8 (flashing: 16, 32, 64, 128).
Yellow on a 3-lamp signal = 2. The **Aspect numbers** button of the signal works it out for you.

**Resistor ladders:** button *k* connects the pin through *k* × 1 kΩ to GND. The values in the example files
are only a starting point. The resistors and the pull-up on the board make every ladder a little different. So
set each button with **Live reading → Use this value**.

**Day and night:** the RGBW values follow the colour of daylight. Dawn is pink-red, morning is warm gold (about
3000 K), day is white with the W channel, sunset is orange-red and night is a dim moonlight blue. Every colour
change fades in 30 s. With the board setting *interlocking on*, a new part of the day is ignored while the
previous one is still fading.

---

## 1. Servo decoder

**What it does:** it drives up to 16 servo turnouts. Each turnout has its own DCC address, a push button, or both.

**You need:** servos (SG90 or MG90) and a 12–18 V DC power supply for the board.

**Wiring:** you plug each servo straight onto a column of the pin header: **orange = TTL, red = 5V, brown = GND**.
Check the colours of your servo cable before you plug it in. The complete wiring of 16 servos is in
[`servo-decoder-16`](wiring/examples/servo-decoder-16.png).

**In the program:**

1. Choose *File → New board* and pick the preset **"16 servos"**.
2. Click an output. Set **Position 0 (curved)** and **Position 1 (straight)**. Tick **Live** to see the servo
   move while you slide.
3. Set the **Speed**. A higher value is slower and smoother.
4. Each input is already linked to the output with the same number, on DCC address 1, 2, 3 …, as
   **Absolute**. "Straight" on your throttle sets the turnout straight and "curved" sets it curved.
   You can change the addresses if you like.
5. Want a push button as well? Connect it to the input's pin and set the behaviour **Toggle**. Every press
   throws the turnout over.

> Tip: you can set the end positions at the layout, with your phone (*Board → Phone remote…*) or with the CONFIG
> button and your throttle. See the [manual](Manual.md#setting-servos-at-the-layout).

---

## 2. Servos with frog relays

**What it does:** it works like example 1, but the board also switches the power on the frog of the turnout. (The frog
is the metal crossing in the middle of the turnout.) That way locos don't stall on it.

**You need:** one relay channel per turnout (unifrog) or two (electrofrog). The common blue 5 V relay modules
with 1, 2, 4 or 8 relays work fine.

**Wiring:** you connect the relay module to the pin header: IN1, IN2, … go to the TTL pins, VCC to 5V and GND to
GND. Put the relays on the pins right after the servos. Then one module takes one row (8 servos on P1–P8, 8 relays
on P9–P16).

- **Unifrog (one relay):** connect the frog to COM and the two stock rails to NO and NC. The relay switches the frog
  between the two rails.
- **Electrofrog (two relays):** connect the frog to both COMs. Connect one stock rail to NO of relay A and the other
  to NO of relay B. The board first switches both relays off and moves the servo. Then it switches on the right
  relay. This gives no short circuit while the points move.

**The complete wirings** show every servo next to its turnout and every relay wired to the turnout:
[8 servos + 8 unifrog relays](wiring/examples/servo-decoder-8-unifrog.png) and
[5 servos + 10 electrofrog relays](wiring/examples/servo-decoder-5-electrofrog.png).

**In the program:** use the preset **"8 servos + unifrog relay"** or **"5 servos + electrofrog relays"**, or open the
example files. For each servo output you set the **Frog** type and the relay pins. Tick **Relays switch on LOW** for
the blue modules.

---

## 3. Coil decoder

**What it does:** it drives turnouts with two coils (Peco, Roco, Fleischmann, …). A short pulse on one coil throws
the turnout. A pulse on the other coil throws it back.

**You need:** a Power-Core, coil turnouts and a power supply that suits the coils, mostly 12–18 V DC.

**Wiring:** you connect the common wire of the turnout motor to **VCC (+)**. Each coil wire goes to its own **OUT**
terminal. The complete wiring of 8 coil turnouts is in [`coil-decoder-8`](wiring/examples/coil-decoder-8.png).

**In the program:**

1. Use the preset **"8 double pulse"**.
2. For each output, set the type **Double pulse**, two pins (one per coil) and the **pulse length**.
3. Start with 200 ms. If the pulse is too short, the turnout doesn't throw. If it is too long, the coils get hot.

---

## 4. Coils with frog relays

**What it does:** it works like example 3, and it adds relays for the frog.

**Wiring:** on the Power-Core the frog relays are 12 V relays on outputs of their own. Connect the relay coil to
**VCC (+)** and **OUT**. The contacts switch the frog like in example 2 (COM = frog, NO / NC = the stock rails).
The complete wirings are [4 coils + 8 electrofrog relays](wiring/examples/coil-decoder-4-electrofrog.png) and
[5 coils + 5 unifrog relays](wiring/examples/coil-decoder-5-unifrog.png).

**In the program:**

1. Use the preset **"5 double pulse + unifrog relay"** or **"4 double pulse + electrofrog relays"**, or open the
   example files.
2. Leave **Relays switch on LOW** off. These relays switch on when the output is on.

---

## 5. Point motors with 3 wires (MTB MP1)

**What it does:** it drives an MTB MP1, a slow point motor with three connections: **COM (+)** and one for each
position (**poz1** and **poz2**). You connect it like a coil turnout, and the board drives it directly. You need no
relays. Unlike a coil, the MP1 does not want a pulse. The voltage may stay on, because the motor stops itself at the
end of its travel.

**You need:** a **Power-Core** and a 12 V supply. An MP1 takes about 150 mA while it moves, which is more than a pin
of the IO-Core Basic can give. You can connect up to 8 motors per board. According to the MP1 manual, 8–16 V DC or AC
is fine. Check this for your motor.

**Wiring:** for each motor, connect COM (+) to **VCC (+)**, poz1 to **OUT A** and poz2 to **OUT B** of a terminal.
This is the same as for a coil turnout. See the [wiring of 8 point motors](wiring/examples/mp1-decoder-8.png). If a
motor runs the wrong way, swap poz1 and poz2.

**In the program:**

1. Use the output type **Double steady**. Pin A on gives one position and pin B on gives the other.
2. Open the example `mp1-decoder-8`. It has 8 motors on DCC addresses 1 to 8. Or import all three parts of it
   (*Outputs*, *Inputs*, *Board settings*) into a board of your own.

**The frog:** the MP1 has a change-over contact of its own for the frog of the turnout (1 A, see its manual). So the
board needs no frog relays for it.

---

## 6. Throw several turnouts with one button

**What it does:** you press one button on your control panel, or send one DCC address, and the board throws
several turnouts one after another. An example is "track 3 into the station".

**In the program:**

1. Click an input and set **Function** to **Action**.
2. Add steps: *Out 1 straight*, *Out 2 curved*, *Out 5 curved* …
3. Set the wait time after each step. 0.3 s is fine for servos and keeps the power supply calm.

> Several actions may share turnouts. Under *Board settings* you can choose that only one action at a time may run
> (**interlocking**). Then two actions don't fight over the same turnout.

---

## 7. Many buttons on one pin (resistor ladder)

**What it does:** it saves pins. Up to eight push buttons share **one analog pin**. Each button gives a different
voltage, and the board recognises which button you pressed. On the IOcore board, use **P17** or **P18**.

**You need:** push buttons and 1 kΩ resistors (1 %), or the button ladder PCB.

**Wiring:** you build a chain of 1 kΩ resistors from the TTL pin. Each button connects a point of the chain to GND.

```text
P17 (TTL) ──[1 kΩ]──┬──[1 kΩ]──┬──[1 kΩ]──┬── … up to 8 buttons
                    │          │          │
                button 1   button 2   button 3
                    │          │          │
GND ────────────────┴──────────┴──────────┴── …
```

When no button is pressed, the pin reads about 1023. Each button pulls it down to its own value.

**In the program**, make one input for each button:

1. Set **Read as:** *Analog – at a value (resistor ladder)* and **Analog pin:** P17 (the same pin for all buttons of this ladder).
2. Press the real button and look at **Live reading**, for example "Now: 93". Click **Use this value**.
3. Choose what the button does: **Direct control** (Toggle or Absolute) of an output, or an **Action**.

The board accepts the value ±10. So the values of two buttons must be at least about 40 apart. Resistors and
wires make every ladder a little different. **Always use the live reading**, not a calculator.

> Press only one button at a time. Two buttons together give a value that matches none of them, or the wrong one.

---

## 8. Water crane: a train arrives, the crane swings out and back

**What it does:** a loco stops at the water crane. After 5 seconds the crane arm swings over the tender. It "fills
up" for 30 seconds and then swings back.

**You need:** one servo for the arm and a sensor in the track (a reed switch, an IR sensor or an occupancy
detector).

**In the program:**

1. Open *Board → Board settings…* and tick **Own wait time per action step**. Otherwise every step waits the same time.
2. Add an output of type **Servo** for the crane arm. Straight = parked, curved = over the tender.
3. Add an input on the sensor's pin with **Function: Action**, and give it these steps:

| Step | Output | Value | Wait after |
|---|---|---|---|
| 1 | Crane servo | straight (it is already there) | 5 s |
| 2 | Crane servo | curved (swing out) | 30 s |
| 3 | Crane servo | straight (swing back) | 0 s |

Step 1 changes nothing. It is only there to wait 5 s before the crane moves. You can add a sound step (example 13)
for the water noise.

---

## 9. Engine shed doors that open and close by themselves

**What it does:** a loco drives up to the shed and both doors open. When the sensor is free again, the doors
close.

**You need:** two servos (one per door) and one sensor in front of the doors (a light sensor or an IR sensor).

**In the program:** you use one sensor and two inputs that **share the same analog pin** (P11–P14 or P17–P18):

1. Input 1: set **Read as** *Analog – below a value* on P13 and **Direct control – Absolute**. The output is the left
   door servo.
2. Input 2: set exactly the same, but the output is the right door servo.
3. Use **Custom values** to set the exact door angles for "open" and "closed".

Absolute means that the door follows the sensor. When the sensor is covered, the door opens. When the sensor is
free, the door closes. Give the right door a slightly different threshold if you want the doors to move one after
the other.

> With DCC instead of a sensor, use two action inputs on the same DCC address. Set one to **Action starts on: straight
> only** (close both doors) and the other to **curved only** (open both doors).

---

## 10. A crane with several servos

**What it does:** a loading crane turns, lowers its hook, lifts it and turns back. It is a little show.

**You need:** two or three servos (turn, boom up/down, hook).

**In the program:** you make one **Action**, started from a button or a DCC address. Its steps set **angles**
directly. The value of a step can be an angle instead of straight / curved.

| Step | Output | Value | Wait after |
|---|---|---|---|
| 1 | Turn servo | 40° | 2 s |
| 2 | Hook servo | 150° (down) | 3 s |
| 3 | Hook servo | 60° (up) | 2 s |
| 4 | Turn servo | 140° | 2 s |
| 5 | Hook servo | 150° | 3 s |
| 6 | Hook servo | 60° | 0 s |

Every servo moves at its own **Speed**. Slow servos give a realistic, heavy movement.

---

## 11. Street and house lights that come on when it gets dark

**What it does:** when you dim the room light, the houses light up **one by one**. When it gets light again, they go
off one by one.

**You need:** one light sensor (LDR), and LEDs or lamps for 12 V. LEDs go straight on TTL of the IO-Core Basic.
Lamps go on the Power-Core, and then the sensor goes on an IO-Core Basic that is linked to it.

**Wiring:** connect the LDR between the **TTL** and the **GND** pin of P11 (A0). The pull-up on the board does the
rest. Light gives a low value and dark gives a high value. Use the OUT terminals of other ports for the lamps, not
the one of P11 itself.

**In the program:** make one input per house, all on **P11**:

| Input | Read as | Threshold | Function (Direct control) | Output |
|---|---|---|---|---|
| House 1 | Analog – below a value | 300 | Absolute | house 1 lights |
| House 2 | Analog – below a value | 380 | Absolute | house 2 lights |
| House 3 | Analog – below a value | 460 | Absolute | street lights |

While the room is light (below the threshold), the lights are off. When it gets darker than the threshold, they
come on. Because the thresholds differ, the houses switch one after another. The board waits 20 points before it
switches back, so a light never flickers on the edge.

The thresholds above are only a start. Check the real values with **Live reading** in your room, by day and in
the evening.

---

## 12. Level crossing started by track sensors

**What it does:** when a train approaches, the red lights start flashing and the bell rings. A few seconds later the
barriers come down. After the train has passed, the barriers go up and the lights stop.

**You need:** two red LEDs (or the crossing's lamps), two servos for the barriers, a speaker for the bell (see
example 13), and two track sensors. One sensor is before and one is after the crossing.

> This simple version works for trains that run in **one direction**. For DCC control, start from the example
> files `level-crossing-…`.

**Outputs:** you need three kinds of output.

- **Light effect** *swing light* for the two red lamps. They flash in turn.
- **Servo** for each barrier.
- **Sound effect** for the bell.

**Inputs:** you need two inputs, each with an **Action**.

The sensor before the crossing starts the Action "close":

| Step | Output | Value | Wait after |
|---|---|---|---|
| 1 | Light effect (swing light) | on | 0 s |
| 2 | Sound | track 1 (bell) | 4 s |
| 3 | Barrier left | curved (down) | 0.5 s |
| 4 | Barrier right | curved (down) | 0 s |

The sensor after the crossing starts the Action "open":

| Step | Output | Value | Wait after |
|---|---|---|---|
| 1 | Barrier left | straight (up) | 0.5 s |
| 2 | Barrier right | straight (up) | 3 s |
| 3 | Light effect (swing light) | off | 0 s |
| 4 | Sound | 0 (stop) | 0 s |

Set a slow servo **Speed**, so the barriers move like the real thing.

---

## 13. Playing sounds

**What it does:** it plays MP3 files, for example a bell, a station announcement, a steam whistle, rain or birds.

**You need:** a micro SD card and a small speaker (4–8 Ω). The IOcore board has the MP3 player (DFPlayer Mini)
on board. On a bare Nano, you add a DFPlayer Mini module yourself.

**Wiring:** connect the speaker to the **SPK** terminal of the board.

**SD card:** put the files in a folder `MP3` and name them `0001.mp3`, `0002.mp3`, `0003.mp3` … The number is
the track. The order in which you copy them does not matter. Use MP3 files only. IOcore comes with 15 free sounds.
See the [manual](Manual.md#sound-effect).

**In the program:** make one output of type **Sound effect**. Then choose how you start a track:

- With an **action step** that holds the track number (0 = stop).
- With a **Direct control** input (Toggle or Absolute) with **Custom values**, for example *off = stop* and
  *on = track 3*. These values are ticked by themselves when the input is linked to a sound output.
- With a **DCC extended** command that holds the track number.

> The MP3 player shares its line with the USB connection. **Sound only plays when no PC is connected.** When the
> program is connected, the output shows "♪ 3" instead.

---

## 14. Light effects

**What it does:** every output can be a little light show. You control it like any other output, with a button, DCC
or an action.

| Type | Looks like | Pins |
|---|---|---|
| **Single flashing** | a blinking warning light | 1 |
| **Double flashing** | two lamps blinking in turn | 2 |
| **Light effect** → *swing light* | level crossing lights | 2 |
| **Light effect** → *fireplace* | a flickering fire or a campfire | 2, PWM |
| **Light effect** → *TL tube* | a fluorescent tube that flickers a few times before it stays on | 1, PWM |
| **Light effect** → *welder* | random blue welding flashes in a workshop | 1 |
| **Light effect** → *photographer* | a camera flash now and then, sometimes with a pre-flash | 1 |
| **Light effect** → *rotating beacon* | an orange beacon on a truck, a crane or a barrier | 1, PWM |
| **Light effect** → *double flash* | a modern flashing beacon | 1 |
| **Light effect** → *police / ambulance* | blue lights flashing in turn | 2 |
| **PWM** | a lamp at a set brightness, which can **fade** slowly to a new brightness | 1, PWM |

The *Pins* column says how many pins the effect needs. Effects marked PWM need a PWM pin. The PWM pins on the
IOcore board are **P1, P3, P4, P7, P8, P9**.

---

## 15. A signal

**What it does:** it drives a light signal with up to four lamps, for example red, green, yellow and white.

**Wiring:** the wiring depends on the board.

- On the Power-Core, use a signal with a **common +**. Connect the common wire to **VCC (+)** and each lamp to its
  own **OUT**.
- On the IO-Core Basic, use a signal with LEDs and a **common −**. Connect the common wire to GND and each lamp to
  its own TTL pin.

**In the program:**

1. Choose the output type **4-aspect signal** and put the lamps on pins A–D.
2. Set the aspect in one of two ways. The command station sends it with **DCC extended**. Or an action step sets it:
   click the aspect picker next to the value and tick the lamps.
3. Lamps can also flash. Set the blink rate once per signal.

Two complete signals are in the tutorial. [Lesson 7](Tutorial.md#lesson-7-a-dutch-3-aspect-signal) builds a Dutch
3-aspect signal together with a turnout. [Lesson 8](Tutorial.md#lesson-8-an-austrian-main-signal-two-outputs-for-one-aspect)
builds an Austrian main signal on two outputs.

---

## 16. Day and night: lights that fade slowly

**What it does:** the layout lighting slowly goes from day to night and back, like a sunset. A full change can take
one minute, for example.

**You need:** a Power-Core and LED strips or lamps for 12 V on its PWM ports (P1, P3, P4, P7, P8, P9). Use one
output per group: daylight, evening light and street lights. On the IO-Core Basic, single LEDs can fade too. Put
them straight on a TTL pin.

**Wiring:** connect the **+** of the strip to **VCC (+)** and the **−** to the **OUT** of a PWM port: P1, P3, P4, P7,
P8 or P9. On a bare Nano you need a MOSFET module per strip.

**In the program:**

1. Choose the output type **PWM** and set the **Fade time**. This is the time a full change from off to fully on
   takes, for example 60 s. A half change takes half that time.
2. Add an input (a switch, a button or a DCC address) with **Direct control** and **Custom values**:
   *Off / curved* = 0 and *On / straight* = 255. Every change now fades instead of jumping.
3. For a real evening, use an **action**. It sets several outputs to different brightnesses, with wait times in
   between:

| Step | Output | Value | Wait after |
|---|---|---|---|
| 1 | Daylight | PWM 80 (dusk) | 30 s |
| 2 | Street lights | PWM 255 | 20 s |
| 3 | Daylight | PWM 0 (night) | 0 s |

A second action does the morning the other way round. With a light sensor (example 11), the room light can even
start the evening by itself.

The example file `day-night-rgbw` does all this with an RGBW strip on a Power-Core. For sound with it, add
an IO-Core Basic on the board link.

---

## 17. Automatic block signals

**What it does:** it divides a line into blocks, each with a light signal. A train sets the signal behind it to
red and the one before that to yellow. The rest stays green. This is like the Dutch 3-aspect system. You need no DCC.

**You need:** one occupancy detector per block (a current detector with an optocoupler output, or an IR / reed
sensor) and three-lamp signals with a common +.

**Wiring:** use one IO-Core Block Addon per signal. Connect each Addon to its own IDC header of the IO-Core Basic with
a flat cable. The five ports of a header are lamp A, B, C, D and the detector. That makes room for **3 Addons** on
one board. An Addon sits on the boundary of two blocks. Its detector measures the block **behind** it (the track feed
of that block runs through the detector), and its signal belongs to the block **ahead**. The complete wiring is in the
[diagram of `block-signals-3-colour`](wiring/examples/block-signals-3-colour.png).

**In the program**, for 3 Addons (or open the example `block-signals-3-colour`):

1. Inputs 1–3: set **Function: Sensor (occupancy)**, one per detector. This is the SENSOR pin of the Addon: P5, P10
   and P15.
2. Outputs 1–3: choose type **Block signal**. Put the lamps on pins A (green), B (yellow) and D (red) of the same
   header (P1, P2, P4 for Addon 1; P6, P7, P9 for Addon 2; P11, P12, P14 for Addon 3).
3. The signal of Addon *n* guards the block ahead, so set **Own block** = sensor *n + 1* (the detector of the next
   Addon) and **Next block** = sensor *n + 2*. The aspects are *own occupied* = red, *next occupied* = yellow and
   *both free* = green.
4. The last Addon needs a detector from the next board. In the example this is input 4, a Sensor on **LINK IN (D0)**.
   It is the **Own block** of signal 3, which has no *Next block* here, so it shows red / green only. The next board
   sends its first detector over **LINK OUT (D1)**: an Absolute input on the detector drives a Single steady output on
   D1, which is low while the block is occupied. The example does the same with input 1 (P5, block 1), for the
   board before it: that is where the signal of the last Addon needs it. Connect the boards with two wires, LINK OUT
   to LINK IN. D0 / D1 are pins then, so the board link is off. See *Block signals* in the
   [manual](Manual.md#block-signals).

Test it in **Simulate**: click a sensor to make its block occupied. A long train in two blocks gives red, red,
yellow, green.

**Main signals with distant signals:** a Block Addon sits on the boundary of two blocks. Its detector (SENSOR)
measures the block **behind** it, because the track feed of that block runs through the detector. Its brake
section (C) and stop section (D) are in that same block. Its main signal and distant signal belong to the block
**ahead**, so they must follow the detector of the block ahead, and that one is on the **next** Addon. For both
signals set *Own block* to the detector of the next Addon and *Next block* to *none*. The main signal shows red / green
(lamps A and D), the distant signal yellow / green (lamps B and C). Every detector then feeds one main signal and one
distant signal. The first detector (block 1) is only needed by the board before this one: it goes out on
**LINK OUT (D1)**. The last Addon needs the first block of the next board: it arrives on **LINK IN (D0)**, as in the
3-colour example. See the [diagram of `block-signals-main-distant`](wiring/examples/block-signals-main-distant.png).

---

## 18. Semaphore signals that follow the track

**What it does:** a semaphore arm (a servo) goes to *stop* when its block is occupied. It goes back to *clear* when
the block is free. A combined post with a main arm and a distant arm uses two servos. A Block Addon sits on the
boundary of two blocks and its detector measures the block behind it. Its two arms belong to the block ahead, so
both follow the detector of the **next** Addon.

**Wiring:** the two servos of a post (main arm and distant arm) go on the servo header of an IO-Core Block Addon.
The same Addon also holds the detector of the block behind it. The arms of the last post need the first block of the
next board: it arrives on **LINK IN (D0)**, sent by the next board on its LINK OUT. The example sends its own
block 1 on **LINK OUT (D1)** to the board before it. See the [diagram of `block-signals-semaphore`](wiring/examples/block-signals-semaphore.png).

**In the program:**

1. Choose the output type **Servo** and set the stop and clear positions as *curved* and *straight*.
2. Tick **Follows a detector** and choose the Sensor input.
3. Use **Swap** if your arm works the other way round. The arm moves at the servo's own speed.
4. Optional, at Expert level: tick **Bounce** (*Bounces at position 0*). The arm then bounces on its stop like a real
   one.

---

## 19. A joystick drives a motor and a crane

**What it does:** a joystick moves a crane. One axis turns the motor forwards and backwards. The other axis lifts
the arm (a servo). In the middle position the motor stops.

**You need:** a joystick module (two potentiometers), a small motor driver with two inputs (for example a
DRV8874 or DRV8871 module) and a servo.

**Wiring:**

- Joystick: X on the TTL pin of **P17**, Y on **P18**, and its + and − on 5V and GND.
- Motor driver: IN1 on the TTL pin of **P1**, IN2 on **P9**, its motor supply from VCC (+) and its GND to GND.
- Servo: on **P7**.

**In the program:** open the example `joystick-motor-servo`, or build it yourself:

1. Add two **PWM** outputs on P1 and P9. Set the fade time to 1 s and make them an **H-bridge pair** with each other.
   (An H-bridge pair makes sure the motor stops before it changes direction.) Add one **Servo** output on P7.
2. Add three inputs, each with **Read as → Analog — follow**:
   - P17, *Upper half*, dead zone 40 → the output on P1.
   - P17, *Lower half*, dead zone 40 → the output on P9.
   - P18, *Whole range* → the servo.
3. Try it in **Simulate**: click the input and move the slider.

**Tip:** P1 and P9 run at 122 Hz, which gives a small motor more pull at low speed. Does the motor creep when the
joystick is in the middle? Make the dead zone larger.

---

## 20. A day that runs by itself

**What it does:** morning, day, evening and night follow each other, over and over. You need no PC or command
station. Birds sing in the morning and crickets chirp at night.

**You need:** an LED strip for daylight on a PWM port, a speaker and the free sounds (track 7 birds, track 8
crickets), and a button.

**In the program:**

1. In **Board settings**, switch on *Own wait time per action step*.
2. Add a **PWM** output for the strip with a fade time of 60 s. Add a **Sound effect** output.
3. Add an input with function **Action**, started by the button. Give it these steps:
   - strip → 120 (dawn), sound → track 7, wait 2 min.
   - strip → 255 (day), wait 10 min.
   - strip → 80 (evening), wait 2 min.
   - strip → 10 (night), sound → track 8, wait 5 min.
4. Tick **Repeat: start again after the last step**.

Press the button and the day begins. Press it again and the current day finishes. The layout then stays at night.

---

## 21. An analog shuttle train

**What it does:** a train on an analog (DC) track drives to the end, brakes, waits and drives back. You need no DCC.

**You need:** a motor driver with two inputs (for example a Pololu DRV8874 carrier), two occupancy detectors or
reed switches near the ends, and a 12 V DC power supply.

**Wiring:** connect driver IN1 to the TTL pin of **P1** and IN2 to **P9**. Connect OUT1 / OUT2 to the two rails. The
motor supply of the driver comes from VCC (+) and the GND of the driver goes to GND. Connect the detectors to two
other TTL pins.

**In the program:**

1. Add two **PWM** outputs on P1 and P9. Set the fade time to 3 s, which is the braking and speeding up. Make them an
   **H-bridge pair** with each other.
2. Detector at end A, function **Action**: forward → 0 (the train brakes), wait 20 s, reverse → 150.
3. Detector at end B, function **Action**: reverse → 0, wait 20 s, forward → 150.
4. To start, add a button with an action forward → 150.

The H-bridge pair makes sure the train always stops before it changes direction.

---

## 22. Two servos on a joystick (pan and tilt)

**What it does:** a joystick moves a camera, a searchlight or a crane arm in two directions. One servo turns it left
and right (pan) and one servo turns it up and down (tilt).

**You need:** a joystick module (two potentiometers) and two servos.

**Wiring:** connect joystick X to the TTL pin of **P17**, Y to **P18**, and its + and − to 5V and GND. Put the pan
servo on **P1** and the tilt servo on **P2**.

**In the program:** open the example `joystick-2-servos-pan-tilt`, or build it yourself:

1. Add two **Servo** outputs: P1 (pan, 30° to 150°) and P2 (tilt, 60° to 120°), both with 10 ms per degree.
2. Add two inputs with **Read as → Analog — follow**, *Whole range*, dead zone 0: P17 → pan and P18 → tilt.

A smaller range between the two end positions gives a finer control. The servo goes to the same part of the way as
the joystick, at its own speed.

---

## 23. Servo turnouts and a joystick on one board

**What it does:** one IO-Core Basic drives two servo turnouts from DCC. At the same time, a joystick drives a motor
and a crane.

**You need:** two turnouts with servos, a joystick, a motor driver with two inputs and a servo for the crane.

**Wiring:**

- Servo turnouts on **P2** and **P3**.
- Crane servo on **P7**.
- Motor driver IN1 on **P1** and IN2 on **P9**.
- Joystick X on **P17** and Y on **P18**.

The motor outputs need **PWM** pins (P1, P9). A servo on P7 or P8 takes those pins away from dimming.

**In the program:** open the example `servos-2-turnouts-joystick`:

- Outputs 1 and 2: PWM on P1 and P9, as an **H-bridge pair**. Inputs: P17 *upper half* → output 1 and *lower half* →
  output 2.
- Outputs 3 and 4: servos with DCC 1 and 2, as in [recipe 1](#1-servo-decoder).
- Output 5: the crane servo, P18 *whole range*.

The turnouts and the joystick do not get in each other's way. Every input has its own trigger and its own output.

---

## Wiring diagrams

Every example file has its own wiring diagram. You find it in the *Wiring* column of the
[table above](#ready-made-example-files). Every [tutorial](Tutorial.md) lesson has one too. The diagrams show the real
board with every pin of the file wired. Each servo or coil sits next to its turnout, and each frog relay is wired to
its turnout.

Do you only want to see how one kind of part goes on a board? The [wiring diagrams](wiring/README.md) also have generic
pages. For the [IO-Core Basic](Board.md#io-core-basic) they cover servos, relay modules, LEDs and Button Addons.
For the [Power-Core](Board.md#power-core) they cover coils, bistable relays, LED strips and a Button Addon.
