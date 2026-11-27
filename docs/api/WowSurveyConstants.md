# WowSurveyConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** WowSurveyConstants
- **Source file(s):** `WowSurveyConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### SurveyDeliveryFlags

Lua: `Enum.SurveyDeliveryFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `None` | 0 |
| `EncounterSucccessOnly` | 1 |
| `PvPRatedOnly` | 2 |
| `PvPUnratedOnly` | 4 |
| `PvPWinOnly` | 8 |
| `PvPLossOnly` | 16 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `None` | 0 |
| `EncounterSucccessOnly` | 1 |

### SurveyDeliveryMoment

Lua: `Enum.SurveyDeliveryMoment`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `Login` | 0 |
| `ProfessionTable` | 1 |
| `QuestTurnIn` | 2 |
| `ChestLooted` | 3 |
| `MythicPlusCompleted` | 4 |
| `EncounterEnd` | 5 |
| `AchievementCompleted` | 6 |
| `BattlegroundEnd` | 7 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Login` | 0 |
| `ProfessionTable` | 1 |
| `QuestTurnIn` | 2 |
| `ChestLooted` | 3 |
| `MythicPlusCompleted` | 4 |
| `EncounterEnd` | 5 |
