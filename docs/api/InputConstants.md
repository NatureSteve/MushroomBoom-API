# InputConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** InputConstants
- **Source file(s):** `InputConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### InputContext

Lua: `Enum.InputContext`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Keyboard` | 1 |
| `Mouse` | 2 |
| `GamePad` | 3 |

### InputDeviceInterfaceType

Lua: `Enum.InputDeviceInterfaceType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Mkb` | 0 |
| `Gamepad` | 1 |
