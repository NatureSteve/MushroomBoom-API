# AutoCompleteShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** AutoCompleteShared
- **Source file(s):** `AutoCompleteSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### AutoCompleteEntryFlag

Lua: `Enum.AutoCompleteEntryFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `InGroup` | 1 |
| `InGuild` | 2 |
| `Friend` | 4 |
| `Bnet` | 8 |
| `InteractedWith` | 16 |
| `Online` | 32 |
| `InAOI` | 64 |
| `AccountCharacter` | 128 |
| `RecentPlayer` | 256 |

### AutoCompletePriority

Lua: `Enum.AutoCompletePriority`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Other` | 0 |
| `Interacted` | 1 |
| `InGroup` | 2 |
| `Guild` | 3 |
| `Friend` | 4 |
| `AccountCharacter` | 5 |
| `AccountCharacterSameRealm` | 6 |
