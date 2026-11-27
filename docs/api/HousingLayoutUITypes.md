# HousingLayoutUITypes

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** HousingLayoutUITypes
- **Source file(s):** `HousingLayoutUITypesDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### DoorConnectionInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `doorID` | `number` |  |
| `connectionType` | [`HousingRoomComponentType`](PlayerHousingConstants.md#housingroomcomponenttype) |  |
| `doorFacing` | `number` |  |

### HousingLayoutCameraDirection

Lua: `Enum.HousingLayoutCameraDirection`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Up` | 1 |
| `Down` | 2 |
| `Left` | 4 |
| `Right` | 8 |

### HousingLayoutPinType

Lua: `Enum.HousingLayoutPinType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Door` | 0 |
| `Room` | 1 |

### HousingLayoutStairDirection

Lua: `Enum.HousingLayoutStairDirection`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Up` | 0 |
| `Down` | 1 |

### PinUpdatedCallback

*CallbackType* · **Versions:** all flavors `[FRETM]`

```lua
function()
```

### RoomOptionInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `roomName` | `cstring` |  |
| `roomID` | `number` |  |
| `learned` | `bool` |  |
| `numOwned` | `number` |  |
