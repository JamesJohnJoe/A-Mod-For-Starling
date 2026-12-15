# KOTM + KC45 Kaiju Collection

This repository keeps the original Sunrise native package and adds a separate Horizon Android port for the `orbital-dev8` test build.

## Downloads

- **Original Sunrise source package:** [KOTM_KC45_Starling_0.9.2_Native_v0.9.1.smod](KOTM_KC45_Starling_0.9.2_Native_v0.9.1.smod)
- **Horizon Android port:** download the `kaiju_lite.hmod` artifact from the GitHub Actions run for the `compat/starling-orbital-dev8` branch (after its build and package check succeed).

## Horizon port contents

The converted Horizon package retains the original art/resource files, 59 custom items, 27 spawn eggs, 43 recipes, both Creative tabs and the Resonance Bomb projectile. It adds controller actions for team assignment, starting/stopping battles, scanning health, healing, freezing/resuming and despawning the nearest deployed kaiju.

The port is a separate `.hmod` build. It does not replace or overwrite the existing `.smod` package.

## Important target limitation

The linked `orbital-dev8` Android build uses Horizon's `.hmod` runtime, not Sunrise's `.smod` native runtime. Its currently available `.hmod` content interface does not allow the original 27 custom living entity registrations or the custom `EntityRenderer` hooks. The egg items therefore deploy named, scaled vanilla zombie/wolf base mobs with the original health, attack, speed and scale values. They are gameplay placeholders, not the original custom 3D kaiju models or AI. Team combat is a proximity-damage controller simulation.

The Horizon world-command capability is documented for local single-player or LAN-hosted worlds; it is not a remote-server gameplay API. An in-game Android test is still required.

## Build the Horizon port

The branch workflow converts the `.smod` data, builds the WebAssembly component for `wasm32-unknown-unknown`, packages it with the Horizon `cargo-horizon-mod` tool and runs `cargo horizon-mod check`.

To reproduce locally with Rust, network access and the matching Horizon SDK:

```sh
python tools/build_horizon_port.py --clean
cargo install --git https://github.com/Stink-O/horizon --rev 89b6c6720bf7cfa7eea402fa401ebb297a299f5e cargo-horizon-mod
cd horizon-port
cargo horizon-mod build
cargo horizon-mod check target/horizon-mod/kaiju_lite.hmod --json
```

Install the resulting `.hmod` in `horizon-mods/` (or use the launcher's Mods page). Do not put it in `sunrise-mods/` or `sunrise-native-mods/`.

## Original Sunrise package status

The original v0.9.1 `.smod` is preserved. Its Rust renderer build and in-game Sunrise test were previously unverified; the Horizon port does not make that Sunrise package compatible with Horizon.

## License

See [LICENSE](LICENSE). This is an independent fan-made community project and is not affiliated with Mojang or Microsoft.
