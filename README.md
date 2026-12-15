# KOTM + KC45 Native Kaiju Collection

**Version:** 0.9.1  
**Target profile:** Starling 0.9.2 / Sunrise native-mod API 0.2  
**Mod ID:** `kaiju_lite`  
**Package:** native-source `.smod`

An independent, fan-made kaiju collection for Starling. This project combines the KOTM creature collection with an original KC45-inspired expansion. It is not an official release and is not a direct port of any third-party Forge mod or model pack.

## Download

- [KOTM + KC45 native mod (.smod)](KOTM_KC45_Starling_0.9.2_Native_v0.9.1.smod)

The `.smod` is a ZIP-based native source package; it contains the project metadata, Rust source, data definitions and art assets.

## Included content

- 27 kaiju entity definitions and spawn-egg items.
- 27 native voxel-renderer registrations and associated kaiju textures.
- Separate **KOTM + KC45 Kaiju Collection** and **KOTM Controller Tools** Creative tabs.
- Nine controller sticks/staffs, including team assignment, battle start/stop, health scan, healing, freeze/resume and cleanup tools.
- KC45-inspired equipment, crafting materials, recipes, loot tables, quest journal and field-guide functions.
- Custom item icons and textures for the collection.

The 27-creature set includes the original collection entries plus the new designs Abysswarden, Monolith Brute, Riftfang, Bristlemaw, Sporeback, Prismwing, Abyssal Hydra, Riftstalker, Broodweaver, Ossuary Stalker and Reactor Tyrant.

## Installation

1. Back up your worlds and disable older copies of the `kaiju_lite` mod to avoid duplicate IDs.
2. Import the `.smod` using Starling's native mod importer, or place it in `sunrise-native-mods/`.
3. Open **Options → Mods** and compile the native source mod for your installed Starling/Sunrise build.
4. Start a new Creative test world and check the two KOTM Creative tabs, spawn eggs and controller tools.
5. Test one creature at a time before starting larger battles.

Do not rename the extension. Native mods execute code with the game's permissions; only install source you trust.

## Build target

The package manifest currently pins:

- Sunrise API: `0.2`
- Game target: `26.3`
- Sunrise SDK revision: `ff93d2095eceb02401ea97a7f2c1ae5c14a6026b`

The pin is included in `sunrise-mod.toml`. A matching profile must be available in the Starling launcher. If Starling reports a version mismatch, use the full compile message to determine the correct target rather than changing or renaming the package blindly.

## Verification status

Checked for this v0.9.1 package:

- 279 JSON files parse successfully.
- 86 PNG assets pass image verification.
- Both Creative-tab definitions, localized names, icons and listed item references are consistent.
- The source ZIP and `.smod` archives pass ZIP integrity checks.

**Not verified:** Rust/Cargo compilation, the official Sunrise validator, or an in-game Starling runtime test. This repository therefore describes v0.9.1 as a native-source candidate, not a runtime-certified build. `Cargo.lock` is not included; the launcher/toolchain must generate it for the pinned SDK.

## Source layout

- `src/lib.rs` — native renderer registrations and model geometry.
- `assets/` — item art, textures, models and localization.
- `data/` — entity, item, recipe, loot, function and Creative-tab data.
- `Cargo.toml` and `sunrise-mod.toml` — native build metadata.
- `CONTENTS.md`, `INSTALL.txt` and `BUILD_STATUS.md` — project documentation and checks.

## License and attribution

This is an independent fan-made project. Project files are provided under the MIT License in [LICENSE](LICENSE). Any Minecraft names or references are used descriptively; this is not affiliated with Mojang or Microsoft, and it does not include assets copied from third-party mod authors.
