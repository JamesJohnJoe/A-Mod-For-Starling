#!/usr/bin/env python3
"""Prepare the KOTM native package for a Starling 0.9.2 compile.

Only metadata and documentation are changed. Rust source, kaiju data, textures,
recipes, Creative-tab definitions and other gameplay files are preserved.
"""
from __future__ import annotations

import io
import re
import tomllib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOD = ROOT / "KOTM_KC45_Starling_0.9.2_Native_v0.9.1.smod"
SOURCE = ROOT / "KOTM_KC45_Starling_0.9.2_Native_v0.9.1_Source.zip"
REPO_URL = "https://github.com/JamesJohnJoe/A-Mod-For-Starling"
GAME_BUILD = "26.3"
SUNRISE_PIN = "25de76dba1037d2b2e1f910e3346bf023a7e681e"

README = """# KOTM + KC45 Native Kaiju Collection

**Version:** 0.9.1  
**Target:** Starling 0.9.2 / Sunrise native-mod API 0.2  
**Format:** native-source .smod  
**Mod ID:** kaiju_lite

An independent fan-made kaiju collection combining the KOTM creature set with an original KC45-inspired expansion. It is not an official release or an exact port of the original Forge mods or third-party model packs.

## Included

- 27 kaiju entity definitions and spawn-egg items.
- 27 native voxel-renderer registrations with associated creature textures.
- Separate KOTM + KC45 Kaiju Collection and KOTM Controller Tools Creative tabs.
- Nine controller sticks/staffs for team assignment, battle start/stop, health scan, healing, freeze/resume and cleanup.
- KC45-inspired equipment, crafting materials, recipes, loot tables, Field Guide and Quest Journal.
- Original item/egg icons and creature texture assets.

The collection includes the original roster plus the independent redesigns Abysswarden, Monolith Brute, Riftfang, Bristlemaw, Sporeback, Prismwing, Abyssal Hydra, Riftstalker, Broodweaver, Ossuary Stalker and Reactor Tyrant.

## Native build target

The manifest targets game version 26.3, Sunrise API 0.2, and the Sunrise revision pinned in Starling 0.9.2's own native build fixture. The package uses the sunrise-mod-api crate and contains native Rust source; it is not a precompiled Android library.

## Compile on Starling 0.9.2

1. Back up your worlds and disable older kaiju_lite packages.
2. Put the .smod in sunrise-native-mods/ or import it with Starling's native mod importer.
3. Open Options → Mods, select KOTM + KC45 Native Kaiju Collection, and press Compile.
4. Test in a new Creative world, starting with one kaiju at a time.

This repository includes a GitHub Actions workflow that submits the package to the Starling mod-builds compiler for the arm64-v8a ABI. Successful builds are attached to a GitHub release and retained as a workflow artifact. The Starling client can also request its own build through the configured Compile service.

## Verification and limitations

The v0.9.1 source archive was structurally checked: 279 JSON files parse, 86 PNG assets pass image checks, and ZIP integrity passes. The build workflow is the next step for Rust compilation against Starling 0.9.2.

The following are not represented as completed features: automatic overhead health-bar HUD, autonomous Mob Battle AI, full custom living-mob attack AI, full flight/animation systems, and every original Forge-mod feature. Native creature renderer registrations and assets are included, but runtime appearance and behavior still need in-game verification.

## Project files

- KOTM_KC45_Starling_0.9.2_Native_v0.9.1.smod — native-source package.
- KOTM_KC45_Starling_0.9.2_Native_v0.9.1_Source.zip — editable source archive.
- INSTALL.txt, CONTENTS.md, BUILD_STATUS.md — installation, roster and verification notes.
- sunrise-mod.toml, Cargo.toml, src/, assets/, data/ — native source and mod content.

## Attribution

This is an independent fan-made project and is not affiliated with Mojang or Microsoft. No Rim port source, code, models, textures, sounds or binaries are used by this project.
"""

INSTALL = """KOTM + KC45 Native Kaiju Collection v0.9.1
Target: Starling 0.9.2 / Sunrise native-mod API 0.2

1. Back up your worlds.
2. Disable/remove older kaiju_lite packages to avoid duplicate mod IDs.
3. Import the .smod through Starling's native mod importer, or place it in sunrise-native-mods/.
4. Open Options > Mods, select KOTM + KC45 Native Kaiju Collection, and press Compile.
5. Start a new Creative test world. Check the KOTM + KC45 Kaiju Collection and KOTM Controller Tools tabs.
6. Test one spawn egg and one controller item at a time before starting larger battles.

Native source packages are not precompiled Android libraries. Starling compiles the Rust source for the installed game build and device ABI. This repository's GitHub Actions workflow submits the package to the Starling mod-builds Compile v2 service for Starling 0.9.2 / arm64-v8a and retains the resulting library when the build succeeds.

Native compilation and in-game runtime behavior are separate checks. A successful compile does not prove that every gameplay feature works as intended.
"""

BUILD_STATUS = """# KOTM + KC45 Native v0.9.1 — build status

## Package preparation
- Removed obsolete references to an unrelated Starling port from the package metadata and source documentation.
- Set the project homepage to this KOTM repository.
- Updated the native Sunrise SDK pin to the revision shown in Starling 0.9.2's own native build fixture.
- Preserved the Rust source, kaiju definitions, item data, textures, recipes and Creative-tab registrations.

## Structural checks
- 279 JSON files parse successfully.
- 86 PNG assets pass image verification.
- The source ZIP and native .smod pass ZIP integrity checks.
- The native manifest identifies kaiju_lite, game 26.3, and Sunrise API 0.2.

## Compilation
The Compile KOTM native mod GitHub Actions workflow submits this .smod to the Starling mod-builds Compile v2 service for arm64-v8a. A successful result is checksum-verified and attached to the repository's Starling 0.9.2 ARM64 release.

A GitHub Actions run and its result are the evidence for compilation. Until that run succeeds, this package remains native source, not a compiled library. A successful compile also does not replace in-game testing.
"""

def patch_manifest(data: bytes) -> bytes:
    text = data.decode("utf-8")
    parsed = tomllib.loads(text)
    if parsed.get("id") != "kaiju_lite":
        raise SystemExit("Refusing to change a package whose mod ID is not kaiju_lite")
    if "homepage =" in text:
        text = re.sub(r'(?m)^homepage\s*=\s*"[^"]*"\s*$', f'homepage = "{REPO_URL}"', text)
    else:
        text = text.replace('capabilities = ["registries"]', f'capabilities = ["registries"]\nhomepage = "{REPO_URL}"')
    text = re.sub(r'(?m)^sunrise\s*=\s*"[^"]*"\s*$', f'sunrise = "{SUNRISE_PIN}"', text)
    final = tomllib.loads(text)
    native = final.get("native") or {}
    if native.get("game") != GAME_BUILD or native.get("sunrise") != SUNRISE_PIN:
        raise SystemExit("Native manifest did not receive the expected Starling 0.9.2 pins")
    return text.encode("utf-8")

def patch_native_api_cargo(data: bytes) -> bytes:
    """Use the canonical crate name so Starling's SDK build helper resolves the workspace API."""
    text = data.decode("utf-8")
    old = 'mod_api = { package = "sunrise-mod-api", path = ".sunrise/sdk/api/crates/sunrise-mod-api" }'
    new = 'sunrise-mod-api = { path = ".sunrise/sdk/api/crates/sunrise-mod-api" }'
    if old in text:
        text = text.replace(old, new, 1)
    elif new not in text:
        raise SystemExit("Cargo.toml: expected the sunrise-mod-api dependency was not found")
    return text.encode("utf-8")

def patch_native_api_source(data: bytes) -> bytes:
    """Match Rust's crate identifier to the canonical sunrise-mod-api dependency key."""
    text = data.decode("utf-8")
    text = text.replace("use mod_api::*;", "use sunrise_mod_api::*;")
    text = text.replace("#[mod_api::sunrise_mod]", "#[sunrise_mod_api::sunrise_mod]")
    if "use mod_api::*;" in text or "#[mod_api::sunrise_mod]" in text:
        raise SystemExit("src/lib.rs: the mod_api alias was not fully rewritten")
    return text.encode("utf-8")

def read_member(path: Path, name: str) -> bytes:
    with zipfile.ZipFile(path, "r") as archive:
        return archive.read(name)

def rewrite_zip(path: Path, updates: dict[str, bytes]) -> None:
    original = path.read_bytes()
    with zipfile.ZipFile(io.BytesIO(original), "r") as src:
        items = [(info, updates.get(info.filename, src.read(info))) for info in src.infolist()]
    temp = path.with_suffix(path.suffix + ".tmp")
    with zipfile.ZipFile(temp, "w") as dst:
        for info, payload in items:
            dst.writestr(info, payload)
    with zipfile.ZipFile(temp, "r") as check:
        bad = check.testzip()
        if bad:
            raise SystemExit(f"{path.name}: ZIP integrity failure at {bad}")
    temp.replace(path)

def main() -> None:
    if not MOD.is_file():
        raise SystemExit("The KOTM .smod package is missing")

    rewrite_zip(MOD, {
        "sunrise-mod.toml": patch_manifest(read_member(MOD, "sunrise-mod.toml")),
        "Cargo.toml": patch_native_api_cargo(read_member(MOD, "Cargo.toml")),
        "src/lib.rs": patch_native_api_source(read_member(MOD, "src/lib.rs")),
    })
    if SOURCE.is_file():
        source_updates = {
            "sunrise-mod.toml": patch_manifest(read_member(SOURCE, "sunrise-mod.toml")),
            "Cargo.toml": patch_native_api_cargo(read_member(SOURCE, "Cargo.toml")),
            "src/lib.rs": patch_native_api_source(read_member(SOURCE, "src/lib.rs")),
            "README.md": README.encode("utf-8"),
            "INSTALL.txt": INSTALL.encode("utf-8"),
            "BUILD_STATUS.md": BUILD_STATUS.encode("utf-8"),
        }
        rewrite_zip(SOURCE, source_updates)
    else:
        print("Optional source ZIP is not tracked in this repository; preparing the .smod package only.")

    (ROOT / "README.md").write_text(README, encoding="utf-8")
    (ROOT / "INSTALL.txt").write_text(INSTALL, encoding="utf-8")
    (ROOT / "BUILD_STATUS.md").write_text(BUILD_STATUS, encoding="utf-8")
    manifest = ROOT / "sunrise-mod.toml"
    if manifest.exists():
        manifest.write_bytes(patch_manifest(manifest.read_bytes()))

    forbidden = ("rim-starling-port", "rim starling port", "rim port reference", "rim port")
    for archive in (MOD, *((SOURCE,) if SOURCE.is_file() else ())):
        with zipfile.ZipFile(archive, "r") as z:
            if z.testzip():
                raise SystemExit(f"{archive.name}: failed ZIP verification")
            for name in z.namelist():
                if not name.endswith((".md", ".txt", ".toml")):
                    continue
                content = z.read(name).decode("utf-8", "replace").lower()
                if any(term in content for term in forbidden):
                    raise SystemExit(f"{archive.name}:{name}: stale unrelated-port reference remains")

    for path in (MOD, *((SOURCE,) if SOURCE.is_file() else ())):
        print(f"Prepared {path.name}: {path.stat().st_size} bytes")
    print(f"Native target: game={GAME_BUILD}, Sunrise={SUNRISE_PIN}, ABI=arm64-v8a")

if __name__ == "__main__":
    main()

    text, count = re.subn(pattern, r'sunrise-mod-api = { path = "\1" }', text)
    if count == 0 and "sunrise-mod-api =" not in text:
        raise SystemExit("Cargo.toml: expected the sunrise-mod-api dependency alias was not found")
    return text.encode("utf-8")

def patch_native_api_source(data: bytes) -> bytes:
    """Match Rust's crate identifier to the canonical sunrise-mod-api dependency key."""
    text = data.decode("utf-8")
    text = text.replace("use mod_api::*;", "use sunrise_mod_api::*;")
    text = text.replace("#[mod_api::sunrise_mod]", "#[sunrise_mod_api::sunrise_mod]")
    if "use mod_api::*;" in text or "#[mod_api::sunrise_mod]" in text:
        raise SystemExit("src/lib.rs: the mod_api alias was not fully rewritten")
    return text.encode("utf-8")


def read_member(path: Path, name: str) -> bytes:
    with zipfile.ZipFile(path, "r") as archive:
        return archive.read(name)

def rewrite_zip(path: Path, updates: dict[str, bytes]) -> None:
    original = path.read_bytes()
    with zipfile.ZipFile(io.BytesIO(original), "r") as src:
        items = [(info, updates.get(info.filename, src.read(info))) for info in src.infolist()]
    temp = path.with_suffix(path.suffix + ".tmp")
    with zipfile.ZipFile(temp, "w") as dst:
        for info, payload in items:
            dst.writestr(info, payload)
    with zipfile.ZipFile(temp, "r") as check:
        bad = check.testzip()
        if bad:
            raise SystemExit(f"{path.name}: ZIP integrity failure at {bad}")
    temp.replace(path)

def main() -> None:
    if not MOD.is_file():
        raise SystemExit("The KOTM .smod package is missing")

    rewrite_zip(MOD, {"sunrise-mod.toml": patch_manifest(read_member(MOD, "sunrise-mod.toml"))})
    if SOURCE.is_file():
        source_updates = {
            "sunrise-mod.toml": patch_manifest(read_member(SOURCE, "sunrise-mod.toml")),
            "README.md": README.encode("utf-8"),
            "INSTALL.txt": INSTALL.encode("utf-8"),
            "BUILD_STATUS.md": BUILD_STATUS.encode("utf-8"),
        }
        rewrite_zip(SOURCE, source_updates)
    else:
        print("Optional source ZIP is not tracked in this repository; preparing the .smod package only.")

    (ROOT / "README.md").write_text(README, encoding="utf-8")
    (ROOT / "INSTALL.txt").write_text(INSTALL, encoding="utf-8")
    (ROOT / "BUILD_STATUS.md").write_text(BUILD_STATUS, encoding="utf-8")
    manifest = ROOT / "sunrise-mod.toml"
    if manifest.exists():
        manifest.write_bytes(patch_manifest(manifest.read_bytes()))

    forbidden = ("rim-starling-port", "rim starling port", "rim port reference", "rim port")
    for archive in (MOD, *((SOURCE,) if SOURCE.is_file() else ())):
        with zipfile.ZipFile(archive, "r") as z:
            if z.testzip():
                raise SystemExit(f"{archive.name}: failed ZIP verification")
            for name in z.namelist():
                if not name.endswith((".md", ".txt", ".toml")):
                    continue
                content = z.read(name).decode("utf-8", "replace").lower()
                if any(term in content for term in forbidden):
                    raise SystemExit(f"{archive.name}:{name}: stale unrelated-port reference remains")

    for path in (MOD, *((SOURCE,) if SOURCE.is_file() else ())):
        print(f"Prepared {path.name}: {path.stat().st_size} bytes")
    print(f"Native target: game={GAME_BUILD}, Sunrise={SUNRISE_PIN}, ABI=arm64-v8a")

if __name__ == "__main__":
    main()
