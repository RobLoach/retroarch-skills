# Sonic The Hedgehog: zone 4, Labyrinth

Labyrinth is the fourth zone in play order.
In memory it is zone `01` (`fe11`). On the
[level select](level-select.md) its acts are items 3 to 5.

## Tested

- Act 1 starts with Sonic at X 96, Y 108, on dry land.
- `f64d` is `01`: the act has water. Its surface (`f647:f646`) read 184 to
  199 at the start, swaying.
- Walking right from the start, Sonic was underwater (`d023 & 0x40`) by
  X 498, Y 202, and slow: `xv` was 768 after 117 frames of running, about
  half what the same run reaches on land.
- Air (`fe15:fe14`) is 30 on land and fell by 1 a second underwater: 26
  after 180 frames. Drowning and the bubble vents were not tested.

## From a published walkthrough

These tips were not checked in the game
except where a line says "tested". They give no positions, so each still
has to be found in memory before a list can use it.

Underwater Sonic is slow (tested: about half speed) and loses a second of
air each second (tested). Air comes back at bubble vents on the floor.

- Act 1: switches open barriers. Jump off platforms that rise toward
  ceiling spikes. On the first conveyor, climb the right side to the wall
  switch. Wait for the water to rise before the last corridor of corks.
- Act 2: invincibility to the right of the first water slide. In the big
  chamber a switch hides under the middle ring monitor. After the lamppost
  the right path has invincibility. Duck under the raised badnik's shots.
- Act 3: from the left-sloping slide, jump to the second ledge for a
  switch, then right over the water. Between the second and third of four
  floor tridents a collapsing block drops to a shortcut. Five poles in the
  current give a hold against being swept into spikes. After the lamppost,
  cross three rising corks before the water crushes Sonic, climb fast, take
  the shield.
- Boss: no hits. Climb the shaft ahead of the rising water, waiting out
  the tridents and fireballs; a hit knocks Sonic back down. Reaching the
  top ends it, so a stop on the boss's hits is no use here.
