# C_ModifiedInstance

- **Present in:** Forever, Retail
- **Namespace:** `C_ModifiedInstance` (functions are called as `C_ModifiedInstance.Name(...)`)
- **Blizzard system name(s):** UIModifiedInstance
- **Source file(s):** `UIModifiedInstanceDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetModifiedInstanceInfoFromMapID](#c_modifiedinstancegetmodifiedinstanceinfofrommapid) | ✓ | ✓ | · | · | · |

### C_ModifiedInstance.GetModifiedInstanceInfoFromMapID

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_ModifiedInstance.GetModifiedInstanceInfoFromMapID(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`ModifiedInstanceInfo`](#modifiedinstanceinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### ModifiedInstanceInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `lfrItemLevel` | `number?` |  |
| `normalItemLevel` | `number?` |  |
| `heroicItemLevel` | `number?` |  |
| `mythicItemLevel` | `number?` |  |
| `uiTextureKit` | `textureKit` |  |
| `description` | `string` |  |
