# v0.9.1 build status — Creative inventory tabs

## Changes
- Added/fixed the KOTM + KC45 Kaiju Collection and KOTM Controller Tools Creative tabs.
- Set the tab titles to Sunrise localization keys: `itemGroup.kaiju_lite.kaiju_collection` and `itemGroup.kaiju_lite.controller_tools`.
- Added English translations for both tab titles.
- Set the Kaiju Collection tab icon to the textured KC45 Quest Journal item.
- Set the Controller Tools tab icon to the textured Red Team Stick item.
- Preserved the existing tab item lists.
- Updated package metadata and version to 0.9.1.

## Structural verification
- 279 JSON files parse successfully.
- 86 PNG assets pass image verification.
- Both tab definitions resolve their localization keys and icons.
- All 67 tab item entries plus both icons resolve to item definitions.
- Source ZIP and `.smod` archives pass integrity checks.

## Not yet verified
- Rust/Cargo compilation against the pinned Sunrise SDK.
- Official Sunrise validation.
- In-game behavior on Starling 0.9.2 or the user's device.

The intended Creative inventory layout is two separate tabs: `KOTM + KC45 Kaiju Collection` and `KOTM Controller Tools`. If either tab is missing, capture the complete native compile log and use it to diagnose the loader/API issue.
