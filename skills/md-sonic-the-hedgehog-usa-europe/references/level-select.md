# Sonic The Hedgehog: level select and debug mode

Both are the game's own button codes, entered on the title screen, and
both were tested on `genesis_plus_gx_libretro`. Neither is a memory write.
The console's A, B and C buttons are the RetroPad's `y`, `b` and `a` there
and on `picodrive_libretro`, where the level select opened the same way.

On `blastem_libretro` the console's A, B and C are the RetroPad's `b`, `a`
and `r`, and `y` does nothing. Write `b` for `y` and `r` for `a` in
everything on this page: the level select opened there with `b` held. The
debug code was not tried on BlastEm or PicoDrive.

From a boot, wait for the title in a call of its own
(`until f601 == 4; run 200`) before the code: the title took about 195
frames to come up on PicoDrive and 328 on BlastEm, and a code joined to
the wait was cut off at 540 frames.

## Level select

Starts any act. On the title screen (`f601` `04`):

```
press 1 up 4; run 6; press 1 down 4; run 6; press 1 left 4; run 6; press 1 right 4; run 10
```

sets `ffe1` to `01`. Then `INPUT set 1 y 1`, `STEPS` with
`run 4; press 1 start 4; run 60`, and `INPUT release`: the menu shows, with
`f601` still `04`. Hold `y` with `INPUT`, not inside the list: a `press`
after a `press` lets go for a frame, and the fresh `y` picks the first
item. `ff83:ff82` is the item under the cursor, from 0, and
`press 1 down 2; run 10` (or `up`, which wraps from 0 to 20) moves it one:

| Item | Starts |
| ---- | ------ |
| 0-2 | Green Hill Acts 1-3 |
| 3-5 | Labyrinth Acts 1-3 |
| 6-8 | Marble Acts 1-3 |
| 9-11 | Star Light Acts 1-3 |
| 12-14 | Spring Yard Acts 1-3 |
| 15-17 | Scrap Brain Acts 1-3 |
| 18 | Final Zone |
| 19 | Special stage |
| 20 | Sound test |

Then `press 1 start 4; until f601 == 12; until fe1f == 1` starts the act,
with 3 lives and no rings. Items 3, 8, 9, 12, 14, 15, 18 and 19 were
started this way; the others were not.

## Debug mode

For scouting an act, not for playing it. A second button
code on the title screen, with the console's C (`a`) between the
directions, sets `ffe3` and `ffe0` to `01`:

```
press 1 up 4; run 6; press 1 a 4; run 6; press 1 down 4; run 6; press 1 a 4; run 6; press 1 left 4; run 6; press 1 a 4; run 6; press 1 right 4; run 10
```

Start the game, or an act from the level select, with `y` held by `INPUT`
until Sonic stands in the act: `fffb` is then `01`, and the score shows
hex numbers. In debug mode `b` no longer jumps: it switches Sonic to a
cursor that flies with the D-Pad through walls, 10 to 12 pixels a frame
(`fe08` is `01` meanwhile), and `b` again puts him down there. `a` and `y`
still jump, so write `a` for `b` in every list while `fffb` is `01`. With
`ffe0` set, `start` then `y` while paused goes back to the title screen.

One title screen takes one code. For both, enter the debug code, start,
pause and press `y` to return to the title, then enter the level select
code: the flags were still set back on the title screen. Flying to the end of
Marble Act 3 and Spring Yard Act 3 this way started each boss
(`f7ab` `01`) within 20 seconds.

### Placing objects, and finding monitors

As the cursor, `y` steps through a short list of the zone's objects (`fe07`
is the number of the one chosen) and `a` puts one down where the cursor
is. In Green Hill, 1 is a monitor and 5 is spikes. The monitor it places
has subtype `00` and was not seen to give anything, so this does not hand
out prizes; the spikes hurt like any others, which is how the shield and
the spike rule in SKILL.md were tested.

To list an act's monitors, fly right about 760 pixels at a time
(`press 1 right 300` with `stop d009:d008 >= <next>`), and after each
stretch read the type of every record (2 bytes each from `d800`, `d840`
and so on, 16 to a request). For each type `26`, read its X, Y (`B+8`, 6
bytes) and subtype (`B+29`). Objects load about 640 pixels ahead of the
camera whatever their height, so nothing between two stops is skipped, but
a busy stretch can fill more than the first 32 records.

To break one: fly to its X and about 35 pixels above its Y, `press 1 b 4`
to put Sonic down on top of it, then
`press 1 a 10; run 5; until d023 & 2 == 0`: he jumps and lands on it as a
ball.
