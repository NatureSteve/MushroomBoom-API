# C_CinematicList

- **Present in:** Retail
- **Namespace:** `C_CinematicList` (functions are called as `C_CinematicList.Name(...)`)
- **Blizzard system name(s):** CinematicList
- **Source file(s):** `CinematicListDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetUICinematicList](#c_cinematiclistgetuicinematiclist) | ◦ | · | · | · |

### C_CinematicList.GetUICinematicList

**Versions:** none (also listed in Blizzard's export for Retail, but not found in that client's function dump, so treat it as unavailable there) `[r---]`

```lua
cinematics = C_CinematicList.GetUICinematicList()
```

| Return | Type | Notes |
|---|---|---|
| `cinematics` | [`UICinematic[]`](#uicinematic) |  |

## Types (enums, structures, constants)

### UICinematic

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `expansion` | `number` |  |
| `movieIDs` | `number[]` |  |
| `buttonUpAtlas` | `textureAtlas` |  |
| `buttonDownAtlas` | `textureAtlas` |  |
| `title` | `string?` |  |
| `disableAutoPlay` | `bool` |  |
| `orderID` | `number` |  |
