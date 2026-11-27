# WarbandSceneInfoConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** WarbandSceneInfoConstants
- **Source file(s):** `WarbandSceneInfoConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### WarbandSceneFlags

Lua: `Enum.WarbandSceneFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DoNotInclude` | 1 |
| `HiddenUntilCollected` | 2 |
| `CannotBeSaved` | 4 |
| `AwardedAutomatically` | 8 |
| `IsDefault` | 16 |
