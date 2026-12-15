# KOTM + KC45 Native v0.9.1 — Starling 0.9.2 build status

## Compatibility target

- Starling game build: `2354d6bb3a5d31d070ffe64a67fe27e5e7c5b2dc` (the `0.9.2` entry in `BRONX-BR01/mod-builds/versions.json`).
- Game version: `26.3`.
- Android ABI: `arm64-v8a`.
- Native API: Sunrise `0.2`.
- Sunrise source pin: `25de76dba1037d2b2e1f910e3346bf023a7e681e`.
- Native package ID: `kaiju_lite`.

## Preserved KOTM source

- 27 kaiju entity definitions and corresponding renderer registrations.
- 27 spawn-egg item definitions.
- Two Creative tabs and their item lists.
- Existing textures, models, item art, recipes, loot and controller source.
- No Rim port source is used.

## Native compile result

- **Status: passed** — Starling Compile v2, 2026-12-15.
- GitHub Actions run: [49506160846](https://github.com/JamesJohnJoe/A-Mod-For-Starling/actions/runs/49506160846).
- Starling compiler workflow: [49506185293](https://github.com/BRONX-BR01/mod-builds/actions/runs/49506185293).
- Output: Android ARM64 shared library, 336,528 bytes.
- SHA-256: `552b70bc8416d86bd50dfff637e307d36f6a123641a16da9c2473e0234db7af5`.
- The project workflow verified the library checksum and size, then published the prepared `.smod`, library, status JSON and build information.

## Installation layout

Starling Android's native loader uses:
- `native-libs/native-mods.json`
- `native-libs/libkaiju_lite.so`
- `native-libs/sunrise-native-mods/kaiju_lite/` for the full package and source.

When combining with other native mods, merge this mod's record into the existing `libraries` array in `native-mods.json`; do not replace the other records.

## Still to test

Native compilation and checksum verification are complete. In-game Android testing is still required for renderer appearance, spawn behavior, Creative tabs and controller interactions. A successful compile alone does not certify runtime behavior on every device.
