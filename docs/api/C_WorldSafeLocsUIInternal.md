# C_WorldSafeLocsUIInternal

- **Present in:** Forever, Retail
- **Namespace:** `C_WorldSafeLocsUIInternal` (functions are called as `C_WorldSafeLocsUIInternal.Name(...)`)
- **Blizzard system name(s):** WorldSafeLocsUIInternal
- **Source file(s):** `WorldSafeLocsUIInternalDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetWorldSafeLocs](#c_worldsafelocsuiinternalgetworldsafelocs) | ◦ | ◦ | · | · | · |

### C_WorldSafeLocsUIInternal.GetWorldSafeLocs

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
worldSafeLocs = C_WorldSafeLocsUIInternal.GetWorldSafeLocs()
```

| Return | Type | Notes |
|---|---|---|
| `worldSafeLocs` | [`WorldSafeLocInfo[]`](#worldsafelocinfo) |  |

## Types (enums, structures, constants)

### WorldSafeLocInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `continent` | `number` |  |
| `loc` | `vector3 (Vector3DMixin)` |  |
| `facing` | `number` |  |
