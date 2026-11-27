# PlayerMentorshipConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PlayerMentorshipConstants
- **Source file(s):** `PlayerMentorshipConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### PlayerMentorshipApplicationResult

Lua: `Enum.PlayerMentorshipApplicationResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `AlreadyMentor` | 1 |
| `Ineligible` | 2 |

### PlayerMentorshipStatus

Lua: `Enum.PlayerMentorshipStatus`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Newcomer` | 1 |
| `Mentor` | 2 |
