# KOTM + KC45 Native Kaiju Collection

**Mod version:** 0.9.1  
**Target game:** Starling 0.9.2  
**Android ABI:** `arm64-v8a`  
**Mod ID:** `kaiju_lite`  
**Package:** Sunrise native-source `.smod`

This is the KOTM + KC45 project, not the Rim Starling port. It preserves the original KOTM kaiju definitions, native renderer registrations, item definitions, textures and gameplay source.

## Download

- [Prepared native-source mod (.smod)](https://github.com/JamesJohnJoe/A-Mod-For-Starling/releases/download/kotm-native-starling-0.9.2-v0.9.1-arm64/KOTM_KC45_Starling_0.9.2_Native_v0.9.1.smod)
- [Compiled Android ARM64 library (.so)](https://github.com/JamesJohnJoe/A-Mod-For-Starling/releases/download/kotm-native-starling-0.9.2-v0.9.1-arm64/f3950be13124719ba15ab13af30f0d35.arm64-v8a.so)
- [Build information and checksum](https://github.com/JamesJohnJoe/A-Mod-For-Starling/releases/tag/kotm-native-starling-0.9.2-v0.9.1-arm64)

## Included content

- 27 kaiju entity definitions, spawn eggs and native voxel-renderer registrations.
- Separate **KOTM + KC45 Kaiju Collection** and **KOTM Controller Tools** Creative tabs.
- Controller sticks/staffs, KC45 equipment, crafting materials, recipes, loot tables, Field Guide and Quest Journal.
- Custom item icons, egg art and creature textures.

## Starling 0.9.2 compatibility

The native package targets game build `2354d6bb3a5d31d070ffe64a67fe27e5e7c5b2dc`, game version `26.3`, Sunrise API `0.2`, and the Sunrise source revision pinned for Starling 0.9.2.

**Native compile: passed.** The Starling Compile v2 service produced an Android ARM64 shared library. The project workflow verified the returned SHA-256 and byte size, then published the compiled library and prepared `.smod` as release assets.

## Installation

**Using Starling's native mod importer:** download the prepared `.smod` from the release above, back up your worlds, disable older `kaiju_lite` copies, and import the package using Starling's native-mod importer. It belongs to the Sunrise native-mod pipeline, not the ordinary content-mod folder.

**Using the compiled Android library:** Starling's Android loader reads `native-libs/native-mods.json`, `native-libs/libkaiju_lite.so`, and the package content under `native-libs/sunrise-native-mods/kaiju_lite/`. The JSON record must match the library checksum and build identity. Do not overwrite an existing `native-mods.json` if it already lists other native mods; merge the `kaiju_lite` record into its `libraries` array.

Start with a new Creative test world and test one kaiju at a time before larger battles.

## Verification and limitations

The native ARM64 compilation and checksum verification passed. **An in-game Android test has not been performed here.** Renderer appearance, spawn-egg behavior, Creative tabs and controller interactions still need testing on Starling 0.9.2.

## License

Independent fan-made project under the repository's MIT License. Not affiliated with Mojang or Microsoft.
