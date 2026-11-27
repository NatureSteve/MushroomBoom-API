# UIShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** UIShared
- **Source file(s):** `UISharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### AnchorBinding

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `relativePoint` | `FramePoint` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

### FontStringScaleAnimationMode

Lua: `Enum.FontStringScaleAnimationMode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `FontSize` | 0 |
| `Vertex` | 1 |

### uiBoundsRect

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |
| `width` | `uiUnit` |  |
| `height` | `uiUnit` |  |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `IsProtectedFunction` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ | ✓ |
