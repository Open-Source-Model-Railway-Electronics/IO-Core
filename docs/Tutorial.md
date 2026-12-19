# IOcore tutorial: from one turnout to signals and joysticks

This tutorial has ten lessons. You start with a single coil turnout and end with signals, joysticks and two boards
that work together. Every lesson builds on the one before.

Each lesson tells you what to wire and what to set in the program. At the end of each lesson you find a file with
the finished result, in the folder [`tutorial`](tutorial/). If you get stuck, open that file with **File → Open…**
and compare it with your own board. Pictures of all the results are at the
[bottom of this page](#the-results-screenshots).

You do not need a board to follow along. Everything in this tutorial works in **Simulate** mode.

| # | Lesson | You learn |
|---|---|---|
| 1 | [Four coil turnouts on DCC addresses](#lesson-1-four-coil-turnouts-on-dcc-addresses) | output, input, DCC address |
| 2 | [Add push buttons on one pin](#lesson-2-add-push-buttons-on-one-pin) | resistor ladder, analog pin, toggle |
| 3 | [Servo turnouts](#lesson-3-servo-turnouts) | servo, end positions, speed, setting at the layout |
| 4 | [Frogs](#lesson-4-frogs) | unifrog, electrofrog, relay modules |
| 5 | [More from a servo: angles, bounce, actions](#lesson-5-more-from-a-servo-angles-bounce-actions) | DCC extended, custom values, bounce |
| 6 | [Actions: one command, many things](#lesson-6-actions-one-command-many-things) | steps, wait times, repeat, interlocking |
| 7 | [A Dutch 3-aspect signal](#lesson-7-a-dutch-3-aspect-signal) | signal output, aspect numbers, signal and turnout together |
| 8 | [An Austrian main signal: two outputs for one aspect](#lesson-8-an-austrian-main-signal-two-outputs-for-one-aspect) | signals with more lamps |
| 9 | [A joystick and two servos on one board](#lesson-9-a-joystick-and-two-servos-on-one-board) | follow inputs, PWM, H-bridge pair |
| 10 | [Two boards: the board link](#lesson-10-two-boards-the-board-link) | board link, steps to other boards |

---

## Before you start

### The idea in four lines

Everything in IOcore is one chain:

1. Something **triggers**: a DCC command from your command station, a push on a button, a train on a sensor.
2. An **input** on the board notices the trigger.
3. The input switches an **output**.
4. The output drives the thing on your layout: a turnout coil, a servo, a lamp.

In the program you set up the inputs and the outputs. The board has 16 of each. A line between an input and an
output means: this input drives that output.

### Try the program without a board

1. Start the program and choose **File → Open example…**. The window opens in the folder with the examples (`Documents\IOcore\examples`).
   Open any file in it.
2. Click **Simulate** at the top. The program now pretends to be the board.
3. Click the little buttons on an input. The output next to it switches, just as it would on the real board.

![Simulate: click the buttons on an input and the servo on the output moves](gifs/simulatorRun.gif)

In Simulate you cannot change anything. Click **Configure** to change things again.

### Three levels

The program has three levels: **Beginner**, **Advanced** and **Expert**. At a lower level the program hides what
you do not need yet. When a lesson mentions something you cannot see, switch to a higher level with **View →
Advanced** or **Expert**. Switching down never deletes anything. More in the
[Manual](Manual.md#beginner-advanced-expert).

### How you connect things to the board

The tutorial uses two boards. Both have the same pins, P1 to P18, but you connect parts to them in different ways.

**IO-Core Basic: a pin header with three rows.** Every pin has a column of three contacts:

| Row | What it is | Wire colour of a servo cable |
|---|---|---|
| **TTL** | the signal of that pin (0 V or 5 V) | orange or yellow |
| **5V** | power for servos and modules | red |
| **GND** | ground | brown or black |

A servo cable has three wires and fits straight onto one column. The servo on P1 goes on the first column, the servo
on P2 on the second, and so on. Check the colours of your servo cable before you plug it in. Some servos use other
colours, and a plug that is the wrong way round can damage the servo.

A **push button** goes between the **TTL** and the **GND** contact of one column.

A **relay module** (a small board with one or more relays) has the contacts IN, VCC and GND. Connect IN to the
**TTL** contact of a pin, VCC to a **5V** contact and GND to a **GND** contact.

**Power-Core: screw terminals in blocks of three.** The 16 outputs sit in blocks of three terminals: **OUT, VCC (+),
OUT**. The middle terminal carries the supply voltage and the two outer terminals are two outputs. For example,
the first block holds the outputs P1 and P2, and the VCC (+) between them. A part that needs power takes its **+**
from a VCC (+) terminal and its **−** from an OUT terminal. The OUT switches to ground.

**Both boards** have a **POW** terminal for the power supply and a **DCC IN** terminal for the two wires of your
command station. The DCC input is isolated, so the board needs no common ground with the track. Without a command
station you can leave DCC IN empty and use buttons only.

The [board guide](Board.md) shows all of this with pictures.

### Three things to know

- **The pins are called P1 to P18**, like the numbers on the board. P17 is A6 and P18 is A7. These two can only read
  an analog voltage.
- **Straight is 1 and curved is 0.** It is the same as the green and the red button on a throttle.
- **Words you may not know** are explained at the top of the [Manual](Manual.md). Where the wires go on the board
  is in the [board guide](Board.md). A list of everything the board can do is on the [Features](Features.md) page.

---

## Lesson 1: Four coil turnouts on DCC addresses

In this lesson you switch four coil turnouts (Peco, Roco, Fleischmann) from your command station. They get the
addresses 1 to 4.

### What you need

- A **Power-Core**. Its outputs are strong enough for coils.
- A power supply of 12 to 16 V.
- Four turnouts with coils.
- A DCC signal on the board.

### How to wire it

A coil turnout has three wires: coil A, coil B and a common wire. Each turnout takes **one block of three
terminals** on the Power-Core:

| Turnout | Coil A goes to | Coil B goes to | Common wire goes to |
|---|---|---|---|
| 1 | OUT **P1** | OUT **P2** | the **VCC (+)** between them |
| 2 | OUT **P3** | OUT **P4** | the **VCC (+)** between them |
| 3 | OUT **P5** | OUT **P6** | the **VCC (+)** between them |
| 4 | OUT **P7** | OUT **P8** | the **VCC (+)** between them |

Then connect the power supply (12 to 16 V) to the **POW** terminal and the two wires from your command station to
the **DCC IN** terminal.

Which coil is A and which is B? It does not matter now. If a turnout moves the wrong way later, swap its two coil
wires. The picture at the end of this lesson shows all the wires.

### Set it up: one turnout first

1. Open **Board → Board settings…** and choose the board type **Power-Core**.
2. Open **output 1** and choose the type **Double pulse**. Set **Pin A** to P1 and **Pin B** to P2.
3. Set the **switch time** to **200 ms**. If it is too short, the turnout does not move. If it is too long, the
   coil gets hot. Never use *steady* for a coil: it burns out.
4. Open **input 1**. Set the function to **Direct control** and the behaviour to **Absolute**.
5. Tick **DCC accessory address** and type **1**.
6. Under **Controls**, choose **output 1**. A line now runs from input 1 to output 1.
   (A shortcut: drag output 1 onto an unused input.)

![Drag a line from an output to an input to connect them](gifs/connectInputOutput.gif)

This is what the two settings panels look like now: output 1 on the left, input 1 on the right.

| Output 1 | Input 1 |
|---|---|
| ![Output 1: double pulse on P1 and P2, switch time 200 ms](images/tutorial/step-1-output.png) | ![Input 1: absolute, DCC address 1, controls output 1](images/tutorial/step-1-input.png) |

That is the whole turnout. Click **Simulate** and press the **straight** and **curved** buttons on input 1. The
output switches each time.

### Now the other three

Repeat the steps for turnouts 2, 3 and 4. Use outputs P3–P4, P5–P6 and P7–P8, and the DCC addresses 2, 3 and 4.

When you are done, you can **Write** everything to the board. Or stay in Simulate and press the buttons there.

### Why Absolute?

Your command station says "straight" or "curved", and the output must do exactly that. **Absolute** does just
that. That is what you want for a throttle.

### Good to know

- A command station sends every command a few times. The board takes the first one and ignores the same address
  for half a second.
- Typed address 1 on your throttle, but the turnout answers on another address? Some command stations (Roco and
  Z21 in their factory mode) count addresses four higher. The board has a setting for that, and a second setting
  that is taught the addresses from your throttle. Both are in the Manual: see
  [Board settings](Manual.md#board-settings) and [Teach the DCC address](Manual.md#teach-the-dcc-address).

**The finished wiring.** The picture shows the real board with every wire of the file. Click it to enlarge.

[![Wiring of lesson-01-coils-dcc](wiring/tutorial/lesson-01-coils-dcc.png)](wiring/tutorial/lesson-01-coils-dcc.png)

**Result:** [`lesson-01-coils-dcc.json`](tutorial/lesson-01-coils-dcc.json) ([screenshot](#lesson-1))

---

## Lesson 2: Add push buttons on one pin

In this lesson you add a panel with four push buttons, one for each turnout. The DCC control keeps working. All
four buttons use **one** pin.

### Why one pin?

A board has only a few pins. A **resistor ladder** puts up to 8 buttons on one analog pin. Every button connects
the pin to GND through a different resistor, so every button gives its own voltage. The board reads that voltage
and knows which button you pressed. The **Button Addon** is a small board with this ladder ready.

### How to wire it

The Button Addon is a small board with 8 buttons. It has a header with three pins and a **COM** terminal.

| Button Addon | Goes to |
|---|---|
| **OUT** | **P18** |
| **+5V** | **5V** |
| **GND** | **GND** |

On a Power-Core, use the three-pin **P18 header**. P18 is the only pin on a Power-Core that takes buttons. On an
IO-Core Basic you can use the **TTL** contact of column P18 (and P17 as well).

The coil turnouts stay wired as in lesson 1.

### Set it up

1. Open input 1. Keep the function **Direct control**, but set the behaviour to **Toggle**. The DCC address stays
   at 1.
2. Under **Triggered by**, choose the pin **P18**. Set **Read as** to **Analog – at a value**.
3. Press button 1 on your panel and look at **Live reading**.
4. Click **Use this value**. The reading becomes the threshold. The board accepts the value plus or minus 10.
5. Do the same for inputs 2 to 4, with buttons 2 to 4. It is the same pin, but another value.

![Input 1 of lesson 2: toggle, DCC 1 and a button on P18 read at a value](images/tutorial/step-2-input.png)

Always measure the value yourself. Resistors differ a little, so do not copy numbers from a drawing.

### One input, two triggers

Input 1 now reacts to the DCC address **and** to the button. It is a single input, so the two stay in step:

- A DCC command sets the state: straight is on, curved is off.
- The button toggles from there.

Try it: throw the turnout from your throttle, then press the button. The turnout goes back, as you expect. This is
why an input with both DCC and a button must be **Toggle**, not Absolute.

### Try it yourself

Add more buttons to the same ladder, for the turnouts of a whole yard. A ladder has 8 buttons. On the IO-Core
Basic you can use P17 (A6) as well. The example `ladder-16-routes-a6-a7` has two ladders with 16 buttons.

**The finished wiring.** The picture shows the real board with every wire of the file. Click it to enlarge.

[![Wiring of lesson-02-coils-ladder](wiring/tutorial/lesson-02-coils-ladder.png)](wiring/tutorial/lesson-02-coils-ladder.png)

**Result:** [`lesson-02-coils-ladder.json`](tutorial/lesson-02-coils-ladder.json) ([screenshot](#lesson-2))

---

## Lesson 3: Servo turnouts

In this lesson you drive a turnout with a servo. It moves slowly and realistically, and there is no coil that can
burn out.

### What you need

An **IO-Core Basic**, three servos and a push button.

### How to wire it

Plug each servo onto the pin header (see [How you connect things to the board](#how-you-connect-things-to-the-board)):

| Part | Goes to |
|---|---|
| Servo 1 | column **P1**: orange on TTL, red on 5V, brown on GND |
| Servo 2 | column **P2**, the same way |
| Servo 3 | column **P3**, the same way |
| Push button (optional) | between **TTL** and **GND** of column **P11** |

Connect the power supply (12 to 18 V) to the **POW** terminal and your command station to the **DCC IN**
terminal. If you use many servos, give them a separate 5 V supply, because the 5 V of the header may be too weak.
The picture at the end of this lesson shows all the wires.

### Set it up

1. Open **Board → Board settings…** and choose the board type **IO-Core Basic**.
2. Open **output 1**. Choose the type **Servo** and pin **P1**.
3. Set the two end positions with the sliders: **Position 0 (curved)** and **Position 1 (straight)**. Tick **Live**
   and the servo moves while you slide. Start with 80° and 100°.
4. Set the **speed** in milliseconds per degree. At 20 ms/° the servo needs 0.4 s for 20°. A higher number is
   slower. The total time is shown next to it.
5. Open **input 1**. Choose **Direct control**, **DCC address 1** and **output 1**. As in lesson 1, you can add a
   button on a pin as well (lesson 2).
6. Set up outputs 2 and 3 in the same way. Give output 3 a slow speed of 50 ms/°. That is how a heavy turnout
   looks.

![A servo output: pin, end positions and speed](images/tutorial/step-3-servo.png)

### Good to know

- Position 0 may be larger than position 1. The servo then turns the other way. Use this to swap the direction
  without touching the linkage.
- When you switch on the board, a servo **stays where it was**. There is no sweep across the layout.
- A servo does not need a pulse like a coil. It **holds** its position.

### Setting servos at the layout

You find the final positions with your hands on the layout, not in front of the PC. There are two ways.

- **Phone remote:** slide **curved** or **straight** on your phone, and the servo moves along. The position is
  saved at once.
- **CONFIG button and your throttle:**
  1. Hold CONFIG for 2 seconds. The LED blinks.
  2. A short press selects the next servo, and it moves.
  3. Select **loco address 9999**. The **speed knob** now moves the servo.
  4. **F1** saves the curved position and **F2** saves the straight position. **F3** moves the servo over and
     **F5** selects the next servo.
  5. Hold CONFIG for 2 seconds again to stop.

  Details are in the [Manual](Manual.md#setting-servos-at-the-layout).

**The finished wiring.** The picture shows the real board with every wire of the file. Click it to enlarge.

[![Wiring of lesson-03-servo-turnouts](wiring/tutorial/lesson-03-servo-turnouts.png)](wiring/tutorial/lesson-03-servo-turnouts.png)

**Result:** [`lesson-03-servo-turnouts.json`](tutorial/lesson-03-servo-turnouts.json) ([screenshot](#lesson-3))

---

## Lesson 4: Frogs

In this lesson you give a turnout with a live frog the right polarity, every time.

### What is a frog?

The **frog** is the metal point where the two rails cross.

- On a **live frog** turnout (Peco Electrofrog and most hand-built turnouts), the frog must get the polarity of
  the route that is set. Otherwise a loco stalls on it, or you get a short circuit.
- On an **insulated** frog (Peco Insulfrog) you need nothing. Choose **None (dead frog)**.

You have three choices:

| Choice | Relays | When to use it |
|---|---|---|
| **None** | 0 | a plastic or insulated frog |
| **Unifrog** | 1 change-over relay | a frog fed from one side; the relay switches the frog to the right rail |
| **Electrofrog** | 2 relays (A = straight, B = curved) | both ways, with **break before make**: while the turnout moves, both relays are off for a moment, so there is never a short circuit |

### How to wire it

Use a relay **module**, not a bare relay. A module has a transistor and a diode, and a pin cannot drive a bare
relay. Put the relay modules on the pins right after the servos, so that one module takes one row of the header.

The three servos stay on P1, P2 and P3, as in lesson 3. The file `lesson-04-frogs` adds the relays:

| Turnout | Servo on | Frog | Relay module contacts |
|---|---|---|---|
| 1 | P1 | unifrog | one relay: **IN** to the TTL contact of **P5** |
| 2 | P2 | electrofrog | two relays: **IN1** to the TTL contact of **P6** and **IN2** to the TTL contact of **P7** |
| 3 | P3 | plastic frog | no relay |

Every relay module also needs power: **VCC** to a **5V** contact and **GND** to a **GND** contact of the pin
header.

Now wire the relay contacts to the turnout. Each relay has three contacts: **COM** (common), **NO** (normally open)
and **NC** (normally closed).

- **Unifrog, one relay:**
  - COM goes to the **frog**.
  - NO goes to **stock rail A**, the rail on the straight side.
  - NC goes to **stock rail B**, the rail on the diverging side.

  The relay connects the frog to the rail of the route that is set.
- **Electrofrog, two relays:**
  - Both COM contacts go to the **frog**.
  - NO of relay A goes to **stock rail A**.
  - NO of relay B goes to **stock rail B**.

  Only one relay is on at a time. While the servo moves, both are off.

The picture at the end of this lesson shows both kinds.

### Set it up

1. Open output 1. Under **Frog relays**, choose **Unifrog** and pin **P5**.
2. Open output 2. Choose **Electrofrog** and the pins **P6** (relay A) and **P7** (relay B).
3. Tick **Relays switch on LOW** if your module is one of the usual blue ones with an optocoupler. Those switch
   when their input is LOW. What the relays *mean* stays the same.

![The frog relay choices: unifrog (one relay) and electrofrog (two relays)](images/outputs_explained_frogs.png)

### When does the relay switch?

- **With a servo,** the unifrog relay switches exactly when the servo passes the middle of its travel.
- **With a coil turnout,** it switches at the end of the pulse. On the Power-Core the frog relays are 12 V relays
  on two more outputs, and you do *not* tick *LOW*.

### Check it

Put a lamp or a meter on the frog before you put a loco on it. If the polarity is wrong:

- swap the frog connections at the relay, or
- with a servo, press **F4** on your throttle in CONFIG mode. That inverts the frog relays of that servo.

**The finished wiring.** The picture shows the real board with every wire of the file. Click it to enlarge.

[![Wiring of lesson-04-frogs](wiring/tutorial/lesson-04-frogs.png)](wiring/tutorial/lesson-04-frogs.png)

**Result:** [`lesson-04-frogs.json`](tutorial/lesson-04-frogs.json) ([screenshot](#lesson-4))

---

## Lesson 5: More from a servo: angles, bounce, actions

A servo can do more than throw a turnout. In this lesson you look at three things: an exact angle, a bounce, and a
crane that moves by itself. Open `lesson-05-servo-extras`. Outputs 4 and 5 of that file are a **semaphore arm** and
a **crane**.

### How to wire it

You need only **two more servos** on top of lesson 4. They are plain servos, wired like the servos of lesson 3:

| Part | Goes to |
|---|---|
| Semaphore arm (a servo) | column **P4**: orange on TTL, red on 5V, brown on GND |
| Crane (a servo) | column **P8**: orange on TTL, red on 5V, brown on GND |

Nothing else changes. The turnouts, relays and push button stay as in lessons 3 and 4.

This picture shows only the two new servos on the board:

[![The two new servos of lesson 5](wiring/tutorial/lesson-05-new-parts.png)](wiring/tutorial/lesson-05-new-parts.png)

### An angle with DCC extended

A normal DCC command says straight or curved. The **DCC extended** command carries a number from 0 to 255. A servo
takes that number as an **angle between 10° and 170°**.

In the example, the crane is input 5 with address 5. Send "extended 45" from your throttle or program and the crane
goes to 45°. Send "extended 135" and it goes to 135°. It moves at its own speed. One address gives you every
position: a crane arm, or a gate that opens to any width.

### Custom values

You do not need DCC extended to get other angles. Open an input and tick **Custom values**. Each of the two states
(off and on) then sends its own angle, for example **off = 45°** and **on = 135°**.

![Input 5 of lesson 5: Custom values, off = 45° and on = 135°](images/tutorial/step-5-angles.png)

A button on a panel, a turnout button, or a DCC straight or curved command now moves the servo to those angles. The
two values use two steps of the board's action memory. Custom values also work for a signal, PWM and sound.

### Bounce (Expert level)

A real semaphore arm falls on its stop and bounces a little. To get that:

1. Switch to the **Expert** level.
2. On output 4, tick **Bounces at position 0**. Position 0 is the *stop* position.

![Output 4: Bounces at position 0, speed 15 ms/°](images/tutorial/step-5-bounce.png)

When the arm reaches that position, it bounces back a few degrees and settles. A good start is a speed of about
15 ms/°, a stop position of 90° (horizontal) and a clear position of 135°.

Even better: the arm can **follow a detector**. A *Sensor* input on a track pin tells the arm: occupied means stop,
free means clear. You need no DCC for that. See the `block-signals-semaphore` example.

### A crane that moves by itself

The crane can also move without any help: out to 45°, wait 3 s, to 135°, wait 3 s, and back to 90°. One DCC command
(address 10) or one button starts it. That is an **Action**, and actions are the subject of the next lesson. You
find this one as input 6 of `lesson-06-actions`.

**The finished wiring.** This picture shows the real board with every wire of the whole file, including the frog
relays of lesson 4. Click it to enlarge.

[![Wiring of lesson-05-servo-extras](wiring/tutorial/lesson-05-servo-extras.png)](wiring/tutorial/lesson-05-servo-extras.png)

**Result:** [`lesson-05-servo-extras.json`](tutorial/lesson-05-servo-extras.json) ([screenshot](#lesson-5))

---

## Lesson 6: Actions: one command, many things

An **Action** is a list of steps that the board does one after another. Each step sets **one output** to **one
value** and then waits.

Everything that needs more than one output is an action: a track route, a crane animation, a level crossing.

**Wiring:** this lesson needs no new wires. It uses the board of lesson 5. The actions only start things that are
already connected. This picture shows the servos that the two actions move: the three turnouts and the crane.

[![The servos that the actions of lesson 6 move](wiring/tutorial/lesson-06-turnouts-and-crane.png)](wiring/tutorial/lesson-06-turnouts-and-crane.png)

### Make an action

Here you build the action *All turnouts straight* of `lesson-06-actions` (input 7).

1. Open input 7. Set the function to **Action** and the **DCC address** to **11**. Set **Action starts on** to
   *any command*.
2. Add the steps. Draw a line from the input to an output, or press **+ Add step**. For this action:
   - step 1: *Turnout 1 → straight*, wait 1 s
   - step 2: *Turnout 2 → straight*, wait 1 s
   - step 3: *Turnout 3 → straight*

   Every line you draw from the input to an output adds one step to the list:

   ![Draw a line from an input to each output: every line is one step of the action](gifs/settingActions.gif)
3. Set the **value** of every step. It is curved or straight for a turnout, an angle for a servo, an aspect for a
   signal, a level for PWM or a track number for sound.
4. Set the **wait time**. Without *Own wait time per action step* (in Board settings), every step waits the board's
   fixed time of 0.3 s. With it, every step has its own time. In this example it is on.

   ![Give each step of the action its own value and wait time](gifs/settingAction2.gif)

### Run an action

Click **Simulate** and press **start** on the input. The steps run one after another, with the wait time between
them. The line of the step that runs lights up.

![An action in Simulate: four servos move one after another](gifs/runningAction.gif)

An action works the same way with lamps or relays. In this one, the second action sets four outputs one after
another, with a pause between them:

![An action in Simulate that switches four outputs one after another](gifs/runningAction2.gif)

![The action Crane: out and back: three steps, each with its own value and wait time](images/tutorial/step-6-action.png)

### The rules of an action

- **It starts** when you press a button (not when you let go), or on a DCC command. A DCC command can be *any*,
  *straight only* or *curved only*. Two actions can share one address. A level crossing on address 50 can close
  on *straight* and open on *curved*. Lesson 7 uses this.
- **It always finishes.** If you start it again while it runs, nothing happens.
- **It has up to 16 steps.** The same output may occur more than once, for example a servo first to 45° and then
  to 135°.
- **It can repeat.** Tick *Repeat: start again after the last step* and the action loops. That is a crane that
  keeps working, or a day that runs by itself. If you trigger it again, it finishes this round and then stops. The
  pause between two rounds is the wait time of the last step.
- **The order matters.** For turnouts it hardly matters, but one by one uses less current. For a signal and a
  turnout it matters a lot (lesson 7).

### Interlocking

What happens if an action starts while another one still runs? That is the **interlocking** setting, in Board
settings:

| Setting | What happens |
|---|---|
| **Off** | both actions run |
| **On** | the second action is ignored |
| **Automatic** | actions with turnouts run one at a time; lights may run together |

![Board settings: Own wait time per action step and Action interlocking](images/tutorial/step-6-interlock.png)

For an action that repeats, use *Automatic* or *Off*.

**The finished wiring.** This picture is the same as in lesson 5: the real board with every wire of the whole file.
Click it to enlarge.

[![Wiring of lesson-06-actions](wiring/tutorial/lesson-06-actions.png)](wiring/tutorial/lesson-06-actions.png)

**Result:** [`lesson-06-actions.json`](tutorial/lesson-06-actions.json) ([screenshot](#lesson-6)). More ideas are in the [examples](examples.md), recipes 6, 8, 9 and 10.

---

## Lesson 7: A Dutch 3-aspect signal

In this lesson you build a signal with a green, a yellow and a red lamp, together with a turnout. First you set
them by hand. Then you let one action set both, in the right order.

The lamps mean: green is clear, yellow is proceed slowly, red is stop. On a real Dutch layout the meaning of yellow
depends on the era and the signal, so use what fits yours.

### What you need

A **Power-Core**, a coil turnout, and a signal with a **common +**. That means all lamps of the signal share one
wire, and that wire goes to the plus. If the signal has LEDs, it needs a series resistor for each LED, inside the
signal.

### How to wire it

| Part | Wire | Goes to |
|---|---|---|
| Turnout | coil A | OUT **P1** |
| Turnout | coil B | OUT **P2** |
| Turnout | common wire | the **VCC (+)** between P1 and P2 |
| Signal | common wire | any **VCC (+)** terminal, for example the one next to P3 |
| Signal | green lamp (A) | OUT **P3** |
| Signal | yellow lamp (B) | OUT **P4** |
| Signal | red lamp (D) | OUT **P5** |

The supply goes on **POW** and the command station on **DCC IN**, as in lesson 1.

### The 4-aspect signal output

A signal output has up to four lamps: **A green, B yellow, C white and D red**. Red (stop) is always **D**, also on
a signal with two or three lamps. The signal in this lesson uses A, B and D.

### Set it up

1. **Add the signal.** Open output 2. Choose the type **4-aspect signal** and the pins **A = P3, B = P4, D = P5**.
   Leave C empty. The start aspect is **red**.
2. **Control it with a normal turnout command.** Open input 2 (address 2). Choose *Direct control*, *Absolute* and
   output 2. A normal turnout command now gives **red (curved)** or **green (straight)**. The example does this
   with custom values: off is red and on is green.
3. **Get yellow with DCC extended.** Send the number 2 to address 2, and the signal shows yellow. Every aspect is a
   number: lamp A is 1, B is 2, C is 4 and D is 8, added up. Flashing lamps are 16, 32, 64 and 128.

   You do not have to calculate. Click **Aspect numbers** and choose for each lamp *on*, *off* or *flashing*. The
   window shows the number.

   | Aspect | Lamps | Number |
   |---|---|---|
   | Green | A | 1 |
   | Yellow | B | 2 |
   | Red | D | 8 |

### The route with an action

A signal must not show green while the turnout is still moving. Make two actions on **address 10**:

| Action | Starts on | Steps |
|---|---|---|
| Straight ahead | DCC 10, *straight only* | 1. signal **red** (wait 0.5 s), 2. turnout **straight** (wait 1 s), 3. signal **green** |
| Diverging | DCC 10, *curved only* | 1. signal **red** (wait 0.5 s), 2. turnout **curved** (wait 1 s), 3. signal **yellow** |

![The 4-aspect signal output: pins A, B and D](images/tutorial/step-7-signal.png)

![The aspect picker: choose per lamp on, off or flashing](images/route-aspect.png)

A step for a signal uses the aspect as its **value**: 1, 2 or 8. Click the aspect picker and tick the lamps.

Now the green or the red button on your throttle sets the whole route, in the right order.

### Block signals

Do you want a signal that is red whenever the block behind it is occupied? Use the **Block signal** output together
with a **Sensor** input. See the [Manual](Manual.md#block-signals) and recipe 17.

**The finished wiring.** The picture shows the real board with every wire of the file. Click it to enlarge.

[![Wiring of lesson-07-signal-nl](wiring/tutorial/lesson-07-signal-nl.png)](wiring/tutorial/lesson-07-signal-nl.png)

**Result:** [`lesson-07-signal-nl.json`](tutorial/lesson-07-signal-nl.json) ([screenshot](#lesson-7)). Also: `signals-5x3-lamps` (five 3-lamp signals).

---

## Lesson 8: An Austrian main signal: two outputs for one aspect

In this lesson you build a signal that has **more lamps than one signal output has**. One aspect then lights lamps
on **two** outputs at once.

A signal output has four lamps. An Austrian (ÖBB) main signal, the *Hauptsignal*, needs more: besides red, green
and yellow it has a second green and a white lamp. The solution is **two signal outputs for one signal**, one for
each **head**. Then you make **one action per aspect**, and each action sets both heads at once.

> **Read this first.** The lamp assignment below follows the terminal list of the **Roco Z21 signal decoder**
> for the ÖBB main signal: red; green; yellow for *Frei mit 40 km/h*; a second green for *Frei mit 60 km/h*;
> white lamps for the substitute signal and other aspects. It was **not** checked against the official ÖBB signal
> book (the catalogue of signals in the Austrian railway regulations). It is not confirmed how many green lamps
> *Frei* has on a real signal, or exactly how the 40 and 60 aspects look. The distant signal has the same
> problem: two yellow lamps for *Vorsicht* and two green lamps for *Frei*.
>
> Treat the file as a template to change. Compare it with a photo or the description of the signal you copy, and
> change the aspect values in the actions. The steps below show how. The mechanism is the point of this lesson.

### What you need

A Power-Core, a signal with a common +, and three signal outputs: main head 1, main head 2 and the distant signal.

### How to wire it

The common wire of every signal goes to a **VCC (+)** terminal. Every lamp goes to its own OUT terminal:

| Output | Lamp | Goes to OUT |
|---|---|---|
| 1 Main signal, head 1 | green (A) | **P1** |
| | yellow (B) | **P2** |
| | red (D) | **P3** |
| 2 Main signal, head 2 | green, the second one (A) | **P4** |
| | white (C) | **P5** |
| 3 Distant signal | green (A) | **P6** |
| | yellow (B) | **P7** |
| | green, the second one (C) | **P8** |
| | yellow, the second one (D) | **P9** |

### The outputs

These are in the file `lesson-08-signal-austria`:

| Output | Lamps | Pins |
|---|---|---|
| 1 Main signal, head 1 | A green, B yellow, D red | P1, P2, P3 |
| 2 Main signal, head 2 | A green (the second one), C white | P4, P5 |
| 3 Distant signal | A green, B yellow, C green (2), D yellow (2) | P6–P9 |

![Output 1, head 1 of the main signal](images/tutorial/step-8-head.png)

These are the same 4-aspect signal outputs as in lesson 7. The colours at the top of the screen are only for the
screen. Set them to what you use.

### The actions: one for each aspect

Every action starts on its own DCC address (20 to 23), on *any command*.

| Aspect | Address | Head 1 | Head 2 |
|---|---|---|---|
| Halt (stop) | 20 | red = **8** | off = **0** |
| Frei (clear) | 21 | green = **1** | off = **0** |
| Frei mit 40 km/h | 22 | yellow = **2** | off = **0** |
| Frei mit 60 km/h | 23 | green = **1** | green = **1** |

Every action has **two steps** with a wait of 0: first head 1, then head 2. In the last row, two outputs together
show one aspect.

Look at the **0** on head 2 in the other rows. An action must set **every output it owns**. If *Frei* did not
switch head 2 off, the second green from *Frei mit 60* would stay on.

![The action Frei (DCC 21): two steps, one for each head](images/tutorial/step-8-action.png)

### The distant signal

The distant signal announces the **next** main signal, not this one. So it gets its **own** control: input 5,
address 30, direct control with custom values:

- *curved* is **10** (yellow and yellow: *Vorsicht*)
- *straight* is **5** (green and green: *Frei*)

Your command station, or an action of the *next* signal, sets it. Put it on the same mast only if your signal
really has a distant signal.

### More aspects, other signals

The unused lamps (the white lamp on head 2) are for the other aspects, like the substitute signal and *Fahrverbot
aufgehoben*. Add one action for each aspect, with the lamps from the description of your signal. The **Aspect
numbers** window gives you the numbers.

You can solve every signal that needs more than four lamps in the same way: split the lamps over outputs, and let
**one action set them all**.

**The finished wiring.** The picture shows the real board with every wire of the file. Click it to enlarge.

[![Wiring of lesson-08-signal-austria](wiring/tutorial/lesson-08-signal-austria.png)](wiring/tutorial/lesson-08-signal-austria.png)

**Result:** [`lesson-08-signal-austria.json`](tutorial/lesson-08-signal-austria.json) ([screenshot](#lesson-8))

---

## Lesson 9: A joystick and two servos on one board

In this lesson you steer a crane with a joystick. The crane has two servos, one for pan and one for tilt. Then you
put servo turnouts and a joystick-driven motor on the same board.

### How a joystick works

A joystick is two knobs, one for each direction. Each knob gives a voltage between 0 V (one end) and 5 V (the
other end). In the middle it gives 2.5 V.

A **follow** input reads that voltage every 50 ms and hands it to an output, in proportion.

### How to wire it

A joystick module has three wires for each axis. Two wires are for the supply, and the middle wire (the wiper) gives
the voltage.

| Joystick wire | Goes to |
|---|---|
| **5V** (the end of the knob) | a **5V** contact of the pin header |
| **GND** (the other end) | a **GND** contact of the pin header |
| **X** (the wiper) | the **TTL** contact of column **P17** (A6) |
| **Y** (the wiper) | the **TTL** contact of column **P18** (A7) |

P17 and P18 are analog inputs, so they read the voltage of the wiper. The two servos of the next part go on
columns P1 and P2, as in lesson 3.

### Pan and tilt: two servos on a joystick

Open the file `lesson-09a-joystick-pan-tilt`.

1. **Output 1:** type *Servo*, pin P1, positions 30° and 150°, speed 10 ms/°. Call it *Pan*.
2. **Output 2:** type *Servo*, pin P2, positions 60° and 120°. Call it *Tilt*.
3. **Input 1:** function **Direct control**. Set *Read as* to **Analog – follow**, the pin to **P17**, **Follow:
   whole range** and the dead zone to **0**. It controls output 1.
4. **Input 2:** the same, on **P18**. It controls output 2.

![An analog input that follows the joystick](images/follow-input.png)

A servo follows the same part of the way between its two positions, at its own speed. With the joystick in the
middle, the servo stands in the middle of its two positions. To limit the range, bring the end positions closer
together.

### Two servo turnouts, a motor and a crane on one board

Open the file `lesson-09b-servos-joystick-motor`. It is the joystick example, with two turnouts added next to it.

| Output | What | Pin |
|---|---|---|
| 1 | Motor forward (IN1 of a motor driver), PWM | P1 |
| 2 | Motor reverse (IN2), PWM | P9 |
| 3, 4 | Servo turnouts, DCC 1 and 2 | P2, P3 |
| 5 | Crane servo | P7 |

To wire it, plug the three servos onto the columns P2, P3 and P7 of the pin header. Connect **IN1** of the motor
driver to the **TTL** contact of column P1, and **IN2** to the **TTL** contact of column P9. The motor driver needs
its own power supply for the motor. Follow the instructions that came with it.

- **The motor** needs **two follow inputs on the same pin (P17)**. The *upper half* drives output 1 (forward) and
  the *lower half* drives output 2 (reverse). In the middle, a **dead zone** (a band where the output stays at 0)
  stops the motor.
- **The H-bridge pair:** set it on output 1 and choose output 2. An output of the pair only starts when the other
  is at 0. So when you pull the joystick straight from forward to back, the motor first slows down and only then
  reverses. Give the outputs a **fade time** of 1 s, so that the motor also starts and stops gently.
- **PWM pins:** only the pins marked **~** can dim: P1, P3, P4, P7, P8 and P9. A servo on P7 or P8 takes those
  away. That is why the motor outputs use P1 and P9, and the servos use P2, P3 and P7.
- **The crane** is the second axis (P18), with the **whole range** and a dead zone of 0.
- **A 10 kΩ joystick** bends the middle a little. Make the dead zone larger.
- **The turnouts** are normal servo turnouts (lesson 3). The joystick does not affect them.

**The finished wiring.** The pictures show the real board with every wire of each file. Click one to enlarge.

[![Wiring of lesson-09a-joystick-pan-tilt](wiring/tutorial/lesson-09a-joystick-pan-tilt.png)](wiring/tutorial/lesson-09a-joystick-pan-tilt.png)

[![Wiring of lesson-09b-servos-joystick-motor](wiring/tutorial/lesson-09b-servos-joystick-motor.png)](wiring/tutorial/lesson-09b-servos-joystick-motor.png)

**Result:** [`lesson-09a-joystick-pan-tilt.json`](tutorial/lesson-09a-joystick-pan-tilt.json) ([screenshot](#lesson-9)) and [`lesson-09b-servos-joystick-motor.json`](tutorial/lesson-09b-servos-joystick-motor.json) ([screenshot](#lesson-9)). Also: the `joystick-motor-servo` example.

---

## Lesson 10: Two boards: the board link

In this lesson one board has the buttons, and the turnouts and signals are on another board. The two boards talk
to each other over two wires.

### How the link works

Connect **LINK OUT** of the first board to **LINK IN** of the second board. It does not matter which wire goes
where. Every board passes the commands on and carries them out, as if they came from your command station.

So a step "#5 straight" over the link does exactly what a DCC command for address 5 does.

### The receiving board

The receiving board needs nothing special. Take the board of lesson 1 (`lesson-10b-receiver`). Its four turnouts
answer to addresses 1 to 4, from your command station and from the link.

### The wiring

| From | To |
|---|---|
| **LINK OUT** terminal of the sending board | **LINK IN** terminal of the receiving board (two wires) |
| Button Addon **OUT** (sender) | column **P17**, TTL contact |
| Button Addon **+5V** and **GND** (sender) | a **5V** and a **GND** contact of the pin header |
| Panel switch (sender) | between **TTL** and **GND** of column **P11** |

The receiving board is wired as in lesson 1: four coil turnouts on its outputs and the supply on POW. Both boards
need their own power supply.

### The sending board

The sending board is `lesson-10a-sender`, an IO-Core Basic with the buttons of a ladder on P17.

1. **Output 1:** choose the type **Board link (TX)**. This is the output that sends.
2. **Input 1:** choose the function **Action**, with a button on a pin (or a DCC address). Its steps go to the
   board link output, and each step carries an **address** (#1 to #255) and **curved**, **straight** or a
   **value**:
   - step 1: board link → address 1, straight, wait 1 s
   - step 2: board link → address 2, straight

   Button 1 now sets turnouts 1 and 2 to straight, one after the other. Button 2 does the same with *curved*.
   Button 3 sets turnout 3.
3. The wait time of a step is also the **time between the commands**. That is why the turnouts move one by one.

![The sending board: the action of button 1 sends two commands through the board link](images/tutorial/step-10-sender.png)

A **value** step works like DCC extended: a signal on the other board shows that aspect, and a servo goes to that
angle. So the signal of lesson 8 can sit on a third board, and one action on the control board can set it.

### Rules

- The link and your command station use the same addresses. Take addresses your command station does not use,
  unless you want both to work.
- The link only works **without a PC**. Five seconds after power-up, the serial line becomes the board link.
- A board with a sound output cannot send. A Bluetooth module in its socket blocks LINK IN.
- You can have up to 16 boards after the first one. Never connect the last board back to the first.

### Action or own address?

Use an **Action** for almost everything. The button does not care which board a turnout is on. You read what
happens in one place, and later you can add a signal to the same button without a new wire.

The board link output also has an **own address**. It is used when a step does not bring its own address. That is
why it suits the three things that have **no steps**:

| Use the own address for | Why an action does not fit |
|---|---|
| a **two-position switch** (a panel switch for a turnout on another board) | a switch has two states and there is no press to start an action from; *Absolute* sends straight or curved to the address |
| a **follow** input (a joystick on this board, a motor or servo on another) | the value changes all the time |
| **DCC extended** from your command station, handed on to a board link output | there are no steps |

If you set an own address for a push button, make it an action instead.

In the file, the board link output has **own address 4**. Input 4 is a **panel switch on P11**, with direct control,
*Absolute*, and no steps. The switch sends straight or curved to address 4, so it throws turnout 4 of the receiving
board.

**The finished wiring.** The pictures show the real board with every wire of each file. Click one to enlarge.

[![Wiring of lesson-10a-sender](wiring/tutorial/lesson-10a-sender.png)](wiring/tutorial/lesson-10a-sender.png)

[![Wiring of lesson-10b-receiver](wiring/tutorial/lesson-10b-receiver.png)](wiring/tutorial/lesson-10b-receiver.png)

**Result:** [`lesson-10a-sender.json`](tutorial/lesson-10a-sender.json) ([screenshot](#lesson-10)) and [`lesson-10b-receiver.json`](tutorial/lesson-10b-receiver.json) (the board of lesson 1).

---

## What next?

- [Examples](examples.md): level crossings, block signals, semaphores, day and night, a shuttle train, sound.
- [Manual](Manual.md): the complete reference.
- [Features](Features.md): everything the board can do, on one page.
- Build your own: **File → Open example…**, change it, and save it under your own name.

---

## The results (screenshots)

This is how your board looks at the end of each lesson, with the file it comes from. The pictures use the dark
theme and the Expert level.

### Lesson 1

Output 1 is a double pulse (P1, P2, 200 ms). Input 1 has DCC address 1. File: [`lesson-01-coils-dcc.json`](tutorial/lesson-01-coils-dcc.json)

![Lesson 1](images/tutorial/lesson-01-coils-dcc.png)

### Lesson 2

Input 1 has a DCC address *and* the button of a ladder on P18 (*at a value*, threshold 176). File: [`lesson-02-coils-ladder.json`](tutorial/lesson-02-coils-ladder.json)

![Lesson 2](images/tutorial/lesson-02-coils-ladder.png)

### Lesson 3

Three servo turnouts with DCC addresses 1 to 3. Turnout 1 is also on a button (P11). File: [`lesson-03-servo-turnouts.json`](tutorial/lesson-03-servo-turnouts.json)

![Lesson 3](images/tutorial/lesson-03-servo-turnouts.png)

### Lesson 4

Turnout 2 has an electrofrog (relays on P6 and P7). Turnout 1 has a unifrog on P5. File: [`lesson-04-frogs.json`](tutorial/lesson-04-frogs.json)

![Lesson 4](images/tutorial/lesson-04-frogs.png)

### Lesson 5

The semaphore arm bounces at position 0, at 15 ms per degree. The crane has the custom values 45° and 135°. File: [`lesson-05-servo-extras.json`](tutorial/lesson-05-servo-extras.json)

![Lesson 5](images/tutorial/lesson-05-servo-extras.png)

### Lesson 6

Input 6 is an action for the crane: three steps with their wait times. Input 7 sets all turnouts to straight. File: [`lesson-06-actions.json`](tutorial/lesson-06-actions.json)

![Lesson 6](images/tutorial/lesson-06-actions.png)

### Lesson 7

The action *Straight ahead* (DCC 10, straight only): the signal goes red, then the turnout moves, then the signal goes green. File: [`lesson-07-signal-nl.json`](tutorial/lesson-07-signal-nl.json)

![Lesson 7](images/tutorial/lesson-07-signal-nl.png)

### Lesson 8

*Frei mit 60 km/h*: one action with two steps, so two outputs together show one aspect. File: [`lesson-08-signal-austria.json`](tutorial/lesson-08-signal-austria.json)

![Lesson 8](images/tutorial/lesson-08-signal-austria.png)

### Lesson 9

Two follow inputs, one for each axis of the joystick: pan on P17 and tilt on P18. The file of part two, `lesson-09b-servos-joystick-motor`, looks the same, with a motor and two turnouts added. File: [`lesson-09a-joystick-pan-tilt.json`](tutorial/lesson-09a-joystick-pan-tilt.json)

![Lesson 9](images/tutorial/lesson-09a-joystick-pan-tilt.png)

### Lesson 10

The sender. Buttons 1 to 3 are actions with steps to the board link (#1, #2, …). The panel switch uses the own address 4. File: [`lesson-10a-sender.json`](tutorial/lesson-10a-sender.json)

![Lesson 10](images/tutorial/lesson-10a-sender.png)

Lesson 10 also has [`lesson-10b-receiver.json`](tutorial/lesson-10b-receiver.json): the board of lesson 1, which receives the commands.
