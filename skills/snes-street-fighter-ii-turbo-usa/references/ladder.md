# The one-player ladder

Played as Ryu on `snes9x_libretro`, Turbo at three stars, twice: once at
the difficulty the game starts with (four stars) and once at the easiest
(one star, `1c6f` at `0`). Only the first three opponents were reached.
Everything under "Tested" was played; the rest of the ladder is at the
end, not played.

The lists are the ones in `SKILL.md` under Playing, written for Ryu on
the left.

## Tested

### Order

Zangief, then Dhalsim, then Ryu, both times. `7d1` holds the opponent
from the VS screen on (`c6` is `4`). Whether another fighter meets them
in the same order was not checked.

### Between rounds and matches

Nothing needs pressing. After a knockout `c6` stays `10` for about 240
frames, then goes `12`, `16` for a moment, `6`, `8`, and `10` again as
the next round starts: about 900 frames from the knockout. After the match's last
round it goes `12`, `18` (the win quote), `2`, `4` (the VS screen), `6`,
`8`, `10`: about 1700 frames. Wait with `until c6 != 10; until c6 == 10`,
sent again while it answers `waiting`.

Do not put a stop on health in the same list as that wait. The health
bytes are cleared between rounds, so `stop 530 < 150` fires in the middle
of it, and `stop 730 > 176` is true from the knockout until the next
round.

### 1. Zangief

Slow, no fireball, and dangerous only up close: nearly all the damage he
did was from grabs.

- Easiest: four jump-in-and-sweeps in one call took him from 176 to 22
  with Ryu untouched, and a fifth finished it. The second round took six,
  for 13 health lost. 2-0.
- Four stars: "sweep and step back" with a fireball when he was 140 or
  more away, and a Dragon Punch when he jumped, won 2-0.
- Never stand next to him. Two sweeps in a row without stepping back got
  Ryu grabbed for 45.

### 2. Dhalsim

Stays far away and hits from there with stretched arms and legs. Waiting
for him to walk into sweep range wasted the clock: he never came.

- Walking in cost 42 health to one of his long punches.
- He jumped as the round began, but not toward Ryu: the anti-air list
  waited 523 frames for him to come within 75 pixels and he never did.
- Jump in and sweep is the answer. Four stars: four in a row took him
  from 143 to 0 in a round that had been going nowhere, and the second
  round was three in one call (176 to 14), a hit taken, and a Dragon Punch
  as he jumped in. 2-0. Easiest: one call of four won the first round
  with Ryu untouched; 2-0.

### 3. Ryu

Not beaten at either difficulty. One round was won at four stars and
none at one star.

- He throws fireballs from range and backs away, so a jump from the
  round's starting distance often lands short, the sweep misses, and he
  hits Ryu as he recovers.
- He jumps to meet a jump-in and wins the exchange in the air (21 to 44
  a time).
- Trading fireballs lost: his came out while Ryu was still recovering
  from his own.
- What worked: the Dragon Punch when he jumped in (the anti-air list),
  twice out of three, and the double jump from about 143 pixels with a
  kick and sweep, once cleanly and once as a trade.
- His fireball can be seen: `950` turns `1` and `958:957` is its X. A
  list that walks or waits can carry `stop becomes 950 != 0`, and the
  next can block (hold `left`) or jump it. This was found late and not
  turned into a list that wins.

A fight with him is one exchange a call, because a list cannot choose
between blocking, jumping and the Dragon Punch on its own. Budget for
that: his rounds took five to ten times the calls of Zangief's.

## Not played

Opponents four to eight, the bonus stages and the four bosses. The guide
has them as: the eight ordinary fighters, then Balrog, Vega, Sagat and
M. Bison in that order, with three bonus stages between.
[moves.md](moves.md) has what the guide says about each fighter.
