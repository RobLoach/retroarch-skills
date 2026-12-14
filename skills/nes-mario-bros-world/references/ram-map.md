# Mario Bros.: the rest of the RAM map, not tested

These come from a published RAM map for this game, which the user supplied.
None of it was checked in the running game: where an entry was checked, it
is in [SKILL.md](../SKILL.md#memory) instead. Treat a value here as a strong
lead, confirm it the first time you rely on it, and move it to SKILL.md once
it holds.

## Game state

| Address | Bytes | Meaning |
| ------- | ----- | ------- |
| `0x0019` | 1 | Pad 1's buttons, with jump counted only on the frame it is pressed |
| `0x0029` | 1 | Game chosen on the title: `00` 1 player A, `01` 1 player B, `02` 2 players A, `03` 2 players B |
| `0x003A` | 1 | `00` game A, `01` game B |
| `0x002A` | 1 | A fast timer |
| `0x002B` | 1 | A fast timer that runs while the game comes out of a pause |
| `0x002D` | 1 | A slow timer |
| `0x002E` | 1 | Slow timer until the next enemy comes out |
| `0x004C` | 1 | Player 2's lives |
| `0x0071` | 1 | How long the screen still shakes after the POW block |
| `0x0091` | 3 | High score |
| `0x0099` | 3 | Player 2's score |
| `0x00FA` | 2 | Music |

## Entities

Each of the slots from `0x0300` to `0x047F` is `0x20` bytes. `0x0320` is
Luigi. The offsets tested are in SKILL.md; these are not:

| Offset | Meaning |
| ------ | ------- |
| `+02` | The most the walk timer counts to |
| `+03` | A fast timer for walking a pixel forward and for the platform under it |
| `+04` | Animation frame |
| `+05` | Which sprites are drawn and where |
| `+06` | First tile of the animation frame |
| `+07` | Sprite attributes and palette |
| `+0F` | Type, beyond the two seen: `02` Luigi, `20` Sidestepper, `30` Fighterfly, `80` Slipice, `B0` fireball |
| `+10` | The entity's own buttons, jump counted once |
| `+12` | Walk timer |
| `+14` | Walk speed: `00` a third of a pixel a frame, `01` half, `02` one |
| `+19` | Pointer to the background tile under it, 2 bytes |

## Bonus phase

| Address | Bytes | Meaning |
| ------- | ----- | ------- |
| `0x04B0` | 1 | `00` no bonus phase, `01` one is starting, `02` one is running |
| `0x04B1` | 3 | Its timer: seconds, tenths, frames |
| `0x04B5` | 1 | Coins player 1 has collected in it |
| `0x04B6` | 1 | Coins player 2 has collected in it |

## Sound

| Address | Bytes | Meaning |
| ------- | ----- | ------- |
| `0x0682` | 1 | Note on the second square channel |
| `0x0686` | 1 | Note on the noise channel |
| `0x0691` | 1 | Longest note length on the first square channel |
