# KOTM + KC45 Native Kaiju Collection

**Mod version:** 0.9.1  
**Target game:** Starling 0.9.2  
**Mod ID:** `kaiju_lite`  
**Package:** Sunrise native-source `.smod`

This is the KOTM + KC45 project, not the Rim Starling port. It keeps the original KOTM kaiju registrations, native renderer source, item definitions and textures.

## Included content

- 27 kaiju entity definitions, spawn eggs and native voxel-renderer registrations.
- Separate **KOTM + KC45 Kaiju Collection** and **KOTM Controller Tools** Creative tabs.
- Controller sticks/staffs, KC45 equipment, crafting materials, recipes, loot tables, Field Guide and Quest Journal.
- Custom item icons, egg art and creature textures.

## Starling 0.9.2 compatibility

The package targets game build `26.3`, Sunrise native-mod API `0.2`, and the Sunrise revision used by the Starling 0.9.2 build. The source package is compiled for the selected device ABI by Starling's native-mod toolchain.

The repository workflow submits the `.smod` to the Starling `mod-builds` Compile v2 service for Android `arm64-v8a`, waits for the compiler result, verifies the returned library's SHA-256 and size, and publishes the compiled `.so` with the source `.smod`.

## Installation

1. Back up your worlds and disable older `kaiju_lite` copies to prevent duplicate IDs.
2. Import `KOTM_KC45_Starling_0.9.2_Native_v0.9.1.smod` using Starling's native mod importer, or place it in `sunrise-native-mods/`.
3. Open **Options → Mods**, select **KOTM + KC45 Native Kaiju Collection**, and run **Compile**.
4. Test in a new Creative world, one kaiju at a time, before running larger battles.

The `.smod` is source, not a precompiled library. The build workflow's `.so` is the compiled native library; users should import the `.smod` through Starling rather than renaming the library or placing it in a content-mod folder.

## Verification status

Package structure and content-file checks have passed. Rust compilation is reported by the [GitHub Actions workflow](.github/workflows/compile-kotm.yml) and its release assets. A successful compile still needs an in-game Android test for renderer appearance, spawn eggs, Creative tabs and controller behavior.

## License

Independent fan-made project under the repository's MIT License. Not affiliated with Mojang or Microsoft.
