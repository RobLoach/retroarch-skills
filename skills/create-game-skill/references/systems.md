# Systems

What was found on each system so far, by the game skills and by tests
against the running cores: which cores publish what, how the bytes are
laid out, and what a ROM file carries.
Read your system's part before trusting a published RAM map, and add a
part for a new system. Cores change between versions, so check a line
with `GET_MEMORY_MAP` before relying on it.

## Reading the map

`GET_MEMORY_MAP` answers a line a region, tab separated: start, length,
select and disconnect in hexadecimal, then kind, access, order and space.

```
0	400	fffffc00	0	other	rw	little	
80004000	100	80000000	80000000	other	rw	little	OAM
0	10000	0	0	system	rw	little	core
```

The first two are FCEUmm's first piece of NES RAM and its sprite table;
the third is all Genesis Plus GX lists.

- `kind` is the core's own label, not a guide to what a region holds:
  FCEUmm calls the NES's work RAM `other`, and Nestopia calls it `system`.
- A core often lists one stretch of RAM as several regions (FCEUmm lists
  the NES's `0x0000`-`0x07FF` as two of `0x400`). A read runs on across
  them.
- An address at `0x80000000` or above with a named `space` is video
  memory, not something the console's CPU addresses.
- A range that starts where nothing is mapped fails the whole request
  (`no descriptor for address`), the other ranges with it. A RetroArch
  with [libretro/RetroArch#20252](https://github.com/libretro/RetroArch/pull/20252)
  answers the other ranges, and gives that one `-1` and the reason as
  its bytes.
- That RetroArch also names the region each range was read from
  (`region`, its start, and `space`), and adds `problem` to a region in
  the map whose own addresses an earlier one answers for (`hidden`) or
  nothing does (`malformed`). Both were
  found the hard way: a Snes9x map under test had a mirror of the low
  work RAM whose select left out the high bits, so `80000000` and
  `80010000` read work RAM while looking like video memory. On a map of
  that shape (RetroArch's own test builds one) a read of `80000000`
  says `region: 0` and the map says `hidden: 80000000 reads region 0`.
- It cuts `select` and `disconnect` to 32 bits (`fffe0000`); an older
  one prints all 64 (`fffffffffffe0000`).

## Nintendo Entertainment System (`nes`)

- Work RAM is `0x0000`-`0x07FF`. Cartridge RAM, where the game has it, is
  `0x6000`-`0x7FFF`.
- `fceumm_libretro` publishes both with an empty `space`, and video memory
  as `PPUREG` (`0x2000`), `NTARAM` (the tile map, `0x80002000`), `PALRAM`
  (`0x80003000`) and `OAM` (sprites, `0x80004000`).
- `nestopia_libretro` publishes the RAM, the ROM read-only from `0x8000`,
  and video memory under other names: `PPUCHR`, `PPUNTA` (`0x80002000`),
  `PPUPAL` (`0x80003F00`, not FCEUmm's `0x80003000`) and `PPUOAM`
  (`0x80004000`).
- The Super Mario Bros. skill found that `mesen_libretro` and
  `quicknes_libretro` publish the RAM too.
- FCEUmm's `NTARAM`, `PALRAM` and `OAM` start at addresses with bits
  outside their `select` (`80002000` under `80000000`), a map RetroArch
  cannot prepare. All three read correctly all the same, each answering
  with its own `region` and `space`: on the Mario Bros. title screen
  `80004000` gave the cursor's sprite. RetroArch lists no `problem` for
  them, since it marks only a region that misreads.
- A small early game may keep nothing constant in RAM but its own
  variables. Mario Bros. (World) has no text or code there, and FCEUmm
  maps no ROM, so its signature is three bytes of variables, checked
  against Super Mario Bros., with the CRC as the better proof.
- `jgenesis_libretro` is offered by `LIST_CORES` for NES content, but has
  no map and hands over no RAM: nothing can be read with it.
- After `LOAD_CONTENT` with `paused` on, RAM reads `FF` everywhere until a
  frame has run.
- A `.nes` file starts with a 16-byte iNES header, which differs between
  dumps of the same ROM. Skip it for the CRC.

## Nintendo Game Boy (`game_boy`)

- `gambatte_libretro` publishes work RAM at `0xC000`-`0xDFFF`, HRAM at
  `0xFF80`, cartridge RAM at `0xA000`, video RAM at `0x8000`, the sprite
  table at `0xFE00`, the I/O registers at `0xFF00`, and the ROM read-only
  at `0x0000`-`0x7FFF`, all with an empty `space`.
- The ROM being readable makes the cartridge header a ready signature: the
  title at `0x0134` (`POKEMON RED`) is there from the moment the game
  loads, before any frame has run.
- `mgba_libretro` publishes its map only after a frame has run:
  `RUN_FRAMES 10` before deciding it has none. It runs a Super Game Boy
  game in that mode, so `GET_FRAME` returns 256 by 224 with a border
  around the 160 by 144 screen; memory is the same.
- A `.gb` file has no header: the CRC is of the whole file.

## Super Nintendo Entertainment System (`super_nes`)

Tested in December 2026 with Super Mario All-Stars + Super Mario World
(USA) on each core `LIST_CORES` offered, and Kirby's Dream Land 3 (USA)
on Snes9x. Snes9x was tested twice, the second time built from its source
that day, with the same results. A third build, with
[libretro/snes9x#318](https://github.com/libretro/snes9x/pull/318), was
tested with those two and Street Fighter II Turbo, Chrono Trigger, Donkey
Kong Country and Kirby Super Star (all USA).

- Work RAM is 128K, at `$7E0000`-`$7FFFFF` on the console, and its first
  8K is also at `$0000`-`$1FFF`. Published RAM maps use those addresses.
  Pro Action Replay codes are console addresses too, six digits of
  address and two of value: `4039CF0A` is `0A` at `$4039CF`. Game Genie
  codes (`DC7A-97A4`) patch the ROM; skip them.
- `snes9x_libretro` publishes no map, and its source has none to publish.
  It hands over the work RAM in space `core`, from `0`, `20000` long, and
  the cartridge's RAM straight after it, from `20000`, as kind `save`
  (`2000` long for 8K, `8000` for 32K). A published `$7Exxxx` is offset
  `xxxx`, and `$7Fxxxx` is `1xxxx`: Super Mario World's frame counter,
  `$7E0013`, counted at `13`, and its lives, `$7E0DBE`, read at `dbe`.
- `snes9x2010_libretro` publishes the console's own addresses, with an
  empty `space`: work RAM at `7e0000`, its first 8K again at `0`, a LoROM
  cartridge's RAM at `700000`, and the ROM read-only at `8000`, `400000`,
  `808000` and `c00000`. A published address reads as it is written
  (`7e0013`). The same step lists reach the same frame on both cores, and
  there eleven ranges across both banks read byte for byte the same,
  Snes9x's `10000` against `7f0000` among them.
- So an address below `2000` is the same on both cores, and one above it
  differs by `7e0000`. Say in the skill which core its addresses are for
  and how they convert.
- A Snes9x build with libretro/snes9x#318 (not merged when this was
  written: `GET_MEMORY_MAP` tells which build is running) publishes a map
  with an empty `space`, and space `core` is gone, so an offset of `2000`
  or more from the older build no longer reads:
  - Work RAM at `7e0000`, `20000` long, and its first 8K at `0`-`1fff` of
    banks `00`-`3f` and `80`-`bf`. Street Fighter II Turbo's title read
    the same at `1c8b`, `801c8b`, `bf1c8b` and `7e1c8b`; `2000` and
    `401c8b` are not mapped.
  - Cartridge RAM twice: at `1000000`, where RetroAchievements has it,
    and where the console's CPU sees it. That is `700000` on a LoROM
    cartridge (All-Stars: 32 bytes the same at both, and again at
    `710000`), `206000` on a HiROM one, 8K a bank (Chrono Trigger's
    RAM is all `60` until the game saves, so bytes were written at
    `1000000`, `1000123` and `307fff` and read back the same at `206000`,
    `306000`, `a06000`, `bf6000`, `3f6123`, `a07fff` and `1001fff`), and `400000` on an SA-1 one (Kirby Super
    Star: the same at `1000000`, `400000` and `411f00` against
    `1001f00`). An SA-1 game's Action Replay address, `$40xxxx`, reads
    as written.
  - An SA-1 cartridge's 2K of internal RAM at `1080000`.
  - Video memory in spaces of its own: `VRAM` at `80000000` (`10000`
    long), `CGRAM`, the palette, at `80010000` (`200`: 256 colours of two
    bytes, low first), and `OAM`, the sprite table, at `80010400` (`220`:
    128 sprites of X, Y, tile and attributes, then 32 bytes of their high
    bits).
- `bsnes_libretro` and `jgenesis_libretro` have no map and hand over no
  RAM: nothing can be read with them. jgenesis also reports the system as
  `multi`.
- A cartridge with an SA-1 chip keeps the game's state in the cartridge's
  RAM, not the work RAM: Kirby's Dream Land 3's Action Replay codes are
  at `$40xxxx`. On Snes9x that RAM is the `save` region, so `$40xxxx` is
  offset `20000` + `xxxx`: lives, `$4039CF`, read `03` at `239cf` on a new
  file, and health, `$4039D1`, `0A` at `239d1`. Snes9x 2010 was not tried
  with it.
- The CPU is little-endian and `order` reads `little`: nothing is swapped.
  A 16-bit value has its low byte first, so Mario's Y at `$7E0096` is
  `97:96` as `high:low`.
- After a paused load, work RAM reads `55` everywhere and cartridge RAM
  with no save file `60`, until the game writes them. Neither is a
  signature.
- Snes9x hands over no ROM, with or without the map, so a signature has to come from RAM. Snes9x
  2010 maps the ROM, which makes the cartridge's title a ready one: 21
  bytes at `ffc0`, there before any frame has run (`ALL_STARS + WORLD`,
  on a LoROM cartridge).
- Some games copy the cartridge's title into RAM, which gives Snes9x a
  signature after all: Street Fighter II Turbo (USA) keeps its 21 bytes,
  `Street Fighter2 Turbo`, at offset `1c8b` from about 320 frames after
  loading. Search a RAM dump for the title before settling for less. That
  cartridge is HiROM: in the file the title is at offset `FFC0`.
- The RetroPad's `b`, `y`, `select`, `start`, `a`, `x`, `l` and `r` are
  the console pad's buttons of the same names. Super Mario World's
  controller bytes showed each on Snes9x.
- An NTSC game runs at 60.1 frames a second: 540 frames a request.
- A `.sfc` file has no header: the CRC of the whole file matched
  libretro-database's for both games. In the file the title is at offset
  `7FC0` on a LoROM cartridge. A `.smc` dump can start with a 512-byte
  copier header, when its size leaves 512 over a multiple of 1024; none
  was met here.
- Many cartridges have battery RAM, so mind the save file (Everywhere).

## Sega Mega Drive - Genesis (`mega_drive`)

- No core published the console's own addresses when the Sonic The
  Hedgehog skill was written. `genesis_plus_gx_libretro`,
  `picodrive_libretro` and `blastem_libretro` each hand over the 64K of
  work RAM in space `core`, from `0`, and gave the same bytes at the same
  offsets. The console has that RAM at `$FF0000`-`$FFFFFF`.
- The bytes of every pair are swapped. The console's CPU is big-endian,
  and `order` reads `little`: the core keeps each 16-bit word in the
  host's byte order. So the byte a published map has at `$FFxxxx` is at
  offset `xxxx XOR 1`, and a word at an even address has its high byte
  one above its low.
- A known text marker shows the swap at once: Sega games keep `init` at
  `$FFFC`, which reads `6E 69 74 69`, "niti". It is the same in every
  game that has it, so it is half a signature at most.
- Write the skill's addresses as the offsets that read correctly, say how
  they convert, and give words as `high:low` (`d009:d008`).
- The console's A, B and C are the RetroPad's `y`, `b` and `a` on Genesis
  Plus GX and PicoDrive, and `b`, `a` and `r` on BlastEm. The byte a game
  keeps for the buttons held shows the mapping.
- A `.md` file has no header: the CRC is of the whole file.

## Everywhere

- Save states belong to the core that made them, and RetroArch keeps each
  core's in its own folder where the user sorts them so.
- Boot takes a different number of frames on each core. Wait on a byte the
  game sets, not on a count.
- A game with battery RAM has a save file in the user's saves directory,
  named for the content. RetroArch writes the core's save RAM to it when
  the content closes, and every few seconds where the user has autosave
  on, and makes the file if there was none: loading Kirby's Dream Land 3
  made one within ten seconds. So what an experiment does to save RAM
  reaches the user's own save file. Start a file in the game's menu, and
  it is on disk.
