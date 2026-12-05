# Sonic The Hedgehog: zone 3, Spring Yard

Spring Yard is the third zone in play order.
In memory it is zone `04` (`fe11`). On the
[level select](level-select.md) its acts are items 12 to 14.

## Tested

- Act 1 starts with Sonic at X 48, Y 957. Act 3 starts at X 48, Y 236,
  and its right boundary (`f72b:f72a`) is 11264. Nothing of the acts was
  played.
- The fight starts (`f7ab` `01`) at about X 11425 in Act 3.
- The boss is type `75`; its first record held 8 at `B+20`, the hits left.
  It was at `da80` when the arena was reached by flying in debug mode; a
  published cheat puts the hits at `da20`, so find it by type. The floor
  blocks it removes are type `76`. The fight itself was not played.

## From a published walkthrough

These tips were not checked in the game
except where a line says "tested". They give no positions, so each still
has to be found in memory before a list can use it.

- Act 1: take the sliding-block sections slowly; a block can crush. The
  rolling badnik is safe to hit only once it unrolls. Cross the spiked-ball
  pits by the still platform in the middle. At the end, the lower right
  corridor has a switch.
- Act 2: take the lower corridor past the slanted spiked balls. At the
  upright red springs, bouncing on the bottom one while holding right goes
  through a false wall to a life.
- Act 3: a shield lies in the first gap. Several false walls hide
  power-ups and a life. Cross the last drop by walking, not jumping, along
  the tops of the five moving block chains.
- Boss: he drops to spear out floor blocks. Hit him from the side as he
  comes down, never from below, before too much floor is gone.
