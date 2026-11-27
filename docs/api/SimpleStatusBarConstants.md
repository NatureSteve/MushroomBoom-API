# SimpleStatusBarConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SimpleStatusBarConstants
- **Source file(s):** `SimpleStatusBarConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### StatusBarFillStyle

Lua: `Enum.StatusBarFillStyle`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Standard` | 0 |
| `StandardNoRangeFill` | 1 |
| `Center` | 2 |
| `Reverse` | 3 |

### StatusBarInterpolation

Lua: `Enum.StatusBarInterpolation`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Immediate` | 0 |
| `ExponentialEaseOut` | 1 |

### StatusBarRenderMode

Lua: `Enum.StatusBarRenderMode`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Linear` | 0 |
| `Radial` | 1 |

### StatusBarTimerDirection

Lua: `Enum.StatusBarTimerDirection`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `ElapsedTime` | 0 |
| `RemainingTime` | 1 |
