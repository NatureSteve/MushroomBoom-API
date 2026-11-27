# C_IslandsInfo

- **Present in:** Forever, Retail
- **Namespace:** `C_IslandsInfo` (functions are called as `C_IslandsInfo.Name(...)`)
- **Blizzard system name(s):** IslandsInfo
- **Source file(s):** `IslandsInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ISLAND_AZERITE_GAIN](#island_azerite_gain) | ✓ | ✓ | · | · | · |

### ISLAND_AZERITE_GAIN

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `amount` | `number` |  |
| `gainedByPlayer` | `bool` |  |
| `factionIndex` | `number` |  |
| `gainedBy` | `WOWGUID` |  |
| `gainedFrom` | `WOWGUID` |  |

Flags: `SynchronousEvent`
