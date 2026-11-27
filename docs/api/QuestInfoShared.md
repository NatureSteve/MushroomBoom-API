# QuestInfoShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** QuestInfoShared
- **Source file(s):** `QuestInfoSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### QuestClassification

Lua: `Enum.QuestClassification`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Important` | 0 |
| `Legendary` | 1 |
| `Campaign` | 2 |
| `Calling` | 3 |
| `Meta` | 4 |
| `Recurring` | 5 |
| `Questline` | 6 |
| `Normal` | 7 |
| `BonusObjective` | 8 |
| `Threat` | 9 |
| `WorldQuest` | 10 |

### QuestPOIMapInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `childDepth` | `number?` |  |
| `questTagType` | [`QuestTagType?`](QuestConstants.md#questtagtype) |  |
| `questID` | `number` |  |
| `numObjectives` | `number` |  |
| `mapID` | `number` |  |
| `x` | `number` |  |
| `y` | `number` |  |
| `isQuestStart` | `bool` |  |
| `isDaily` | `bool` |  |
| `isCombatAllyQuest` | `bool` |  |
| `isMeta` | `bool` |  |
| `inProgress` | `bool` |  |
| `isMapIndicatorQuest` | `bool` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `childDepth` | `number?` |  |
| `questTagType` | [`QuestTagType?`](QuestConstants.md#questtagtype) |  |
| `questID` | `number` |  |
| `numObjectives` | `number` |  |
| `mapID` | `number` |  |
| `x` | `number` |  |
| `y` | `number` |  |
| `isQuestStart` | `bool` |  |
| `isDaily` | `bool` |  |
| `isCombatAllyQuest` | `bool` |  |
| `isMeta` | `bool` |  |
| `inProgress` | `bool` |  |
