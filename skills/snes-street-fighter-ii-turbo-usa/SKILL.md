---
name: snes-street-fighter-ii-turbo-usa
description: Plays Street Fighter II Turbo (USA) on the Super Nintendo Entertainment System through RetroArch's MCP server. Use when GET_STATUS reports Street Fighter II Turbo (USA) or the user asks to play Street Fighter II Turbo.
license: MIT
compatibility: Requires RetroArch with the MCP server enabled, added to the client as "retroarch", and the Snes9x core, which hands over the console's work RAM from offset 0.
allowed-tools: mcp__retroarch__GET_STATUS mcp__retroarch__GET_MEMORY_MAP mcp__retroarch__READ_CORE_MEMORY mcp__retroarch__RUN_FRAMES mcp__retroarch__PRESS mcp__retroarch__INPUT mcp__retroarch__LIST_CORES mcp__retroarch__LIST_PLAYLISTS mcp__retroarch__GET_PLAYLIST mcp__retroarch__WATCH mcp__retroarch__RUN_UNTIL mcp__retroarch__STEPS mcp__retroarch__GET_FRAME mcp__retroarch__OPTION
metadata:
  game: "Street Fighter II Turbo (USA)"
  system: "Nintendo - Super Nintendo Entertainment System"
  cores: "snes9x_libretro"
  crc32: "A45CADD6"
---

# Street Fighter II Turbo

A one-on-one fighting game. Pick a fighter and beat each opponent two rounds
out of three, by emptying their health bar or having more health when the
timer runs out.

What was played: the boot to a fight, every button, a whole match as Ryu
against Zangief (won 2-0), a lost match and the continue screen, and
V.S. Battle as a practice room, and a V.S. match against a person
([references/versus.md](references/versus.md)). Only Ryu's moves were
measured; the special moves of Guile, Balrog, Vega, Sagat and M. Bison
were tried in the practice room. Of the one-player ladder, the first two
opponents were beaten and the third was not
([references/ladder.md](references/ladder.md)). The bonus stages were
not reached and no boss was fought. The moves not tried are kept as
untested leads in [references/moves.md](references/moves.md).

## Quick start

1. `GET_STATUS`, then read `1c8b`, 21 bytes: the text
   `Street Fighter2 Turbo` is this game (Confirm the game).
2. From a paused load, three `STEPS` lists reach the first fight as Ryu
   (Setup).
3. `WATCH` the line under Playing, once; again after loading content.
4. For a slower game, lower the Turbo stars on the title menu first
   (Speed and button codes). Fight in short lists that wait on the distance between the fighters,
   each with `stop`s on a drop in health and on the opponent jumping
   (Playing).
5. After a lost exchange, go back and try again (Going back).

## Confirm the game

Call `GET_STATUS`. Its reply should name `super_nes` and
`Street Fighter II Turbo (USA)`. If nothing is loaded, follow Setup first.

Then read `1c8b`, 21 bytes. It is
`53 74 72 65 65 74 20 46 69 67 68 74 65 72 32 20 54 75 72 62 6F`
from about 320 frames after loading: the cartridge's own title,
`Street Fighter2 Turbo`, which the game copies into RAM at boot and keeps
through the title, the menus, a fight and the continue screen. Before that
the bytes are `55`, as all of RAM is after a paused load.

- Memory matches: go on. If the name differs, the ROM is probably renamed:
  run the CRC check if you can, and tell the user what you found.
- Memory doesn't match: another game, or a hack of this one. Stop and tell
  the user what `GET_STATUS` reported.
- The read fails: run the CRC check. If it matches, go on to Setup to fix the
  core. Ask the user only if you can verify neither the memory nor the CRC.

**CRC check**, when you can read files: find the loaded file's path. The first
entry of `GET_PLAYLIST "content_history.lpl"` is the last game loaded: use it
when its file is named as `GET_STATUS` reported. Otherwise
`GET_PLAYLIST "Nintendo - Super Nintendo Entertainment System.lpl"` with
`search` set to that name finds it. If neither has it, skip the check. For a
`.zip#` path, read the file inside. A `.sfc` file has no header; a `.smc`
whose size leaves 512 over a multiple of 1024 has a 512-byte one to skip. The
CRC32 should be `metadata.crc32`. A mismatch means another dump, revision or
hack: go on, and tell the user that addresses may differ.

## Setup

This skill was written and played on `snes9x_libretro` only. That core
publishes no memory map: it hands over the console's 128K of work RAM in
space `core`, from `0`. Every address here is an offset into that RAM, and
the console's own address is the offset plus `$7E0000` (`530` is
`$7E0530`, the address cheat codes use).

- **Nothing loaded:** `LIST_CORES <content path>` lists the installed cores
  that can run the content. `LOAD_CONTENT` with `snes9x_libretro`, and
  `paused` on.
- **Check the memory:** `GET_MEMORY_MAP` must list one region in space
  `core`, from `0`, at least `2000` long. `snes9x2010_libretro` publishes
  the console's addresses instead (work RAM at `7e0000`, its first 8K also
  at `0`), so the offsets here should read the same there, but nothing was
  played on it. `bsnes_libretro` and `jgenesis_libretro` hand over no RAM
  at all: tell the user and suggest Snes9x.

From a paused load to the first fight, as Ryu on Turbo speed. Every menu
on the way takes Start, and Ryu is under the cursor, so one Start a second
gets there; the menus ignore the ones that come too soon. Three lists,
because the whole is longer than one call's 540 frames:

1. `until 1c8b == 83; press 1 start 4; run 56; press 1 start 4; run 56; press 1 start 4; run 56`
   (about 500 frames: the logos).
2. `press 1 start 4; run 56; press 1 start 4; run 56; press 1 start 4; run 56; press 1 start 4; run 56; press 1 start 4; run 56; press 1 start 4; run 56; press 1 start 4; run 56; press 1 start 4; run 56; stop c5 == 4`,
   sent again until it answers `stopped`: twice, when it was tested. The
   Starts choose TURBO, then GAME START, then Ryu. `c5` turns `4` when the
   match is set.
3. `until c6 == 10`, sent again while it answers `waiting` (about 450
   frames). The fighters can move from the frame `c6` turns `10`.

To choose another fighter, give list 2 `stop c4 == 2` instead, which ends
it as the player select opens. Then `run 150`, move the cursor, and
`press 1 start 4; until c5 == 4`.

No byte was found that tells when a menu starts to take input. The title
menu was on screen for over a second before it did: a Start 200 frames
after `b3` turned `4` was lost and one 64 frames later was taken. On the
player select a Start after 100 frames was lost and one after 150 taken.

- **Title menu:** TURBO, NORMAL, OPTION; then GAME START, V.S. BATTLE. `up`
  and `down` move, `start` chooses.
- **Player select:** the cursor starts on Ryu. `left`, `right`, `up` and
  `down` move it, and `5d1` holds the fighter under it (Memory). `start`
  chooses.
- **Opponents:** Zangief first, five times out of five (four as Ryu, one
  as E. Honda), then Dhalsim, then Ryu, both times they were reached.
  Read `7d1` once `c5` is `4`; on the player select it holds a stale
  value. [references/ladder.md](references/ladder.md) has what beat each.
- **After a match** nothing needs pressing. Won: the win quote, then the
  next opponent, and `c6` turns `10` again about 1000 frames after the
  knockout. Lost: the continue screen (`c5` is `8`); `press 1 start 4`
  there returns to the player select (`c5` is `12`), where Start picks a
  fighter again.

**A practice room.** V.S. Battle gives a second fighter who stands still
unless player 2's pad is pressed, which is the place to measure a move.
From the title menu: `press 1 start 4; run 60; press 1 down 4; run 20;
press 1 start 4; run 200; press 1 start 4; run 30; press 2 start 4; run 120;
press 1 start 6; until c6 == 10`, from a title menu that has been up a few
seconds. The Starts choose TURBO, V.S. BATTLE, player 1's fighter and
player 2's, and the last one leaves the handicap and stage screen with
what it shows: Ryu against Ken on Ryu's stage. That screen takes Start
once `1885` is `2`, about 30 frames after it opens; one sent sooner was
lost. Choosing fighters and a stage there, and playing a person, are in
[references/versus.md](references/versus.md).

## Controls

| Action | RetroPad | Notes |
| ------ | -------- | ----- |
| Walk | `left`, `right` | About 1.5 pixels a frame. |
| Block | hold away from the opponent | Standing; state `8` while a hit is blocked. A blocked fireball cost 5 health, not 25. |
| Crouch | `down` | |
| Jump | `up`, `up+left`, `up+right` | About 44 frames from press to landing; a forward jump covers 77 pixels. |
| Light punch | `y` | |
| Medium punch | `x` | |
| Heavy punch | `l` | |
| Light kick | `b` | |
| Medium kick | `a` | |
| Heavy kick | `r` | |
| Sweep | `down+r` | Knocks down. |
| Menus | `start` chooses | |

"Away" and "toward" depend on which side the fighter is on: read the
facing byte, or compare the two X values. All of the lists below are
written for a fighter facing right; swap `left` and `right` in them when
he faces left.

Ryu's moves, standing next to Ken on Turbo speed. Frames are from the
press to state `0` again. Damage varies by a few points between hits, and
shrinks when the victim is nearly out of health.

| Move | Input | Frames | Damage |
| ---- | ----- | ------ | ------ |
| Light punch | `y` | 21 | 5 |
| Medium punch | `x` | 30 | 24 |
| Heavy punch | `l` | 39 | 31 |
| Light kick | `b` | 24 | 13 |
| Medium kick | `a` | 27 | 24 |
| Heavy kick | `r` | 47 | 38 |
| Sweep | `down+r` | about 40 | 28 to 30, and a knockdown. Hits at 58 pixels or less, misses at 70. |
| Fireball | `press 1 down 3; press 1 down+right 3; press 1 right+y 3` | 48 | 22; 5 blocked. Crosses the screen. |
| Dragon Punch | `press 1 right 2; press 1 down 2; press 1 down+right+l 3` | about 60 | 20 to 36. Hits a jumping opponent. |
| Spinning kick | `press 1 down 3; press 1 down+left 3; press 1 left+b 3` | about 85 | 29. Carries Ryu 69 pixels forward. |
| Throw | touching the opponent, `press 1 right+x 4` | about 90 | 41, taken off when the opponent lands. |

**Other fighters.** Guile and the four bosses were each chosen in the
practice room and their special moves tried against a standing Ken.
These came out (state `12`) and hit:

| Fighter | Move | Input | Damage |
| ------- | ---- | ----- | ------ |
| Guile | Sonic Boom | `press 1 down+left 60; press 1 right 2; press 1 right+l 4` | 20; a projectile |
| Guile | Flash Kick | `press 1 down 60; press 1 up 2; press 1 up+r 4`, close | 41 |
| Balrog | Dash Punch | `press 1 down+left 60; press 1 right 2; press 1 right+l 4` | 30 |
| Balrog | Dash Uppercut | the same with `r` | 30 |
| Balrog | Turn Punch | `press 1 y+x+l 90`, then let go | 26 |
| Vega | Rolling Claw | `press 1 down+left 90; press 1 right 2; press 1 right+l 4` | 50 |
| M. Bison | Psycho Crusher | `press 1 down+left 90; press 1 right 2; press 1 right+l 4` | 33; carries him to the far wall |
| M. Bison | Scissor Kick | the same with `r` | 54 |
| Sagat | Tiger Shot | `press 1 down 4; press 1 down+right 4; press 1 right+l 4` | 23; a projectile |
| Sagat | Ground Tiger Shot | the same with `b` or `a` | 22 |
| Sagat | Tiger Uppercut | `press 1 right 4; press 1 down 4; press 1 down+right+l 4`, close | 44 |

- **A charge move** is the charge direction held, then the other
  direction for 2 frames before the button joins it. With the button on
  the first frame of the new direction, Guile threw a plain punch.
  Charging `down+left` charges without walking away. 60 frames was enough
  for Guile and Balrog and not for Vega, who needed 90; M. Bison was only
  tried at 90.
- **Sagat needs 4 frames a direction.** The 3-frame motions that work for
  Ryu gave him plain attacks twice.
- What did not come out is in [references/moves.md](references/moves.md):
  Sagat's Tiger Knee, M. Bison's Head Stomp, and the punch that ends
  Vega's Claw Dive.

The other fighters' special moves and throws, and how blocking,
dizziness and the ladder of opponents work, are in
[references/moves.md](references/moves.md). They come from a player's
guide and were not tested: confirm an input in the practice room the
first time you rely on it. Ken's moves are Ryu's.

## Speed and button codes

**Speed.** On the title menu, with the cursor on TURBO, `left` and `right`
change the stars beside it, from none to four; `1c88` holds twice the
count. Everything measured in this skill is at the three stars the game
starts with. With no stars the game is slower, which leaves more frames
to react in: Ryu's fireball took 82 frames rather than 48, a jump 56
rather than 44, and he walked about 1.2 pixels a frame rather than 1.5.
The 3-frame motions still worked. To play that way, after Setup's first
list send `run 300; press 1 start 4; run 90`, which opens the menu (the
stars don't change before it is open), then `press 1 left 4; run 20`
until `1c88` is `0`, then Setup's second list. The menu was opened about
950 frames after loading when this was tested.

**Difficulty.** OPTION on the title menu (`down` twice, then `start`)
opens on DIFFICULTY, eight stars from EASY to HARD, four to start with.
`left` and `right` change it, and `1c6f` holds the stars less one: `3` to
start with, `0` the easiest. `left` from one star wraps round to eight,
the hardest, so read the byte. `start` leaves for the title screen, and
the setting holds into the fight. On the easiest the first two opponents
fell to one list (Playing); the third did not get much easier.

The game's three button codes are each the same six presses, `down`, `r`,
`up`, `l`, `y`, `b`, at a different moment. All three were entered and
confirmed by the byte they set.

- **Mega Turbo**, on player 2's pad as the Street Fighter II logo comes
  in, about 660 frames after loading with nothing pressed:
  `press 2 down 4; press 2 r 4; press 2 up 4; press 2 l 4; press 2 y 4; press 2 b 4`.
  `1c87` turns `32`, and the stars then go up to eight. The same presses
  40 and 100 frames earlier, on the black screen after the Capcom logo,
  did nothing: the game was not reading the pad yet.
- **No Special Moves**, the same list on player 1's pad while the Capcom
  logo is up, 400 frames after loading. `1c83` turns `32`, and in the
  fight Ryu's fireball motion threw a plain punch (state `10`). Whether
  the computer loses its special moves too was not checked. Keep clear of
  this window when booting: the boot lists press only Start.
- **Skills menu**, in V.S. Battle on the stage select, on player 2's pad:
  `run 40; press 2 down 6; run 4; press 2 r 6; run 4; press 2 up 6; run 4; press 2 l 6; run 4; press 2 y 6; run 4; press 2 b 6`.
  `1f3d` turns `10` and each fighter's special moves are listed by name
  with ON beside them. Player 2's `start` goes back to the handicap
  screen; player 1's does nothing there. Each player's `up` and `down` choose a move and `y`
  or `b` turns it off or on. Pressed 4 frames each with no wait, as soon
  as the screen opened, the code did not take. The menu is also the
  game's own list of a fighter's special moves: for Ryu and Ken it shows
  Fireball, Dragon Punch, Hurricane Kick and Air Hurricane Kick.

## Memory

Read these with `READ_CORE_MEMORY`. Addresses are offsets into the work RAM
that Snes9x hands over in space `core`; add `$7E0000` for the console's
address. Two-byte values have the low byte first: watch X as `508:507`.

Player 2, or the computer's fighter, has the same bytes `200` higher:
`730` is his health, `708:707` his X.

| Address | Bytes | Meaning |
| ------- | ----- | ------- |
| `0x1C8B` | 21 | `Street Fighter2 Turbo`, the signature. |
| `0x00C4` | 1 | `0` on the title screen and its menus, `2` from the player select on. |
| `0x00C5` | 1 | `0` player select, `4` in a match, `8` continue screen, `12` player select after continuing. |
| `0x00C6` | 1 | Stage of a match: `4` the VS screen, `6` and `8` the stage and "ROUND n", `10` the fighters can move (it stays `10` through the knockout), `12` the round's tally, `18` the win quote, `0` between, and `16` for a moment between rounds. |
| `0x00B3` | 1 | `4` while the title screen is up, `0` after. |
| `0x1C88` | 1 | Turbo speed, two for each star on the title menu: `6` is the three stars it starts with, `0` none, `16` eight. |
| `0x1C6F` | 1 | Difficulty, the Option screen's stars less one: `3` to start with, `0` easiest, `7` hardest. |
| `0x1C87` | 1 | `32` once the Mega Turbo code is in, `0` before. |
| `0x1C83` | 1 | `32` once the No Special Moves code is in, `0` before. |
| `0x1F3D` | 1 | `10` once the V.S. Battle skills menu is open. |
| `0x18F3` | 1 | Round timer, as two decimal digits: `0x99` is 99. On Turbo it drops one about every 36 frames. |
| `0x0503` | 1 | Player 1's state: `0` standing or walking, `2` crouching, `4` jumping, `8` blocking, `10` a normal attack, `12` a special move, `14` hit and reeling, `16` win pose, `18` lost on time, `20` thrown or knocked down. |
| `0x0506` | 1 | X, fraction of a pixel. |
| `0x0507` | 2 | X in the stage. Player 1 starts at 205, player 2 at 307. The walls seen were 55 and 457. |
| `0x050A` | 2 | Y: 192 on the ground, less in the air (133 ten frames into a jump). |
| `0x0514` | 1 | Facing: `0x40` right, `0` left. |
| `0x0530` | 1 | Health: 176 full, and `255` once knocked out. |
| `0x058D` | 1 | Dizzy time left: 210 as the fighter turns dizzy, counting down to `0`. |
| `0x058E` | 1 | Dizzy meter. A heavy punch added 15, and it emptied 63 frames after the hit. A second heavy punch inside that time made Ken dizzy. |
| `0x059C` | 1 | `255` while held in a throw, from the frame the grab connects to the frame the fighter is let go (34 frames in Ryu's and Ken's throws); `0` otherwise. The thrower's own reads `1` for a moment. |
| `0x05B3` | 1 | `1` while dizzy, `0` otherwise. Ken stood dizzy for about 195 frames with nothing pressed, in state `14`. |
| `0x0950` | 1 | `1` while player 2's or the computer's fireball is out, `0` otherwise. Player 1's own is somewhere else, not found. |
| `0x0957` | 2 | That fireball's X. It appears about 46 pixels in front of the thrower and moved about 2 pixels a frame. Stale when `950` is `0`. |
| `0x05D0` | 1 | Rounds won in this match. Counted about 240 frames after the knockout, when `c6` turns `12`. |
| `0x05D1` | 1 | The fighter: `0` Ryu, `1` E. Honda, `2` Blanka, `3` Guile, `4` Ken, `5` Chun-Li, `6` Zangief, `7` Dhalsim, `8` M. Bison, `9` Sagat, `10` Balrog, `11` Vega. On the player select it follows the cursor. |

All twelve can be chosen on the player select, the four bosses too, and
the stage numbers in [references/versus.md](references/versus.md) are
the same twelve. The grab and dizzy bytes were found on player 2 in
the practice room (`79c`, `78d`, `78e`, `7b3`) and the grab byte on both
players. Cheat codes for this game name more bytes, not tested here:
`18F8` (which opponent comes next) and `517` (a faster "hyper" mode).

## Playing

Once, and again after loading content:

`WATCH "hp1 530 hp2 730 x1 508:507 x2 708:707 y1 50b:50a y2 70b:70a st 503 st2 703 c6 c6 w1 5d0 w2 7d0 timer 18f3"`

Every reply then carries both fighters' health, position and state.
Watched values are decimal: full health is 176 and a knockout 255.

The computer's moves change from one try to the next, so no list replays a
round. Play in short lists that wait on what the game reports, with stops,
and choose the next list from the reply. The distance between the fighters
is a condition: `708:707 - 508:507` while player 1 is on the left.

**Stops for every list.** Set the first to the health in the last reply
less 4:

`stop 530 < <hp1 - 4>; stop 730 > 176; stop becomes 703 == 4; stop becomes 59c == 255`

The first ends the list when the fighter is hurt, the second when the
opponent is knocked out, the third when the opponent leaves the ground,
and the fourth when the fighter is grabbed (Pitfalls).

**A dizzy opponent** (`7b3` is `1`) stands open for about three seconds:
walk in and use the heaviest move. Two heavy punches 47 frames apart made
Ken dizzy: `press 1 l 6; run 26; press 1 right 15; press 1 l 6`, from
33 pixels away.

**Sweep and step back.** Waits for the opponent to walk into range, sweeps
him, and walks away while he is down:

`checkpoint; until 503 == 0; until 708:707 - 508:507 <= 58; press 1 down+r 4; run 3; until 503 != 10; press 1 left 40; <stops>`

Forty frames of walking left the fighters about 155 pixels apart, far
enough for a fireball. Sweeping twice without stepping back is how Ryu got
grabbed.

**Fireball first**, from 140 pixels or more: the same list with
`press 1 down 3; press 1 down+right 3; press 1 right+y 3; until 503 == 0;`
after the `checkpoint`. Only one fireball is out at a time. At about 105
pixels Zangief jumped over one and hit Ryu while he was still recovering:
at that range leave the fireball out. A fireball finishes an opponent
with 5 health or less even if he blocks.

**Anti-air**, when a list stopped on the opponent jumping (`st2` is 4):

`checkpoint; until 503 == 0; until 708:707 - 508:507 <= 75; press 1 right 2; press 1 down 2; press 1 down+right+l 3; run 20; until 503 == 0; stop 530 < <hp1 - 4>; stop 730 > 176`

At 75 the Dragon Punch met Zangief in the air four times out of four, for
20 to 36. Once more he was already landing when Ryu came free of a
fireball, and blocked it. At 50 it hit him as he landed instead, and he
threw Ryu on the way down.

**Jump in and sweep**, from 80 to 105 pixels, which is where a round
starts:

`press 1 up+right 6; run 22; press 1 r 8; until 50a == 192; press 1 down+r 4; run 3; until 503 != 10; run 30`

The heavy kick lands on the way down and the sweep as Ryu touches the
floor, for about 63 together and a knockdown; the `run 30` lets the
opponent get up. Four of these fit one call, and one call of four won a
round against Zangief and against Dhalsim without Ryu being touched.
From 125 to 155 pixels put `press 1 up+right 6; run 38;` first, a jump
with no kick. It does not work on the computer's Ryu, who jumps to meet
it ([references/ladder.md](references/ladder.md)).

**Between rounds and matches**, press nothing:
`until c6 == 10`, sent again while it answers `waiting`. Read `w1` and
`w2` for the score, and `7d1` for a new opponent.

Against Zangief these lists won a match 2-0. Nearly all the damage Ryu
took was from being grabbed (Pitfalls).

## Pitfalls

- **Being grabbed reads as standing.** While Zangief held Ryu for a throw,
  `st` stayed 0, health had not dropped yet, and no input did anything, so
  a list ran through all its steps in a few frames. The signs were `st2`
  at 10 with the fighters under 30 pixels apart, and `y1` at 191 rather
  than 192; about 100 frames later `st` was 20 and 45 health was gone.
  `59c` is the byte that tells: `255` from the frame the grab connects.
  The stop on it comes too late to escape: go back (Going back) and step
  away instead of standing beside him.
- **`until 503 == 0` after a sweep waits too long.** With `down` held the
  state goes back to 2, not 0: wait on `503 != 10`.
- **A stop on a knockout** is `730 > 176`, not `730 == 0`: health goes
  from 1 to 255.
- **The lists face right.** After the fighters swap sides, `left` and
  `right` swap in every motion, the distance is `508:507 - 708:707`, and
  holding the old "toward" direction now blocks. Ryu's fireball came out
  with `down`, `down+left`, `left+y` when he faced left.
- **A two-byte difference** takes `high:low` on both sides, as in the
  lists. One byte of X wraps at 256, and the stage is wider.
- **A press straight after a press** lets go for a frame first. The motions
  above were timed with that gap in them.
- **The menus drop early Starts** (Setup).
- **Damage is not fixed.** Medium punch did 22 once and 24 once from the
  same spot.

### STEPS and WATCH

- A `STEPS` or `RUN_UNTIL` request runs 540 frames at most (450 at 50fps).
  A list whose `run` and `press` frames add up to more is refused. One that
  runs out inside an `until` answers `waiting` and the step it was on: send
  the list again from that step. A queued list (`queue: on`) has no such
  limit, only each step.
- A `STEPS` call takes 32 steps and 4 `stop`s at most. Each stop is checked
  after every frame, wherever it sits in the list, and ends the whole call.
  One already true ends it at once: write `stop becomes <condition>` to wait
  for it to start holding.
- Put a `checkpoint` step first. Placed after an `until`, it may never run
  when a stop fires during the `until`, and `STATE rollback` then goes to an
  older checkpoint.
- `WATCH` takes 16 labels at most. Watched values come back in decimal.

### Going back

- With rewind on (`OPTION show rewind`), go back after a death or a misstep
  with `STATE rewind <seconds>`: the seconds the call ran, rounded up, plus
  one. Don't turn rewind on; it is the user's setting.
- With rewind off, start risky lists with a `checkpoint` step, and
  `STATE rollback` to it.

## Ask first

Save and load only the AI Agent save slots, 990-999, and never touch any
other slot.

Ask before calling `RESET`, `CLOSE_CONTENT`, or `WRITE_CORE_MEMORY`, and
before `LOAD_CONTENT` while a game runs. These can lose the user's progress.

Ask before any `OPTION set`. The options are the user's settings:
`recording` and `streaming` send the session out, and `cheevos_hardcore`
shuts every tool out until the user turns it off.
