# QuestRewards

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** QuestRewards
- **Source file(s):** `QuestRewardsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### QuestRewardCurrencyInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `texture` | `fileID` |  |
| `name` | `cstring` |  |
| `currencyID` | `number` |  |
| `quality` | `number` |  |
| `baseRewardAmount` | `number` |  |
| `bonusRewardAmount` | `number` |  |
| `totalRewardAmount` | `number` |  |
| `questRewardContextFlags` | [`QuestRewardContextFlags?`](QuestConstants.md#questrewardcontextflags) |  |

### QuestRewardReputationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |
| `rewardAmount` | `number` |  |

### QuestRewardSpellInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `texture` | `fileID` |  |
| `name` | `cstring` |  |
| `garrFollowerID` | `number?` |  |
| `isTradeskill` | `bool` |  |
| `isSpellLearned` | `bool` |  |
| `hideSpellLearnText` | `bool` |  |
| `isBoostSpell` | `bool` |  |
| `genericUnlock` | `bool` |  |
| `type` | [`QuestCompleteSpellType`](QuestConstants.md#questcompletespelltype) |  |
