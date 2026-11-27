# C_UIColor

- **Present in:** all flavors
- **Namespace:** `C_UIColor` (functions are called as `C_UIColor.Name(...)`)
- **Blizzard system name(s):** UIColor
- **Source file(s):** `UIColorDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetColors](#c_uicolorgetcolors) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_UIColor.GetColors

**Versions:** all flavors `[FRETM]`

```lua
colors = C_UIColor.GetColors()
```

| Return | Type | Notes |
|---|---|---|
| `colors` | [`DBColorExport[]`](UIColorShared.md#dbcolorexport) |  |
