# KOTM + KC45 Native v0.9.1 — Starling 0.9.2 build status

## Compatibility target

- Starling game build: `2354d6bb3a5d31d070ffe64a67fe27e5e7c5b2dc` (the `0.9.2` entry in `BRONX-BR01/mod-builds/versions.json`).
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

## Build route

The workflow calls the Starling `mod-builds` Compile v2 endpoint for the exact 0.9.2 game commit and `arm64-v8a`. It prepares the manifest, submits the native `.smod`, polls the compile status, downloads the returned library, checks its reported SHA-256 and byte size, and publishes the `.so` and prepared `.smod` as release assets.

## Status

- Source archive ZIP integrity and data structure checks were previously recorded as passing.
- The compiler result must be confirmed from the GitHub Actions run and its release assets.
- In-game Android testing is still required; compilation alone does not verify renderer visuals, spawn behavior, Creative tabs or controller interactions.

Do not treat the Horizon `.hmod` fallback or vanilla-mob placeholders as this build. This branch targets the original Sunrise native `.smod` implementation.
