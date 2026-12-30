# GCS.SM3-Restored

A free fan mod that brings cut content back to **Spider-Man 3 (2007, PC)**: missions, street events, places, scenes and
phrases that were left out of the PC release, plus new light, headlights, lit windows and an unlocked frame rate.

Not connected with Activision, Treyarch or Marvel. You need your own copy of the game.

**State: third beta.** The mod works in our test runs, but nobody has played it from start to end yet.

## For players

Everything is on the [Releases](https://github.com/Gaymocoder/GCS.SM3-Resurrected/releases) page: `SM3-Resurrection-1.0.0-beta3.exe` is the setup for Windows, `SM3-Restored-1.0.0-beta3.zip` is for Linux.
It needs the **Russian** PC version of 2007; if the files of the game are not the original ones, it writes nothing and says so.
How to install, remove and what is inside: [Russian](experiments/t11-installer/player/README.ru.md),
[English](experiments/t11-installer/player/README.en.md).

News about the mod: the Telegram channel [@gcsspeaker](https://t.me/gcsspeaker) (in Russian).

## What is in this repository

Code only: no game files, no builds. It is not a one-command build, the scripts expect the game and its unpacked data next to them.

- `experiments/player-dll`, `light-real`, `light-reflect` — the `d3d9.dll` for players: frame rate, light, lamps, windows, menu lines.
- `experiments/t11-installer` — the installer: stores differences only, checks every file, puts the originals back byte for byte.
- `experiments/t1` — assembler and disassembler for the scripts of the game.
- `experiments/t13-pilot` — a program inside the game that plays missions by itself, for tests.
- `experiments/t10-*` — tools for animations and cutscenes.
- `experiments/<topic>` — one folder per restored mission or feature, with the scripts that build it.
- `research/*/tools` — readers of the game formats: packs, scripts, texts, sound, map.
- `tools` — how the game is run and watched in the background.

The history is the working one, with its dates. Research notes, logs and data taken from the game are left out, so some
readmes name files that are not here.

## How it was made

The code was written mostly by Claude (Anthropic) under the direction of Gaymocoder, who set the goals, made the decisions and
checked the result. Generated files say so in their header.

## Thanks

- AkyrosXD for [RaimiHook](https://github.com/AkyrosXD/RaimiHook): it showed how to get into the game through `d3d9.dll`.
- Spidey Santa for years of videos about the cut content of this game.

## License

GPL-3.0, see `LICENSE`. It covers our code, not the game and its data. The data of the sky (gaia_sky.inc, real_stars.inc) have a licence of their own: Stars and sky: ESA/Gaia/DPAC, ESA Hipparcos, CC BY-NC 3.0 IGO, modified.
