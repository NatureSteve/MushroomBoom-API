# EncounterJournalConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** EncounterJournalConstants
- **Source file(s):** `EncounterJournalConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### JournalEncounterFlags

Lua: `Enum.JournalEncounterFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Obsolete` | 1 |
| `LimitDifficulties` | 2 |
| `AllianceOnly` | 4 |
| `HordeOnly` | 8 |
| `NoMap` | 16 |
| `InternalOnly` | 32 |
| `DoNotDisplayEncounter` | 64 |

### JournalEncounterIconFlags

Lua: `Enum.JournalEncounterIconFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Tank` | 1 |
| `Dps` | 2 |
| `Healer` | 4 |
| `Heroic` | 8 |
| `Deadly` | 16 |
| `Important` | 32 |
| `Interruptible` | 64 |
| `Magic` | 128 |
| `Curse` | 256 |
| `Poison` | 512 |
| `Disease` | 1024 |
| `Enrage` | 2048 |
| `Mythic` | 4096 |
| `Bleed` | 8192 |

### JournalEncounterItemFlags

Lua: `Enum.JournalEncounterItemFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Obsolete` | 1 |
| `LimitDifficulties` | 2 |
| `DisplayAsPerPlayerLoot` | 4 |
| `DisplayAsVeryRare` | 8 |
| `DisplayAsExtremelyRare` | 16 |

### JournalEncounterLocFlags

Lua: `Enum.JournalEncounterLocFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Primary` | 1 |

### JournalEncounterSecTypes

Lua: `Enum.JournalEncounterSecTypes`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Generic` | 0 |
| `Creature` | 1 |
| `Ability` | 2 |
| `Overview` | 3 |

### JournalEncounterSectionFlags

Lua: `Enum.JournalEncounterSectionFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `StartExpanded` | 1 |
| `LimitDifficulties` | 2 |

### JournalInstanceFlags

Lua: `Enum.JournalInstanceFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Timewalker` | 1 |
| `HideUserSelectableDifficulty` | 2 |
| `DoNotDisplayInstance` | 4 |

### JournalLinkTypes

Lua: `Enum.JournalLinkTypes`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Instance` | 0 |
| `Encounter` | 1 |
| `Section` | 2 |
| `Tier` | 3 |
