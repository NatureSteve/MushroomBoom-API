# C_ArdenwealdGardening

- **Present in:** Forever, Retail
- **Namespace:** `C_ArdenwealdGardening` (functions are called as `C_ArdenwealdGardening.Name(...)`)
- **Blizzard system name(s):** ArdenwealdGardening
- **Source file(s):** `ArdenwealdGardeningDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetGardenData](#c_ardenwealdgardeninggetgardendata) | ✓ | ✓ | · | · | · |
| [IsGardenAccessible](#c_ardenwealdgardeningisgardenaccessible) | ✓ | ✓ | · | · | · |

### C_ArdenwealdGardening.GetGardenData

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_ArdenwealdGardening.GetGardenData()
```

| Return | Type | Notes |
|---|---|---|
| `data` | [`ArdenwealdGardenData`](#ardenwealdgardendata) |  |

### C_ArdenwealdGardening.IsGardenAccessible

**Versions:** Forever, Retail `[FR---]`

```lua
accessible = C_ArdenwealdGardening.IsGardenAccessible()
```

| Return | Type | Notes |
|---|---|---|
| `accessible` | `bool` |  |

## Types (enums, structures, constants)

### ArdenwealdGardenData

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `active` | `number` |  |
| `ready` | `number` |  |
| `remainingSeconds` | `time_t` |  |
