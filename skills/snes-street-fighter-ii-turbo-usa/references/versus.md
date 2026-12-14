# V.S. Battle

Two pads, one match. Everything here was tested on `snes9x_libretro`,
except where a line says otherwise. Offsets are as in `SKILL.md`.

## Getting to a match

From the title menu, as in Setup's practice room: Start on TURBO, `down`
and Start on V.S. BATTLE, then the player select with a cursor for each
pad.

- **Player select.** Player 1's cursor starts on Ryu and player 2's on
  Ken. Each pad's `left`, `right`, `up` and `down` move its own cursor
  and its `start` chooses. `5d1` and `7d1` follow the cursors.
  `press 1 right 4` twice from Ryu reached Blanka (`5d1` is `2`);
  `press 2 up 4`, then `right` twice, reached Blanka from Ken. Wait about
  150 frames after the screen opens before the first press.
- **Handicap and stage screen**, once both have chosen. It takes input
  once `1885` is `2`, about 30 frames after it opens. One
  `press 1 start 4` then starts the match with what the screen shows;
  `c6` turns `6` about 44 frames later. There is no second confirmation.

## Handicap and stage select

The screen opens with each pad changing its own fighter's attack level.

| Pad | Does |
| --- | ---- |
| `left`, `right` | Attack level, in stars; two, four and six were seen. `1c80` holds player 1's and `1c81` player 2's, as the stars less one: `3` is the four it starts with. |
| `select` | Switches player 1's pad between attack level and stage. Press it once, then choose the stage; press it again to go back. |
| `left`, `right`, `up`, `down`, after `select` | Move the stage cursor over two rows of six flags. `188e` holds the stage. |
| `start` | Starts the match. |

Before `select` is pressed, `up` and `down` do nothing, and `l`, `r`,
`x`, `a`, `y` and `b` do nothing either way. Player 2's `right` did
nothing to the stage while player 1 was choosing it; whether player 2's
`select` works the same was not checked.

The stage cursor starts on Ryu's stage whoever is fighting (it did for
Sagat and for Guile). The flags, and the value of `188e` on each, which
is that fighter's number at `5d1`:

| | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Top row | Japan, Ryu `0` | Japan, E. Honda `1` | Brazil, Blanka `2` | U.S.A., Guile `3` | U.S.A., Balrog `10` | Spain, Vega `11` |
| Bottom row | U.S.A., Ken `4` | China, Chun-Li `5` | U.S.S.R., Zangief `6` | India, Dhalsim `7` | Thailand, Sagat `9` | Thailand, M. Bison `8` |

The stage names were read off the screen for Ryu, E. Honda, Ken and
Sagat. The player select lays the twelve portraits out in the same two
rows, and there `5d1` read `3`, `10`, `11`, `8` and `9` on Guile, Balrog,
Vega, M. Bison and Sagat. `up` and `down`
switch rows and wrap. A stage is a background: the same lists played the
same on Ryu's stage and on Zangief's, with the floor at 192 on both.

The skills menu (the button code in [options.md](options.md)) is entered on this same
screen, on player 2's pad.

## Playing against a person

The person holds one pad and the lists drive the other. A match was
played this way, Ken on pad 2 against a person's Blanka on pad 1, and
lost 2-1. What it taught:

- **Queue every list** (`queue: on`). A call that is not queued pauses
  the game when it ends, and the person's fighter freezes with it.
- **Keep the queue fed.** The game pauses when the queue runs dry, and
  did so for one to seven seconds several times in that match. Send the
  next list as soon as one answers, before reading the reply closely.
- **A queued `until` that runs out ends the queue**, and the lists behind
  it are dropped. `until c6 == 10` sent during the intermission ran out
  after 540 frames and left the game frozen on "ROUND 1". Cover the
  intermission with `run` steps (`run 300; run 150`), then one
  `until c6 == 10`.
- **A queued list cannot react.** It plays what was written, so write
  short ones: an `until` on the distance, one move, and a retreat. The
  stops still end a list early; the reply to the next call says so
  (`previous`).
- **Write the lists for the pad and the side.** On pad 2, starting on the
  right and facing left, Ken's fireball is
  `press 2 down 4; press 2 down+left 4; press 2 left 2; press 2 left+y 4`
  and his Dragon Punch
  `press 2 left 4; press 2 down 4; press 2 down+left 2; press 2 down+left+l 4`.
  The match was played with shorter motions, which fail on some frames
  (`SKILL.md`, Controls). His
  health is `730`, the person's `530`, and the distance
  `708:707 - 508:507`.
- **Check the sides before every list.** A person jumps over more than
  the computer does. After a swap a queued motion comes out as a plain
  punch, and the old "away" walks into the opponent. Compare `x1` and
  `x2` in each reply and send the mirrored list when they have crossed.
- **Only memory is visible.** The person's inputs are not; their fighter's
  state byte (`503`) and position are, and `79c` says when they have
  grabbed the fighter the lists drive.
- Say which pad is whose before starting, and let the person press their
  own Start on the player select.
