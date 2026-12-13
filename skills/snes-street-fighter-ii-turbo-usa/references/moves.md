# Street Fighter II Turbo: the other fighters' moves

Two kinds of thing are here, kept apart. **Tested** is what was tried in
the running game, in the practice room against a standing Ken, on
`snes9x_libretro`. Everything after it is a summary, in this skill's own
words, of what a player's guide to the console Street Fighter II games
says about Turbo: only the inputs and the facts that help in a fight, as
RetroPad buttons. None of that was checked, except the lines marked
tested. Treat an untested input as a lead, confirm it in the practice
room the first time you rely on it (state `12` at `503` means a special
move came out, `10` a plain attack), and move it up to Tested once it
holds. Ryu's own moves are in [SKILL.md](../SKILL.md#controls).

## Tested

These came out (state `12`) and hit, for a fighter on the left:

| Fighter | Move | Input | Damage |
| ------- | ---- | ----- | ------ |
| Guile | Sonic Boom | `press 1 down+left 60; press 1 right 2; press 1 right+l 4` | 20; a projectile |
| Guile | Flash Kick | `press 1 down 60; press 1 up 2; press 1 up+r 4`, close | 41 |
| Balrog | Dash Punch | `press 1 down+left 60; press 1 right 2; press 1 right+l 4` | 30 |
| Balrog | Dash Uppercut | the same with `r` | 30 |
| Balrog | Turn Punch | `press 1 y+x+l 90`, then let go | 26 |
| Vega | Rolling Claw | `press 1 down+left 90; press 1 right 2; press 1 right+l 4` | 50 |
| Vega | Claw Dive | `press 1 down 90; press 1 up 2; press 1 up+r 4; until 503 == 12; run 40; until 708:707 - 508:507 <= 60; press 1 l 4` | 30 |
| Vega | Air Suplex | the same, ending `until 708:707 - 508:507 <= 24; press 1 right+l 4` | 37, and a throw (state `20`) |
| M. Bison | Psycho Crusher | `press 1 down+left 90; press 1 right 2; press 1 right+l 4` | 33; carries him to the far wall |
| M. Bison | Scissor Kick | the same with `r` | 54 |
| M. Bison | Head Stomp | `INPUT set 1 down 1`, `run 90`, `INPUT release`, `INPUT set 1 up 1`, `run 1; press 1 r 4`, `INPUT release` | 22; he lands behind the opponent |
| Sagat | Tiger Shot | `press 1 down 4; press 1 down+right 4; press 1 right+l 4` | 23; a projectile |
| Sagat | Ground Tiger Shot | the same with `b` or `a` | 22 |
| Sagat | Tiger Uppercut | `press 1 right 4; press 1 down 4; press 1 down+right+l 4`, close | 44 |

- **Charge time.** 60 frames was enough for Guile and Balrog and not for
  Vega, who needed 90; M. Bison was only tried at 90.
- **Vega's leap** goes back to the wall behind him first (X about 90
  after 30 frames), then high across toward the opponent. The punch is
  pressed on the way: 60 pixels short for the claw, 24 for the suplex.
- **M. Bison's Head Stomp** did not come out of a list in five tries
  (charges of 90 to 200 frames, `r`, `a` and `b`): he jumped or kicked.
  A list lets go for a frame between two presses, and `INPUT` does not.
- **Sagat's Tiger Knee was not found.** It is in the game's skills menu
  and not in the guide. Tried, each with 4 frames a direction: `down`,
  `down+right`, `up+right` + `a` (a plain kick); the same through `right`
  with `r` (a jump); `down`, `down+right`, then `up+right` held by
  `INPUT` with `r` a frame later (a jump) or with it (a plain kick); and
  `down`, `down+right`, `right`, then `up+right` held with a kick a frame
  later, which threw a Ground Tiger Shot.
- The fighter numbers in the table below were all read on the player
  select.

## The guide

**The guide is not reliable on directions.** Checked against the game, two
of its three motions for Ryu were wrong: it gives the fireball as `down`,
`down+left` with a punch, which threw a plain punch, and the Dragon Punch
ending `down+left`. The motions that worked are quarter-circle forward
(`down`, `down+right`, `right`) and `right`, `down`, `down+right`. The
motions below are the usual ones for each move where the guide's own
looked mirrored or vague; its charge times and button choices are as it
gives them.

## Reading the inputs

- Written for a fighter facing right. Swap `left` and `right` when he
  faces left (`514` is `0`).
- Punches are `y`, `x`, `l` and kicks `b`, `a`, `r`, light to heavy. "Any
  punch" usually means the heavier button goes further or faster.
- **Charge** means hold the first direction for about two seconds, then
  press the second with the button. Holding counts while blocking,
  jumping or crouching, so `down+left` charges both kinds at once.
- **Mash** means press the button over and over.
- **Close** means touching the opponent. Most throws are `right` with `x`
  or `l` from there.
- As a `STEPS` motion, 3 frames a direction worked for Ryu:
  `press 1 down 3; press 1 down+right 3; press 1 right+y 3`.

## The fighters

The number is the fighter's value at `5d1` where it was read in the game.
Speed is how fast he walks and how high he jumps, going by the guide.

| Fighter | `5d1` | Speed | Who |
| ------- | ----- | ----- | --- |
| Ryu | `0` | fast | Japanese martial artist. Fireball, Dragon Punch, spinning kick. |
| E. Honda | `1` | slow | Japanese sumo wrestler. Flying headbutt and rapid slaps. |
| Blanka | `2` | medium | Brazilian beast-man. Rolling attacks and an electric shield. |
| Guile | `3` | medium | American soldier. Charge moves only: Sonic Boom and a flip kick. |
| Ken | `4` | fast | American martial artist. Ryu's moves. |
| Chun-Li | `5` | fastest | Chinese policewoman. Rapid kicks, wall jump. |
| Zangief | `6` | slow | Russian wrestler. Many throws, the spinning piledriver. |
| Dhalsim | `7` | slowish | Indian yoga master. Limbs stretch across the screen; fire, teleport. |
| Balrog | `10` | slow | American boxer. No kicks: all six buttons punch. Boss. |
| Vega | `11` | medium | Spanish cage fighter with a claw. Wall leaps. Boss. |
| Sagat | `9` | slow | Thai kickboxer. High and low fireballs, Tiger Uppercut. Boss. |
| M. Bison | `8` | medium | The final boss. Charge moves that cross the screen. |

## Special moves and throws

### Ryu and Ken

| Move | Input | Notes |
| ---- | ----- | ----- |
| Fireball | `down`, `down+right`, `right` + punch | Tested: SKILL.md. |
| Dragon Punch | `right`, `down`, `down+right` + punch | Tested: SKILL.md. Open to a throw on landing if it is blocked. |
| Spinning kick | `down`, `down+left`, `left` + kick | Tested with `b`: Ryu flew 69 pixels forward and did 29. Hurts through a block. |
| Throw | close, `right` + `x` or `l` | Tested with `x`: 41, taken off when the opponent lands. |
| Leg throw | close, `right` + `r` | |
| Uppercut | `down+l` | A normal move; the guide's anti-air. |

Ken's moves are Ryu's. The game's own skills menu ([options.md](options.md)) lists a fourth special for both, Air Hurricane Kick, which
the guide leaves out: presumably the spinning kick's motion during a
jump. That menu shows any fighter's special moves by name, so it is the
way to check the lists below.

### E. Honda

| Move | Input | Notes |
| ---- | ----- | ----- |
| Flying headbutt | charge `left`, `right` + punch | Open to a fireball from far off. |
| Vertical strike | charge `down`, `up` + kick | Best close. |
| Rapid slaps | mash `y` or `x`, then `l` | Does a lot even through a block. |
| Grip lock | close, `right` + `l`; mash for more | Kick buttons work too. |
| Butt stomp, belly flop | in a forward or back jump, `down+b`, `down+a` | |

### Blanka

| Move | Input | Notes |
| ---- | ----- | ----- |
| Electric shield | mash a punch | Stops anyone touching him; fireballs still hit. |
| Rolling attack | charge `left`, `right` + punch | |
| Vertical roll | charge `down`, `up` + kick | |
| Bite | close, `right` + `l`; mash for more | |
| Double hits | close, `right` + `x` or `right` + `a` | Two hits if not blocked. |

### Guile

The game's skills menu lists Sonic Boom and Flash Kick. Both tested
(Tested, above).

| Move | Input | Notes |
| ---- | ----- | ----- |
| Sonic Boom | charge `left`, `right` + punch | Tested. A projectile. |
| Flash Kick | charge `down`, `up` + kick | Tested. The guide calls it a flip kick. |
| Throw | close, `right` + `l` | |
| Sweep | `down+r` | Slow, but can be repeated. |
| Knee | `right` + `a` | |

### Chun-Li

| Move | Input | Notes |
| ---- | ----- | ----- |
| Lightning kicks | mash `b` or `a` | Cannot be started with `r`. Works crouching. |
| Spinning Bird Kick | charge `down`, `up` + kick | Heavier kick travels further. |
| Throw | close, `right` + `x` or `l` | |
| Head stomp | in the air, `down+a` | |
| Wall jump | jump into the wall, then press away from it | |
| Sweep | `down+r` | |

She has no fireball in this version.

### Zangief

| Move | Input | Notes |
| ---- | ----- | ----- |
| Spinning clothesline | all three punches | Passes through fireballs. Cannot move during it. |
| Spinning piledriver | close, a full circle on the D-Pad + punch | The throw that took 45 from Ryu in the game. |
| Body slam | close, `right` or `left` + `a` | |
| Slam | close, `right` or `left` + `x` | |
| Other throws | close, `down+l`, `down+x`, `right+l` | |
| Low kicks | `down` + any kick | |

### Dhalsim

| Move | Input | Notes |
| ---- | ----- | ----- |
| Yoga Fire | `down`, `down+right`, `right` + punch | A projectile. |
| Yoga Flame | `left`, `down+left`, `down`, `down+right`, `right` + punch | Short range, wide. |
| Teleport | the guide's motion is unclear | Punch or kick chooses where he reappears. |
| Throw | close, `right` + `x` or `l` | |
| Long punches and kicks | `right` + `l`, `right` + a kick | Reach most of the screen. |
| Slide | `down` + kick | Heavier kick slides further. |
| Drill | in the air, `down+l` | |

### Balrog

The game's skills menu lists Turn Punch, Dash Punch and Dash Uppercut.
All three tested.

| Move | Input | Notes |
| ---- | ----- | ----- |
| Dash Punch | charge `left`, `right` + punch | Tested. |
| Dash Uppercut | charge `left`, `right` + kick | Tested. The guide instead gives a leaping punch on charge `down`, `up` + punch, which the game's list does not have; not tried. |
| Turn Punch | hold all three punches, then let go | Tested at 90 frames held. The guide says longer is stronger. |
| Headbutt hold | close, `right` + `x` or `l`; mash for more | |

### Vega

The game's skills menu lists Rolling Claw, Claw Dive and Air Suplex.

| Move | Input | Notes |
| ---- | ----- | ----- |
| Rolling Claw | charge `left`, `right` + punch | Tested: 50, with a 90-frame charge. 60 frames gave a plain punch. |
| Claw Dive | charge `down`, `up` + kick, then punch in the air | Tested. |
| Air Suplex | the same leap, then `right` + punch beside the opponent | Tested. |
| Throw | close, `right` + `x` or `l` | |
| Slide | `down+r` | |
| Wall jump | as Chun-Li's | |

His claw falls off after enough hits taken or blocked, which shortens his
reach until the next round.

### Sagat

The game's skills menu lists Tiger Shot, Ground Tiger Shot, Tiger
Uppercut and Tiger Knee. He needs 4 frames a direction, not 3.

| Move | Input | Notes |
| ---- | ----- | ----- |
| Tiger Shot | `down`, `down+right`, `right` + punch | Tested. A projectile. The guide: crouch under it. |
| Ground Tiger Shot | `down`, `down+right`, `right` + kick | Tested with `b` and `a`. `r` gave a plain kick the once it was tried. The guide: jump it. |
| Tiger Uppercut | `right`, `down`, `down+right` + punch | Tested: 44, against Ryu's Dragon Punch at 20 to 36. |
| Tiger Knee | not found | See Tested. |
| Throw | close, `right` + `x` or `l` | |

### M. Bison

The game's skills menu lists Psycho Crusher, Scissor Kick and Head Stomp.

| Move | Input | Notes |
| ---- | ----- | ----- |
| Psycho Crusher | charge `left`, `right` + punch | Tested: 33. He ends at the far wall, behind the opponent. |
| Scissor Kick | charge `left`, `right` + kick | Tested: 54. |
| Head Stomp | charge `down`, `up` + kick | Tested, with `INPUT` holding the directions. |
| Throw | close, `right` + `x` or `l` | |
| Slide | `down+r` | |

## How the game works, by the guide

- **The ladder.** Twelve fights: the eight ordinary fighters, then Balrog,
  Vega, Sagat and M. Bison in that order, with three bonus stages between.
  The guide says the player's own fighter is among the twelve.
- **Blocking** is automatic while holding away, standing or crouching, not
  in the air. A blocked normal attack costs nothing; a blocked special
  costs a little (5 of 176 for a fireball, in the game). A throw goes
  through a block.
- **A downed opponent** can block or throw as he stands: don't wait beside
  him. This matches what Zangief did to Ryu in the game.
- **Dizzy.** A few heavy hits in a row leave a fighter helpless for up to
  five seconds. Mashing buttons and directions ends it sooner. The
  computer recovers fast.
- **The computer** answers most attacks with throws and special moves, and
  likes projectiles. Sagat repeats his Tiger Uppercut when interrupted.
- **Bonus stages.** Fast repeated attacks beat slow heavy ones, except
  against the falling barrels, where light attacks are too weak.
- **Options** on the title menu: buttons can be remapped for each player,
  the round timer set, and sounds played. Nothing is saved between
  sessions. The inputs here assume the default buttons.
