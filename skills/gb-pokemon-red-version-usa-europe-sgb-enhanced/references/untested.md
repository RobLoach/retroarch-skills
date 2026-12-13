# Pokémon Red: memory and menus not yet tested

Nothing here was checked in the running game. The addresses come from a
community memory map and the symbols of the
[pokered disassembly](https://github.com/pret/pokered); the menus follow
the game as it is known to play, but haven't been played through with
this skill. Where something was checked, [SKILL.md](../SKILL.md) has it
instead. Treat a value here as a strong lead: check it against
`GET_FRAME` the first time you rely on it, and move it to SKILL.md once
it holds.

## Memory

Addresses are system addresses, as in SKILL.md. Party slots are 44 bytes
(`0x2C`) apart from `0xD16B`, so a row given for slot 1 is the same offset
in each.

| Address | Bytes | Meaning |
| ------- | ----- | ------- |
| `0xD368`, `0xD369` | 1, 1 | Current map's height and width, in 2×2-tile blocks (twice that in tiles) |
| `0xD700` | 1 | `00` walking, `01` biking, `02` surfing. The 16 frames per tile are for walking |
| `0xCC28` | 1 | Index of the last item in the current menu |
| `0xCC36` | 1 | Scroll offset in the bag, PC and shop lists: the item under the cursor is `0xCC26` plus this |
| `0xD16F` | 1 | Party slot 1 status (`+0x04` in each slot): bits 0-2 sleep turns, bit 3 poison, bit 4 burn, bit 5 freeze, bit 6 paralysis. `00` is healthy |
| `0xD170` | 2 | Party slot 1 types (`+0x05`, `+0x06`) |
| `0xD18F` | 8 | Party slot 1 stats (`+0x24`), 2 bytes each, big-endian: Attack, Defense, Speed, Special |
| `0xD356` | 1 | Badges, one bit each from bit 0 (Boulder) to bit 7 (Earth) |
| `0xD2F7`, `0xD30A` | 19, 19 | Pokédex owned and seen, one bit per Pokédex number from bit 0 of the first byte |
| `0xD0DB` | 1 | Repel steps left |
| `0xD53A` | 1 | Number of items in the PC |
| `0xDA80` | 1 | Number of Pokémon in the current box |
| `0xC204` + `0x10` × n | 2 | Sprite n's Y, X on the grid plus 4 (`0xC204` - 4 = player Y). Sprite 0 is the player; use it to find NPCs on the map |
| `0xD05A` | 1 | Battle type: `00` normal, `01` Old Man's catching demo, `02` Safari Zone (no FIGHT) |
| `0xCC2F` | 1 | Party index (0-5) of your Pokémon in battle: read that slot's HP rather than `0xD015` |
| `0xD018` | 1 | Your Pokémon in battle: status, same bits as the party's |
| `0xD022` | 1 | Your Pokémon in battle: level |
| `0xD023` | 2 | Your Pokémon in battle: max HP, big-endian |
| `0xD02D` | 4 | Your Pokémon in battle: PP |
| `0xCD1A` | 6 | Your Pokémon in battle: stat stages: Attack, Defense, Speed, Special, Accuracy, Evasion. `07` is neutral, `01` to `0D` the range |
| `0xCFF4` | 2 | Enemy max HP, big-endian |
| `0xCFE9` | 1 | Enemy status, same bits as the party's |
| `0xCFEA` | 2 | Enemy types |
| `0xCFED` | 4 | Enemy moves |
| `0xCFFE` | 4 | Enemy PP |
| `0xCD2E` | 6 | Enemy stat stages, as at `0xCD1A` |
| `0xD89C` | 1 | Enemy trainer's party size; species follow at `0xD89D`, `FF` after the last |
| `0xD8A4` | 44 each | Enemy trainer's party, laid out like yours (same offsets) |
| `0xD887` | 1 | Wild encounter rate on this map, `00` for none |
| `0xD888` | 2 each | Wild encounter table: level and species, 10 slots, commonest first |

## Menus and what comes next

Check each step with `GET_FRAME` the first time.

- **Battle menu.** FIGHT and PKMN are on the top row, ITEM and RUN below.
  From FIGHT, `right` is PKMN and `down` is ITEM; the `0xC4C1` row of
  SKILL.md's Memory table shows where the cursor is.
- **Catch.** Wild battles only. Weaken the enemy, ideally put it to sleep or
  paralyse it, then ITEM, move to a Poké Ball (`04`) in the list, and A. The
  item under the cursor is `0xCC26` plus `0xCC36`. Keep pressing A with
  `stop d057 == 0`; `b` declines the nickname. A new species also shows its
  Pokédex page. `0xD163` grows by one, or `0xDA80` when the party is full.
- **Switch.** PKMN opens the party list with `0xCC26` on the party slot.
  A, then A on SWITCH. The enemy then gets a free turn, and `0xCC2F` shows the
  new slot.
- **Heal with an item.** ITEM, the Potion, then the Pokémon in the party list.
  Uses the turn.
- **Pokémon Center.** Stand in front of the counter below the nurse, face up
  and press A: the counter is between you. A again for YES, then keep pressing
  A with `stop cfc4 == 0`. It heals the party and sets `0xD719`, where a loss
  returns you.
- **Mart.** Talk to the clerk across the counter: BUY, pick from the list,
  `up` and `down` set the quantity, A, then YES. Money at `0xD347` drops.
- **A loss.** When the whole party faints you lose half your money and wake
  at the last Pokémon Center you used (`0xD719`), healed. `0xD057` goes to
  `00` and `0xD35E` to that map.
- **Oak's Parcel**, the next step after the rival battle. North on Route 1 to
  Viridian City (`01`). The Viridian Mart (`2A`) clerk hands you Oak's Parcel
  (item `46`) instead of serving you. Take it back to Oak in Pallet Town for
  the Pokédex and Poké Balls; then Route 2 (`0D`) north is open, through
  Viridian Forest to Pewter City and Brock.
