# RestrictedActionsConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** RestrictedActionsConstants
- **Source file(s):** `RestrictedActionsConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### AddOnRestrictionState

Lua: `Enum.AddOnRestrictionState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Inactive` | 0 |
| `Activating` | 1 |
| `Active` | 2 |

### AddOnRestrictionType

Lua: `Enum.AddOnRestrictionType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Combat` | 0 |
| `Encounter` | 1 |
| `ChallengeMode` | 2 |
| `PvPMatch` | 3 |
| `Map` | 4 |
| `Chat` | 5 |
