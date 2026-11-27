# UIEventToastConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** UIEventToastConstants
- **Source file(s):** `UIEventToastConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### EventToastDisplayType

Lua: `Enum.EventToastDisplayType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `NormalSingleLine` | 0 |
| `NormalBlockText` | 1 |
| `NormalTitleAndSubTitle` | 2 |
| `NormalTextWithIcon` | 3 |
| `LargeTextWithIcon` | 4 |
| `NormalTextWithIconAndRarity` | 5 |
| `Scenario` | 6 |
| `ChallengeMode` | 7 |
| `ScenarioClickExpand` | 8 |
| `WeeklyRewardUnlock` | 9 |
| `WeeklyRewardUpgrade` | 10 |
| `FlightpointDiscovered` | 11 |
| `CapstoneUnlocked` | 12 |
| `SingleLineWithIcon` | 13 |
| `Scoreboard` | 14 |
| `HouseUpgradeAvailable` | 15 |

### EventToastEventType

Lua: `Enum.EventToastEventType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `LevelUp` | 0 |
| `LevelUpSpell` | 1 |
| `LevelUpDungeon` | 2 |
| `LevelUpRaid` | 3 |
| `LevelUpPvP` | 4 |
| `PetBattleNewAbility` | 5 |
| `PetBattleFinalRound` | 6 |
| `PetBattleCapture` | 7 |
| `BattlePetLevelChanged` | 8 |
| `BattlePetLevelUpAbility` | 9 |
| `QuestBossEmote` | 10 |
| `MythicPlusWeeklyRecord` | 11 |
| `QuestTurnedIn` | 12 |
| `WorldStateChange` | 13 |
| `Scenario` | 14 |
| `LevelUpOther` | 15 |
| `PlayerAuraAdded` | 16 |
| `PlayerAuraRemoved` | 17 |
| `SpellScript` | 18 |
| `CriteriaUpdated` | 19 |
| `PvPTierUpdate` | 20 |
| `SpellLearned` | 21 |
| `TreasureItem` | 22 |
| `WeeklyRewardUnlock` | 23 |
| `WeeklyRewardUpgrade` | 24 |
| `FlightpointDiscovered` | 25 |
| `HouseUpgradeAvailable` | 26 |
| `RenownFactionLeveledUp` | 27 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `LevelUp` | 0 |
| `LevelUpSpell` | 1 |
| `LevelUpDungeon` | 2 |
| `LevelUpRaid` | 3 |
| `LevelUpPvP` | 4 |
| `PetBattleNewAbility` | 5 |
| `PetBattleFinalRound` | 6 |
| `PetBattleCapture` | 7 |
| `BattlePetLevelChanged` | 8 |
| `BattlePetLevelUpAbility` | 9 |
| `QuestBossEmote` | 10 |
| `MythicPlusWeeklyRecord` | 11 |
| `QuestTurnedIn` | 12 |
| `WorldStateChange` | 13 |
| `Scenario` | 14 |
| `LevelUpOther` | 15 |
| `PlayerAuraAdded` | 16 |
| `PlayerAuraRemoved` | 17 |
| `SpellScript` | 18 |
| `CriteriaUpdated` | 19 |
| `PvPTierUpdate` | 20 |
| `SpellLearned` | 21 |
| `TreasureItem` | 22 |
| `WeeklyRewardUnlock` | 23 |
| `WeeklyRewardUpgrade` | 24 |
| `FlightpointDiscovered` | 25 |
| `HouseUpgradeAvailable` | 26 |

### EventToastFlags

Lua: `Enum.EventToastFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DisableRightClickDismiss` | 1 |
