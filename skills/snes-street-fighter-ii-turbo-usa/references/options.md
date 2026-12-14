# Speed, difficulty and button codes

All tested on `snes9x_libretro`. Offsets are as in `SKILL.md`; "Setup"
and "Playing" are its sections.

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
