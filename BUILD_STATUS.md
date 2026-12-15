# KOTM + KC45 build status

## Original Sunrise build

- Preserved unchanged: `KOTM_KC45_Starling_0.9.2_Native_v0.9.1.smod`.
- It remains a Sunrise native package; no claim is made that its `EntityRenderer` hooks work in Horizon.

## Horizon Android port (`compat/starling-orbital-dev8`)

### Converted content checks

- 27 kaiju entries and 27 spawn egg items.
- 59 custom item definitions.
- 43 crafting recipes.
- 2 Creative tabs.
- 202 retained art/resource files.
- 1 snowball-based custom projectile (Resonance Bomb).
- All converted JSON files parse; all Creative-tab item references and recipe output item references resolve.

### Runtime behavior

- Spawn eggs deploy named, scaled vanilla zombie/wolf base mobs and apply the original stat values.
- Red/Blue Team Sticks, Battle Start/Stop, Health Scanner, Healing, Freeze/Resume, Despawn and Field Guide controls are implemented in the Horizon code mod.
- `/kaiju help`, `/kaiju list`, `/kaiju spawn <id>`, `/kaiju start` and `/kaiju stop` are available.

### Tests pending

- Rust/wasm32 compile and Horizon package check are run by `.github/workflows/build-horizon-port.yml` on the compatibility branch.
- In-game Android install, touch test, item test and battle test are not yet performed.

### Limitations

The current Horizon Android `.hmod` API does not expose arbitrary living kaiju registrations or custom living-entity renderers. The 27 original 3D renderer implementations cannot be preserved in this target. The substitutes are explicitly vanilla mob bases; battle is a command-driven proximity simulation. Horizon world commands are for local single-player/LAN-hosted worlds.
