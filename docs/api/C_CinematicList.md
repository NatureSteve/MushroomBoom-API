# C_CinematicList

- **Present in:** Forever, Retail
- **Namespace:** `C_CinematicList` (functions are called as `C_CinematicList.Name(...)`)
- **Blizzard system name(s):** CinematicList
- **Source file(s):** `CinematicListDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetUICinematicList](#c_cinematiclistgetuicinematiclist) | ◦ | ◦ | · | · | · |

### C_CinematicList.GetUICinematicList

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
cinematics = C_CinematicList.GetUICinematicList()
```

| Return | Type | Notes |
|---|---|---|
| `cinematics` | [`UICinematic[]`](#uicinematic) |  |

## Types (enums, structures, constants)

### UICinematic

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `expansion` | `number` |  |
| `movieIDs` | `number[]` |  |
| `buttonUpAtlas` | `textureAtlas` |  |
| `buttonDownAtlas` | `textureAtlas` |  |
| `title` | `string?` |  |
| `disableAutoPlay` | `bool` |  |
| `orderID` | `number` |  |
