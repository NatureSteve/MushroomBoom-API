# UITextureConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** UITextureConstants
- **Source file(s):** `UITextureConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### UITextureSliceData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `marginLeft` | `number` |  |
| `marginTop` | `number` |  |
| `marginRight` | `number` |  |
| `marginBottom` | `number` |  |
| `sliceMode` | [`UITextureSliceMode`](#uitextureslicemode) |  |

### UITextureSliceMargins

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `left` | `number` |  |
| `top` | `number` |  |
| `right` | `number` |  |
| `bottom` | `number` |  |

### UITextureSliceMode

Lua: `Enum.UITextureSliceMode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Stretched` | 0 |
| `Tiled` | 1 |
