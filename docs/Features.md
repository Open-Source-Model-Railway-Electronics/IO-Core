# IOcore: everything it can do

This page is a map. It lists what IOcore can do, sorted by subject, and tells you where to read more and which
tutorial lesson or example shows it. The details are in the [Manual](Manual.md).

Not sure where to start? Do the [tutorial](Tutorial.md). It takes you from a single coil turnout to signals and
joysticks.

| I want to … | Read | Try |
|---|---|---|
| switch turnouts from my command station | [Turnouts](#turnouts) | [Lesson 1](Tutorial.md#lesson-1-four-coil-turnouts-on-dcc-addresses) |
| switch them with buttons too | [Inputs](#inputs-what-starts-something) | [Lesson 2](Tutorial.md#lesson-2-add-push-buttons-on-one-pin) |
| use servos for turnouts | [Turnouts](#turnouts) | [Lesson 3](Tutorial.md#lesson-3-servo-turnouts) |
| switch the frog | [Turnouts](#turnouts) | [Lesson 4](Tutorial.md#lesson-4-frogs) |
| build a signal | [Signals](#signals) | [Lesson 7](Tutorial.md#lesson-7-a-dutch-3-aspect-signal), [Lesson 8](Tutorial.md#lesson-8-an-austrian-main-signal-two-outputs-for-one-aspect) |
| set up a whole track route with one command | [Actions](#actions) | [Lesson 6](Tutorial.md#lesson-6-actions-one-command-many-things) |
| drive a motor or servo with a joystick | [Inputs](#inputs-what-starts-something) | [Lesson 9](Tutorial.md#lesson-9-a-joystick-and-two-servos-on-one-board) |
| use more than one board | [More than one board](#more-than-one-board) | [Lesson 10](Tutorial.md#lesson-10-two-boards-the-board-link) |

## Turnouts

| Part | Output type | Board |
|---|---|---|
| Servo turnout | **Servo** | IO-Core Basic |
| Coil turnout (Peco, Roco, Fleischmann) | **Double pulse** | Power-Core |
| Point motor with 3 wires (MTB MP1) | **Double steady** | Power-Core |
| Bistable relay, polarity reverser | **Double pulse** | Power-Core |
| Frog of a live-frog turnout | **Unifrog** (1 relay) or **Electrofrog** (2 relays), on the turnout output | both |

Every turnout output can have one DCC address and one button at the same time.

A servo can also go to an exact angle (DCC extended), bounce at its end position, and follow a knob, a joystick or a
detector (a semaphore arm). You can set the end positions at the layout, with the CONFIG button or a phone.

Read more: [Manual, Outputs](Manual.md#3-outputs). Try it: [Lesson 3](Tutorial.md#lesson-3-servo-turnouts),
[Lesson 5](Tutorial.md#lesson-5-more-from-a-servo-angles-bounce-actions).

## Inputs: what starts something

Every input has a **trigger**: a DCC address, a pin, or both. A pin can be a push button or a switch, a sensor, or
an analog pin that reads a voltage (a resistor ladder with 8 buttons, a light sensor, a knob or a joystick).

What an input does with its trigger is its **function**:

| Function | What it does |
|---|---|
| **Direct control** | switches one output: *toggle* (every press) or *absolute* (follows the input) |
| **Action** | runs a list of steps |
| **Sensor** | only reports its state, to block signals and semaphore arms, or to an action that waits for it |
| **Follow** | a knob or joystick drives a motor, a lamp or a servo in proportion |

Read more: [Manual, Inputs](Manual.md#4-inputs). Try it: [Lesson 2](Tutorial.md#lesson-2-add-push-buttons-on-one-pin).

## Signals

- A light signal with up to four lamps (**A green, B yellow, C white, D red**). A normal turnout command gives red or
  green. Any other aspect uses DCC extended or an action step.
- A signal with more lamps, or two heads, uses two outputs that one action sets together.
- **Block signals** set their own aspect from track occupancy, with a **Block signal** output and **Sensor** inputs.
- A semaphore signal is a servo that follows a detector.

Read more: [Manual, 4-aspect signal](Manual.md#4-aspect-signal) and [Block signals](Manual.md#block-signals).
Try it: [Lesson 7](Tutorial.md#lesson-7-a-dutch-3-aspect-signal),
[Lesson 8](Tutorial.md#lesson-8-an-austrian-main-signal-two-outputs-for-one-aspect).

## Actions

An **Action** is a list of up to 16 steps. Each step sets one output to a value and then waits. It starts on a
button press or a DCC command, and it can repeat. A step can also wait for an input, for as long as it takes.

Typical uses are a track route (turnouts and a signal), a crane animation, house lights, and a day that runs by
itself.

Read more: [Manual, Actions](Manual.md#5-actions). Try it: [Lesson 6](Tutorial.md#lesson-6-actions-one-command-many-things).

## More than one board

The **board link** sends commands over two wires to other boards, which carry them out as if they came from the
command station. Use an Action with steps to the board link output for almost everything. Use an own address for
a panel switch or a joystick.

Read more: [Manual, Board link](Manual.md#board-link-let-boards-work-together).
Try it: [Lesson 10](Tutorial.md#lesson-10-two-boards-the-board-link).

## Sound, light and motion

| What | Output |
|---|---|
| Lamp, relay | **Single steady** |
| Warning light | **Single flashing** or **Double flashing** |
| Light effects (swing light, fireplace, TL tube, welder, beacons, …) | **Light effect**, IO-Core Basic |
| Dimmer, motor speed, LED strip colours | **PWM**, with a fade time; **H-bridge pair** for a motor |
| Sound (DFPlayer) | **Sound effect** |

## Board settings and limits

The board settings cover the wait time per step, action interlocking, the blink rate of block signals, D0 and D1 as
normal pins, teaching the DCC addresses with the CONFIG button, and an address offset for Roco and Z21. A board has
16 outputs, 16 inputs and up to 16 steps per action.

Read more: [Manual, Board settings](Manual.md#board-settings) and [Limits](Manual.md#7-limits).

## Where next

- [Tutorial](Tutorial.md): learn it step by step.
- [Examples](examples.md): 23 recipes and ready-made files (**File → Open example…**).
- [Manual](Manual.md): the full reference.
- [Board guide](Board.md): where the wires go.
