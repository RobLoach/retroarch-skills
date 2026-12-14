# Mario Bros.: the rest of the RAM map, not tested

These come from a published RAM map for this game, which the user supplied.
What was checked in the running game is in
[SKILL.md](../SKILL.md#memory) instead; what is left here was not, or did
not settle. Treat a value here as a lead, confirm it the first time you
rely on it, and move it to SKILL.md once it holds.

## Game state

| Address | Bytes | Meaning |
| ------- | ----- | ------- |
| `0x002B` | 1 | A fast timer that runs while the game comes out of a pause |
| `0x002D` | 1 | A slow timer. It read `00` in play and `05`, `02`, `00` early in the bonus phase |
| `0x00FA` | 2 | Music. Both read `00` in play; `FB` read `10` once, after the POW block |

## Entities

Each of the slots from `0x0300` to `0x047F` is `0x20` bytes. The offsets
tested are in SKILL.md; these are not:

| Offset | Meaning |
| ------ | ------- |
| `+03` | A fast timer for walking a pixel forward and for the platform under it |
| `+04` | Animation frame |
| `+05` | Which sprites are drawn and where |
| `+06` | First tile of the animation frame |
| `+07` | Sprite attributes and palette |
| `+0F` | Types not met: `30` Fighterfly, `80` Slipice |
| `+12` | Walk timer. It read `81` and `82` on an enemy leaving a pipe and `00` on one walking |
| `+19` | Pointer to the background tile under it, 2 bytes |

## Where the map and the game differed

- The map gives a fireball as type `B0`. The one met was `A0`.
- The map gives `+14` as the walk speed, `00` a third of a pixel a frame,
  `01` half and `02` one. A Sidestepper read `00` there while `+02` read
  `02`, and one stretch of 30 frames took it 15 pixels; `+02` fitted the
  speed each time it was measured.

## Bonus phase

| Address | Bytes | Meaning |
| ------- | ----- | ------- |
| `0x04B0` | 1 | `01` while one is starting. `02` and `00` are tested |
| `0x04B5` | 1 | Coins player 1 has collected in it. Player 2's, at `04B6`, is tested |

## Sound

| Address | Bytes | Meaning |
| ------- | ----- | ------- |
| `0x0682` | 1 | Note on the second square channel |
| `0x0686` | 1 | Note on the noise channel |
| `0x0691` | 1 | Longest note length on the first square channel |
