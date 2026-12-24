# C_WoWHackAppearance

- **Present in:** Retail
- **Namespace:** `C_WoWHackAppearance` (functions are called as `C_WoWHackAppearance.Name(...)`)
- **Blizzard system name(s):** WoWHackAppearance
- **Source file(s):** `WoWHackAppearanceDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetPlayerAuraSpellVisualKitIDs](#c_wowhackappearancegetplayerauraspellvisualkitids) | · | ✓ | · | · | · |

### C_WoWHackAppearance.GetPlayerAuraSpellVisualKitIDs

**Versions:** Retail `[-R---]`

```lua
spellVisualKitIDs = C_WoWHackAppearance.GetPlayerAuraSpellVisualKitIDs()
```

| Return | Type | Notes |
|---|---|---|
| `spellVisualKitIDs` | `number[]` |  |
