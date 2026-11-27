# TransformManipulatorConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** TransformManipulatorConstants
- **Source file(s):** `TransformManipulatorConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### TransformManipulatorAxis

Lua: `Enum.TransformManipulatorAxis`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `X` | 1 |
| `Y` | 2 |
| `Z` | 4 |

### TransformManipulatorControlState

Lua: `Enum.TransformManipulatorControlState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Default` | 0 |
| `Hidden` | 1 |
| `Dimmed` | 2 |
| `ExternallyHighlighted` | 3 |
| `Hovered` | 4 |
| `Selected` | 5 |
| `Moving` | 6 |

### TransformManipulatorDirection

Lua: `Enum.TransformManipulatorDirection`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Positive` | 0 |
| `Negative` | 1 |

### TransformManipulatorEvent

Lua: `Enum.TransformManipulatorEvent`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Start` | 0 |
| `Change` | 1 |
| `Complete` | 2 |
| `Cancel` | 3 |
| `Hover` | 4 |
| `MouseDown` | 5 |
| `MouseUp` | 6 |

### TransformManipulatorMode

Lua: `Enum.TransformManipulatorMode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Translate` | 0 |
| `Rotate` | 1 |
| `Scale` | 2 |
