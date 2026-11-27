# C_PvP

- **Present in:** all flavors
- **Namespace:** `C_PvP` (functions are called as `C_PvP.Name(...)`)
- **Blizzard system name(s):** PvpInfo
- **Source file(s):** `PvpInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ArePvpTalentsUnlocked](#c_pvparepvptalentsunlocked) | ✓ | ✓ | · | · | · |
| [AreTrainingGroundsEnabled](#c_pvparetraininggroundsenabled) | ✓ | ✓ | · | · | · |
| [CanDisplayDeaths](#c_pvpcandisplaydeaths) | ✓ | ✓ | · | · | · |
| [CanDisplayHonorableKills](#c_pvpcandisplayhonorablekills) | ✓ | ✓ | · | · | · |
| [CanPlayerUseRatedPVPUI](#c_pvpcanplayeruseratedpvpui) | ✓ | ✓ | · | · | · |
| [CanPlayerUseTrainingGroundsUI](#c_pvpcanplayerusetraininggroundsui) | ✓ | ✓ | · | · | · |
| [CanSurrenderArena](#c_pvpcansurrenderarena) | ✓ | ✓ | ✓ | ✓ | · |
| [CanToggleWarMode](#c_pvpcantogglewarmode) | ✓ | ✓ | · | · | · |
| [CanToggleWarModeInArea](#c_pvpcantogglewarmodeinarea) | ✓ | ✓ | · | · | · |
| [ClearLocklistMap](#c_pvpclearlocklistmap) | · | · | ✓ | ✓ | ✓ |
| [DoesMatchOutcomeAffectRating](#c_pvpdoesmatchoutcomeaffectrating) | ✓ | ✓ | · | · | · |
| [GetActiveBrawlInfo](#c_pvpgetactivebrawlinfo) | ✓ | ✓ | · | · | · |
| [GetActiveMatchBracket](#c_pvpgetactivematchbracket) | ✓ | ✓ | · | · | · |
| [GetActiveMatchDuration](#c_pvpgetactivematchduration) | ✓ | ✓ | · | · | · |
| [GetActiveMatchState](#c_pvpgetactivematchstate) | ✓ | ✓ | · | · | · |
| [GetActiveMatchWinner](#c_pvpgetactivematchwinner) | ✓ | ✓ | · | · | · |
| [GetArenaCrowdControlDuration](#c_pvpgetarenacrowdcontrolduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetArenaCrowdControlInfo](#c_pvpgetarenacrowdcontrolinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetArenaOpponentSpec](#c_pvpgetarenaopponentspec) | ◦ | ◦ | · | · | · |
| [GetArenaRewards](#c_pvpgetarenarewards) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetArenaSkirmishRewards](#c_pvpgetarenaskirmishrewards) | ✓ | ✓ | · | · | · |
| [GetAssignedSpecForBattlefieldQueue](#c_pvpgetassignedspecforbattlefieldqueue) | ✓ | ✓ | · | · | · |
| [GetAvailableBrawlInfo](#c_pvpgetavailablebrawlinfo) | ✓ | ✓ | · | · | · |
| [GetBattlefieldFlagPosition](#c_pvpgetbattlefieldflagposition) | ✓ | ✓ | · | · | · |
| [GetBattlefieldVehicleInfo](#c_pvpgetbattlefieldvehicleinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBattlefieldVehicles](#c_pvpgetbattlefieldvehicles) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBattlegroundInfo](#c_pvpgetbattlegroundinfo) | ✓ | ✓ | · | · | · |
| [GetBrawlRewards](#c_pvpgetbrawlrewards) | ✓ | ✓ | · | · | · |
| [GetBrawlSoloRBGMinItemLevel](#c_pvpgetbrawlsolorbgminitemlevel) | ✓ | ✓ | · | · | · |
| [GetCustomVictoryStatID](#c_pvpgetcustomvictorystatid) | ✓ | ✓ | · | · | · |
| [GetGlobalPvpScalingInfoForSpecID](#c_pvpgetglobalpvpscalinginfoforspecid) | ✓ | ✓ | · | · | · |
| [GetHolidayBGInfo](#c_pvpgetholidaybginfo) | · | · | ✓ | ✓ | ✓ |
| [GetHolidayBGLossRewards](#c_pvpgetholidaybglossrewards) | · | · | ✓ | ✓ | ✓ |
| [GetHolidayBGRewards](#c_pvpgetholidaybgrewards) | · | · | ✓ | ✓ | ✓ |
| [GetHonorRewardInfo](#c_pvpgethonorrewardinfo) | ✓ | ✓ | · | · | · |
| [GetLevelUpBattlegrounds](#c_pvpgetlevelupbattlegrounds) | ✓ | ✓ | · | · | · |
| [GetLocklistMap](#c_pvpgetlocklistmap) | · | · | ✓ | ✓ | ✓ |
| [GetLocklistMapName](#c_pvpgetlocklistmapname) | · | · | ✓ | ✓ | ✓ |
| [GetMatchPVPStatColumn](#c_pvpgetmatchpvpstatcolumn) | ✓ | ✓ | · | · | · |
| [GetMatchPVPStatColumns](#c_pvpgetmatchpvpstatcolumns) | ✓ | ✓ | · | · | · |
| [GetNextHonorLevelForReward](#c_pvpgetnexthonorlevelforreward) | ✓ | ✓ | · | · | · |
| [GetOutdoorPvPWaitTime](#c_pvpgetoutdoorpvpwaittime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPVPActiveMatchPersonalRatedInfo](#c_pvpgetpvpactivematchpersonalratedinfo) | ✓ | ✓ | · | · | · |
| [GetPVPActiveRatedMatchDeserterPenalty](#c_pvpgetpvpactiveratedmatchdeserterpenalty) | ✓ | ✓ | · | · | · |
| [GetPVPSeasonRewardAchievementID](#c_pvpgetpvpseasonrewardachievementid) | ✓ | ✓ | · | · | · |
| [GetPersonalRatedBGBlitzSpecStats](#c_pvpgetpersonalratedbgblitzspecstats) | ✓ | ✓ | · | · | · |
| [GetPersonalRatedSoloShuffleSpecStats](#c_pvpgetpersonalratedsoloshufflespecstats) | ✓ | ✓ | · | · | · |
| [GetPostMatchCurrencyRewards](#c_pvpgetpostmatchcurrencyrewards) | ✓ | ✓ | · | · | · |
| [GetPostMatchItemRewards](#c_pvpgetpostmatchitemrewards) | ✓ | ✓ | · | · | · |
| [GetPvpTalentsUnlockedLevel](#c_pvpgetpvptalentsunlockedlevel) | ✓ | ✓ | · | · | · |
| [GetPvpTierID](#c_pvpgetpvptierid) | ✓ | ✓ | · | · | · |
| [GetPvpTierInfo](#c_pvpgetpvptierinfo) | ✓ | ✓ | · | · | · |
| [GetRandomBGInfo](#c_pvpgetrandombginfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRandomBGLossRewards](#c_pvpgetrandombglossrewards) | · | · | ✓ | ✓ | ✓ |
| [GetRandomBGRewards](#c_pvpgetrandombgrewards) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRandomEpicBGInfo](#c_pvpgetrandomepicbginfo) | ✓ | ✓ | · | · | · |
| [GetRandomEpicBGRewards](#c_pvpgetrandomepicbgrewards) | ✓ | ✓ | · | · | · |
| [GetRandomTrainingGroundArenaRewards](#c_pvpgetrandomtraininggroundarenarewards) | ✓ | ✓ | · | · | · |
| [GetRandomTrainingGroundBGRewards](#c_pvpgetrandomtraininggroundbgrewards) | ✓ | ✓ | · | · | · |
| [GetRatedBGRewards](#c_pvpgetratedbgrewards) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRatedSoloRBGMinItemLevel](#c_pvpgetratedsolorbgminitemlevel) | ✓ | ✓ | · | · | · |
| [GetRatedSoloRBGRewards](#c_pvpgetratedsolorbgrewards) | ✓ | ✓ | · | · | · |
| [GetRatedSoloShuffleMinItemLevel](#c_pvpgetratedsoloshuffleminitemlevel) | ✓ | ✓ | · | · | · |
| [GetRatedSoloShuffleRewards](#c_pvpgetratedsoloshufflerewards) | ✓ | ✓ | · | · | · |
| [GetRewardItemLevelsByTierEnum](#c_pvpgetrewarditemlevelsbytierenum) | ✓ | ✓ | · | · | · |
| [GetScoreInfo](#c_pvpgetscoreinfo) | ✓ | ✓ | · | · | · |
| [GetScoreInfoByPlayerGuid](#c_pvpgetscoreinfobyplayerguid) | ✓ | ✓ | · | · | · |
| [GetSeasonBestInfo](#c_pvpgetseasonbestinfo) | ✓ | ✓ | · | · | · |
| [GetSelectedBattlefieldIndex](#c_pvpgetselectedbattlefieldindex) | · | · | ✓ | ✓ | ✓ |
| [GetSkirmishInfo](#c_pvpgetskirmishinfo) | ✓ | ✓ | · | · | · |
| [GetSpecialEventBrawlInfo](#c_pvpgetspecialeventbrawlinfo) | ✓ | ✓ | · | · | · |
| [GetTeamInfo](#c_pvpgetteaminfo) | ✓ | ✓ | · | · | · |
| [GetTrainingGrounds](#c_pvpgettraininggrounds) | ✓ | ✓ | · | · | · |
| [GetUIDisplaySeason](#c_pvpgetuidisplayseason) | ✓ | ✓ | · | · | · |
| [GetWarModeRewardBonus](#c_pvpgetwarmoderewardbonus) | ✓ | ✓ | · | · | · |
| [GetWarModeRewardBonusDefault](#c_pvpgetwarmoderewardbonusdefault) | ✓ | ✓ | · | · | · |
| [GetWeeklyChestInfo](#c_pvpgetweeklychestinfo) | ✓ | ✓ | · | · | · |
| [GetWorldPVPAreaInfo](#c_pvpgetworldpvpareainfo) | · | · | ✓ | ✓ | ✓ |
| [GetWorldPvPWaitTime](#c_pvpgetworldpvpwaittime) | · | · | ✓ | ✓ | ✓ |
| [GetZonePVPInfo](#c_pvpgetzonepvpinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasArenaSkirmishWinToday](#c_pvphasarenaskirmishwintoday) | ✓ | ✓ | · | · | · |
| [HasMatchStarted](#c_pvphasmatchstarted) | ✓ | ✓ | · | · | · |
| [HasRandomTrainingGroundArenaWinToday](#c_pvphasrandomtraininggroundarenawintoday) | ✓ | ✓ | · | · | · |
| [HasRandomTrainingGroundBGWinToday](#c_pvphasrandomtraininggroundbgwintoday) | ✓ | ✓ | · | · | · |
| [IsActiveBattlefield](#c_pvpisactivebattlefield) | ✓ | ✓ | · | · | · |
| [IsActiveMatchRegistered](#c_pvpisactivematchregistered) | ✓ | ✓ | · | · | · |
| [IsArena](#c_pvpisarena) | ✓ | ✓ | · | · | · |
| [IsBattleground](#c_pvpisbattleground) | ✓ | ✓ | · | · | · |
| [IsBattlegroundEnlistmentBonusActive](#c_pvpisbattlegroundenlistmentbonusactive) | ✓ | ✓ | · | · | · |
| [IsBrawlSoloRBG](#c_pvpisbrawlsolorbg) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsBrawlSoloShuffle](#c_pvpisbrawlsoloshuffle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInBrawl](#c_pvpisinbrawl) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInRatedMatchWithDeserterPenalty](#c_pvpisinratedmatchwithdeserterpenalty) | ✓ | ✓ | · | · | · |
| [IsMatchActive](#c_pvpismatchactive) | ✓ | ✓ | · | · | · |
| [IsMatchComplete](#c_pvpismatchcomplete) | ✓ | ✓ | · | · | · |
| [IsMatchConsideredArena](#c_pvpismatchconsideredarena) | ✓ | ✓ | · | · | · |
| [IsMatchFactional](#c_pvpismatchfactional) | ✓ | ✓ | · | · | · |
| [IsPVPMap](#c_pvpispvpmap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRatedArena](#c_pvpisratedarena) | ✓ | ✓ | · | · | · |
| [IsRatedBattleground](#c_pvpisratedbattleground) | ✓ | ✓ | · | · | · |
| [IsRatedMap](#c_pvpisratedmap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRatedSoloRBG](#c_pvpisratedsolorbg) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRatedSoloShuffle](#c_pvpisratedsoloshuffle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSoloRBG](#c_pvpissolorbg) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSoloShuffle](#c_pvpissoloshuffle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSubZonePVPPOI](#c_pvpissubzonepvppoi) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsTrainingGroundsArena](#c_pvpistraininggroundsarena) | ✓ | ✓ | · | · | · |
| [IsTrainingGroundsBG](#c_pvpistraininggroundsbg) | ✓ | ✓ | · | · | · |
| [IsWarModeActive](#c_pvpiswarmodeactive) | ✓ | ✓ | · | · | · |
| [IsWarModeDesired](#c_pvpiswarmodedesired) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsWarModeFeatureEnabled](#c_pvpiswarmodefeatureenabled) | ✓ | ✓ | · | · | · |
| [JoinBattlefield](#c_pvpjoinbattlefield) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [JoinBrawl](#c_pvpjoinbrawl) | ✓ | ✓ | · | · | · |
| [JoinRandomTrainingGroundArena](#c_pvpjoinrandomtraininggroundarena) | ✓ | ✓ | · | · | · |
| [JoinRandomTrainingGroundBG](#c_pvpjoinrandomtraininggroundbg) | ✓ | ✓ | · | · | · |
| [JoinRatedBGBlitz](#c_pvpjoinratedbgblitz) | ✓ | ✓ | · | · | · |
| [JoinTrainingGround](#c_pvpjointrainingground) | ✓ | ✓ | · | · | · |
| [RequestCrowdControlSpell](#c_pvprequestcrowdcontrolspell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetLocklistMap](#c_pvpsetlocklistmap) | · | · | ✓ | ✓ | ✓ |
| [SetPVP](#c_pvpsetpvp) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSelectedBattlefieldByIndex](#c_pvpsetselectedbattlefieldbyindex) | · | · | ✓ | ✓ | ✓ |
| [SetWarModeDesired](#c_pvpsetwarmodedesired) | ✓ | ✓ | · | · | · |
| [StartSoloRBGWarGameByName](#c_pvpstartsolorbgwargamebyname) | ✓ | ✓ | · | · | · |
| [StartSpectatorSoloRBGWarGame](#c_pvpstartspectatorsolorbgwargame) | ✓ | ✓ | · | · | · |
| [TogglePVP](#c_pvptogglepvp) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ToggleWarMode](#c_pvptogglewarmode) | ✓ | ✓ | · | · | · |

### C_PvP.ArePvpTalentsUnlocked

**Versions:** Forever, Retail `[FR---]`

```lua
arePvpTalentsUnlocked = C_PvP.ArePvpTalentsUnlocked()
```

| Return | Type | Notes |
|---|---|---|
| `arePvpTalentsUnlocked` | `bool` |  |

### C_PvP.AreTrainingGroundsEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
areTrainingGroundsEnabled = C_PvP.AreTrainingGroundsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `areTrainingGroundsEnabled` | `bool` |  |

### C_PvP.CanDisplayDeaths

**Versions:** Forever, Retail `[FR---]`

```lua
canDisplay = C_PvP.CanDisplayDeaths()
```

| Return | Type | Notes |
|---|---|---|
| `canDisplay` | `bool` |  |

### C_PvP.CanDisplayHonorableKills

**Versions:** Forever, Retail `[FR---]`

```lua
canDisplay = C_PvP.CanDisplayHonorableKills()
```

| Return | Type | Notes |
|---|---|---|
| `canDisplay` | `bool` |  |

### C_PvP.CanPlayerUseRatedPVPUI

**Versions:** Forever, Retail `[FR---]`

```lua
canUse, failureReason = C_PvP.CanPlayerUseRatedPVPUI()
```

| Return | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_PvP.CanPlayerUseTrainingGroundsUI

**Versions:** Forever, Retail `[FR---]`

```lua
canUseTrainingGroundsUI, failureReason = C_PvP.CanPlayerUseTrainingGroundsUI()
```

| Return | Type | Notes |
|---|---|---|
| `canUseTrainingGroundsUI` | `bool` |  |
| `failureReason` | `string` |  |

### C_PvP.CanSurrenderArena

**Versions:** Forever, Retail, Era, TBC `[FRET-]`

```lua
CanSurrenderArena = C_PvP.CanSurrenderArena()
```

| Return | Type | Notes |
|---|---|---|
| `CanSurrenderArena` | `bool` |  |

### C_PvP.CanToggleWarMode

**Versions:** Forever, Retail `[FR---]`

```lua
canTogglePvP = C_PvP.CanToggleWarMode(toggle)
```

| Argument | Type | Notes |
|---|---|---|
| `toggle` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `canTogglePvP` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.CanToggleWarModeInArea

**Versions:** Forever, Retail `[FR---]`

```lua
canTogglePvPInArea = C_PvP.CanToggleWarModeInArea()
```

| Return | Type | Notes |
|---|---|---|
| `canTogglePvPInArea` | `bool` |  |

### C_PvP.ClearLocklistMap

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_PvP.ClearLocklistMap(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

### C_PvP.DoesMatchOutcomeAffectRating

**Versions:** Forever, Retail `[FR---]`

```lua
doesAffect = C_PvP.DoesMatchOutcomeAffectRating()
```

| Return | Type | Notes |
|---|---|---|
| `doesAffect` | `bool` |  |

### C_PvP.GetActiveBrawlInfo

**Versions:** Forever, Retail `[FR---]`

```lua
brawlInfo = C_PvP.GetActiveBrawlInfo()
```

| Return | Type | Notes |
|---|---|---|
| `brawlInfo` | [`PvpBrawlInfo?`](#pvpbrawlinfo) |  |

### C_PvP.GetActiveMatchBracket

**Versions:** Forever, Retail `[FR---]`

```lua
bracket = C_PvP.GetActiveMatchBracket()
```

| Return | Type | Notes |
|---|---|---|
| `bracket` | `number` |  |

### C_PvP.GetActiveMatchDuration

**Versions:** Forever, Retail `[FR---]`

```lua
seconds = C_PvP.GetActiveMatchDuration()
```

| Return | Type | Notes |
|---|---|---|
| `seconds` | `time_t` |  |

### C_PvP.GetActiveMatchState

**Versions:** Forever, Retail `[FR---]`

```lua
state = C_PvP.GetActiveMatchState()
```

| Return | Type | Notes |
|---|---|---|
| `state` | [`PvPMatchState`](#pvpmatchstate) |  |

### C_PvP.GetActiveMatchWinner

**Versions:** Forever, Retail `[FR---]`

```lua
winner = C_PvP.GetActiveMatchWinner()
```

| Return | Type | Notes |
|---|---|---|
| `winner` | `number` |  |

### C_PvP.GetArenaCrowdControlDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = C_PvP.GetArenaCrowdControlDuration(playerToken)
```

| Argument | Type | Notes |
|---|---|---|
| `playerToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetArenaCrowdControlInfo

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
spellID, startTime, duration = C_PvP.GetArenaCrowdControlInfo(playerToken)
```

| Argument | Type | Notes |
|---|---|---|
| `playerToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |

Flags: `MayReturnNothing`, `SecretWhenLossOfControlInfoRestricted`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
spellID, itemID, startTime, duration = C_PvP.GetArenaCrowdControlInfo(playerToken)
```

| Argument | Type | Notes |
|---|---|---|
| `playerToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `itemID` | `number` |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |

Flags: `MayReturnNothing`

### C_PvP.GetArenaOpponentSpec

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
specializationID, gender = C_PvP.GetArenaOpponentSpec(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `specializationID` | `number` |  |
| `gender` | `number` |  |

Flags: `MayReturnNothing`, `Namespace=`, `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetArenaRewards

**Versions:** all flavors `[FRETM]`

```lua
honor, experience, itemRewards, currencyRewards, roleShortageBonus = C_PvP.GetArenaRewards(teamSize)
```

| Argument | Type | Notes |
|---|---|---|
| `teamSize` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetArenaSkirmishRewards

**Versions:** Forever, Retail `[FR---]`

```lua
honor, experience, itemRewards, currencyRewards, roleShortageBonus = C_PvP.GetArenaSkirmishRewards()
```

| Return | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |

### C_PvP.GetAssignedSpecForBattlefieldQueue

**Versions:** Forever, Retail `[FR---]`

```lua
specializationID = C_PvP.GetAssignedSpecForBattlefieldQueue(queueID)
```

| Argument | Type | Notes |
|---|---|---|
| `queueID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `specializationID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetAvailableBrawlInfo

**Versions:** Forever, Retail `[FR---]`

```lua
brawlInfo = C_PvP.GetAvailableBrawlInfo()
```

> If nil is returned, PVP_BRAWL_INFO_UPDATED event will be sent when the data is ready.

| Return | Type | Notes |
|---|---|---|
| `brawlInfo` | [`PvpBrawlInfo?`](#pvpbrawlinfo) |  |

### C_PvP.GetBattlefieldFlagPosition

**Versions:** Forever, Retail `[FR---]`

```lua
uiPosx, uiPosy, flagTexture = C_PvP.GetBattlefieldFlagPosition(flagIndex, uiMapId)
```

| Argument | Type | Notes |
|---|---|---|
| `flagIndex` | `luaIndex` |  |
| `uiMapId` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `uiPosx` | `number?` |  |
| `uiPosy` | `number?` |  |
| `flagTexture` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetBattlefieldVehicleInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_PvP.GetBattlefieldVehicleInfo(vehicleIndex, uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `vehicleIndex` | `luaIndex` |  |
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`BattlefieldVehicleInfo`](#battlefieldvehicleinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetBattlefieldVehicles

**Versions:** all flavors `[FRETM]`

```lua
vehicles = C_PvP.GetBattlefieldVehicles(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `vehicles` | [`BattlefieldVehicleInfo[]`](#battlefieldvehicleinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetBattlegroundInfo

**Versions:** Forever, Retail `[FR---]`

```lua
battlegroundInfo = C_PvP.GetBattlegroundInfo(battlegroundIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `battlegroundIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `battlegroundInfo` | [`BattlegroundInfo?`](#battlegroundinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetBrawlRewards

**Versions:** Forever, Retail `[FR---]`

```lua
honor, experience, itemRewards, currencyRewards, roleShortageBonus, hasWon = C_PvP.GetBrawlRewards(brawlType)
```

| Argument | Type | Notes |
|---|---|---|
| `brawlType` | [`BrawlType`](#brawltype) |  |

| Return | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |
| `hasWon` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetBrawlSoloRBGMinItemLevel

**Versions:** Forever, Retail `[FR---]`

```lua
minItemLevel = C_PvP.GetBrawlSoloRBGMinItemLevel()
```

| Return | Type | Notes |
|---|---|---|
| `minItemLevel` | `number` |  |

### C_PvP.GetCustomVictoryStatID

**Versions:** Forever, Retail `[FR---]`

```lua
statID = C_PvP.GetCustomVictoryStatID()
```

| Return | Type | Notes |
|---|---|---|
| `statID` | `number` |  |

### C_PvP.GetGlobalPvpScalingInfoForSpecID

**Versions:** Forever, Retail `[FR---]`

```lua
pvpScalingData = C_PvP.GetGlobalPvpScalingInfoForSpecID(specializationID)
```

| Argument | Type | Notes |
|---|---|---|
| `specializationID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `pvpScalingData` | [`PvpScalingData[]`](#pvpscalingdata) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetHolidayBGInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
info = C_PvP.GetHolidayBGInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`RandomBGInfo`](#randombginfo) |  |

### C_PvP.GetHolidayBGLossRewards

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
honor, experience, itemRewards, currencyRewards, roleShortageBonus = C_PvP.GetHolidayBGLossRewards()
```

| Return | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |

### C_PvP.GetHolidayBGRewards

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
honor, experience, itemRewards, currencyRewards, roleShortageBonus = C_PvP.GetHolidayBGRewards()
```

| Return | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |

### C_PvP.GetHonorRewardInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_PvP.GetHonorRewardInfo(honorLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `honorLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`HonorRewardInfo?`](#honorrewardinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetLevelUpBattlegrounds

**Versions:** Forever, Retail `[FR---]`

```lua
battlefields = C_PvP.GetLevelUpBattlegrounds(level)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `battlefields` | [`LevelUpBattlegroundInfo[]`](#levelupbattlegroundinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetLocklistMap

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
mapID = C_PvP.GetLocklistMap(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

### C_PvP.GetLocklistMapName

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
mapName = C_PvP.GetLocklistMapName(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `mapName` | `cstring` |  |

### C_PvP.GetMatchPVPStatColumn

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_PvP.GetMatchPVPStatColumn(pvpStatID)
```

| Argument | Type | Notes |
|---|---|---|
| `pvpStatID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`MatchPVPStatColumn?`](#matchpvpstatcolumn) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetMatchPVPStatColumns

**Versions:** Forever, Retail `[FR---]`

```lua
columns = C_PvP.GetMatchPVPStatColumns()
```

| Return | Type | Notes |
|---|---|---|
| `columns` | [`MatchPVPStatColumn[]`](#matchpvpstatcolumn) |  |

### C_PvP.GetNextHonorLevelForReward

**Versions:** Forever, Retail `[FR---]`

```lua
nextHonorLevelWithReward = C_PvP.GetNextHonorLevelForReward(honorLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `honorLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `nextHonorLevelWithReward` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetOutdoorPvPWaitTime

**Versions:** all flavors `[FRETM]`

```lua
pvpWaitTime = C_PvP.GetOutdoorPvPWaitTime(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `pvpWaitTime` | `time_t` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetPVPActiveMatchPersonalRatedInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_PvP.GetPVPActiveMatchPersonalRatedInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`PVPPersonalRatedInfo?`](#pvppersonalratedinfo) |  |

### C_PvP.GetPVPActiveRatedMatchDeserterPenalty

**Versions:** Forever, Retail `[FR---]`

```lua
deserterPenalty = C_PvP.GetPVPActiveRatedMatchDeserterPenalty()
```

| Return | Type | Notes |
|---|---|---|
| `deserterPenalty` | [`RatedMatchDeserterPenalty?`](#ratedmatchdeserterpenalty) |  |

### C_PvP.GetPVPSeasonRewardAchievementID

**Versions:** Forever, Retail `[FR---]`

```lua
achievementID = C_PvP.GetPVPSeasonRewardAchievementID()
```

| Return | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

Flags: `MayReturnNothing`

### C_PvP.GetPersonalRatedBGBlitzSpecStats

**Versions:** Forever, Retail `[FR---]`

```lua
specStats = C_PvP.GetPersonalRatedBGBlitzSpecStats()
```

| Return | Type | Notes |
|---|---|---|
| `specStats` | [`RatedBGBlitzSpecStats?`](#ratedbgblitzspecstats) |  |

### C_PvP.GetPersonalRatedSoloShuffleSpecStats

**Versions:** Forever, Retail `[FR---]`

```lua
specStats = C_PvP.GetPersonalRatedSoloShuffleSpecStats()
```

| Return | Type | Notes |
|---|---|---|
| `specStats` | [`RatedSoloShuffleSpecStats?`](#ratedsoloshufflespecstats) |  |

### C_PvP.GetPostMatchCurrencyRewards

**Versions:** Forever, Retail `[FR---]`

```lua
rewards = C_PvP.GetPostMatchCurrencyRewards()
```

| Return | Type | Notes |
|---|---|---|
| `rewards` | [`PVPPostMatchCurrencyReward[]`](#pvppostmatchcurrencyreward) |  |

### C_PvP.GetPostMatchItemRewards

**Versions:** Forever, Retail `[FR---]`

```lua
rewards = C_PvP.GetPostMatchItemRewards()
```

| Return | Type | Notes |
|---|---|---|
| `rewards` | [`PVPPostMatchItemReward[]`](#pvppostmatchitemreward) |  |

### C_PvP.GetPvpTalentsUnlockedLevel

**Versions:** Forever, Retail `[FR---]`

```lua
unlockLevel = C_PvP.GetPvpTalentsUnlockedLevel()
```

| Return | Type | Notes |
|---|---|---|
| `unlockLevel` | `number` |  |

### C_PvP.GetPvpTierID

**Versions:** Forever, Retail `[FR---]`

```lua
id = C_PvP.GetPvpTierID(tierEnum, bracketEnum)
```

| Argument | Type | Notes |
|---|---|---|
| `tierEnum` | `number` |  |
| `bracketEnum` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `id` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetPvpTierInfo

**Versions:** Forever, Retail `[FR---]`

```lua
pvpTierInfo = C_PvP.GetPvpTierInfo(tierID)
```

| Argument | Type | Notes |
|---|---|---|
| `tierID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `pvpTierInfo` | [`PvpTierInfo?`](#pvptierinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetRandomBGInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_PvP.GetRandomBGInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`RandomBGInfo`](#randombginfo) |  |

### C_PvP.GetRandomBGLossRewards

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
honor, experience, itemRewards, currencyRewards, roleShortageBonus = C_PvP.GetRandomBGLossRewards()
```

| Return | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |

### C_PvP.GetRandomBGRewards

**Versions:** all flavors `[FRETM]`

```lua
honor, experience, itemRewards, currencyRewards, roleShortageBonus = C_PvP.GetRandomBGRewards()
```

| Return | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |

### C_PvP.GetRandomEpicBGInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_PvP.GetRandomEpicBGInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`RandomBGInfo`](#randombginfo) |  |

### C_PvP.GetRandomEpicBGRewards

**Versions:** Forever, Retail `[FR---]`

```lua
honor, experience, itemRewards, currencyRewards, roleShortageBonus = C_PvP.GetRandomEpicBGRewards()
```

| Return | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |

### C_PvP.GetRandomTrainingGroundArenaRewards

**Versions:** Forever, Retail `[FR---]`

```lua
honor, experience, itemRewards, currencyRewards, roleShortageBonus = C_PvP.GetRandomTrainingGroundArenaRewards()
```

| Return | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |

### C_PvP.GetRandomTrainingGroundBGRewards

**Versions:** Forever, Retail `[FR---]`

```lua
honor, experience, itemRewards, currencyRewards, roleShortageBonus = C_PvP.GetRandomTrainingGroundBGRewards()
```

| Return | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |

### C_PvP.GetRatedBGRewards

**Versions:** all flavors `[FRETM]`

```lua
honor, experience, itemRewards, currencyRewards, roleShortageBonus = C_PvP.GetRatedBGRewards()
```

| Return | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |

### C_PvP.GetRatedSoloRBGMinItemLevel

**Versions:** Forever, Retail `[FR---]`

```lua
minItemLevel = C_PvP.GetRatedSoloRBGMinItemLevel()
```

| Return | Type | Notes |
|---|---|---|
| `minItemLevel` | `number` |  |

### C_PvP.GetRatedSoloRBGRewards

**Versions:** Forever, Retail `[FR---]`

```lua
honor, experience, itemRewards, currencyRewards, roleShortageBonus = C_PvP.GetRatedSoloRBGRewards()
```

| Return | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |

### C_PvP.GetRatedSoloShuffleMinItemLevel

**Versions:** Forever, Retail `[FR---]`

```lua
minItemLevel = C_PvP.GetRatedSoloShuffleMinItemLevel()
```

| Return | Type | Notes |
|---|---|---|
| `minItemLevel` | `number` |  |

### C_PvP.GetRatedSoloShuffleRewards

**Versions:** Forever, Retail `[FR---]`

```lua
honor, experience, itemRewards, currencyRewards, roleShortageBonus = C_PvP.GetRatedSoloShuffleRewards()
```

| Return | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |

### C_PvP.GetRewardItemLevelsByTierEnum

**Versions:** Forever, Retail `[FR---]`

```lua
activityItemLevel, weeklyItemLevel = C_PvP.GetRewardItemLevelsByTierEnum(pvpTierEnum)
```

| Argument | Type | Notes |
|---|---|---|
| `pvpTierEnum` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `activityItemLevel` | `number` |  |
| `weeklyItemLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetScoreInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_PvP.GetScoreInfo(offsetIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`PVPScoreInfo?`](#pvpscoreinfo) |  |

Flags: `SecretInActivePvPMatch`, `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetScoreInfoByPlayerGuid

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_PvP.GetScoreInfoByPlayerGuid(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`PVPScoreInfo?`](#pvpscoreinfo) |  |

Flags: `SecretInActivePvPMatch`, `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetSeasonBestInfo

**Versions:** Forever, Retail `[FR---]`

```lua
tierID, nextTierID = C_PvP.GetSeasonBestInfo()
```

| Return | Type | Notes |
|---|---|---|
| `tierID` | `number` |  |
| `nextTierID` | `number?` |  |

### C_PvP.GetSelectedBattlefieldIndex

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
index = C_PvP.GetSelectedBattlefieldIndex()
```

| Return | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

### C_PvP.GetSkirmishInfo

**Versions:** Forever, Retail `[FR---]`

```lua
battlemasterListInfo = C_PvP.GetSkirmishInfo(pvpBracket)
```

| Argument | Type | Notes |
|---|---|---|
| `pvpBracket` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `battlemasterListInfo` | [`BattlemasterListInfo`](#battlemasterlistinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetSpecialEventBrawlInfo

**Versions:** Forever, Retail `[FR---]`

```lua
brawlInfo = C_PvP.GetSpecialEventBrawlInfo()
```

| Return | Type | Notes |
|---|---|---|
| `brawlInfo` | [`PvpBrawlInfo?`](#pvpbrawlinfo) |  |

### C_PvP.GetTeamInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_PvP.GetTeamInfo(factionIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`PVPTeamInfo?`](#pvpteaminfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetTrainingGrounds

**Versions:** Forever, Retail `[FR---]`

```lua
trainingGrounds = C_PvP.GetTrainingGrounds()
```

| Return | Type | Notes |
|---|---|---|
| `trainingGrounds` | [`BattlegroundInfo[]`](#battlegroundinfo) |  |

### C_PvP.GetUIDisplaySeason

**Versions:** Forever, Retail `[FR---]`

```lua
uiDisplaySeason = C_PvP.GetUIDisplaySeason()
```

| Return | Type | Notes |
|---|---|---|
| `uiDisplaySeason` | `number` |  |

### C_PvP.GetWarModeRewardBonus

**Versions:** Forever, Retail `[FR---]`

```lua
rewardBonus = C_PvP.GetWarModeRewardBonus()
```

| Return | Type | Notes |
|---|---|---|
| `rewardBonus` | `number` |  |

### C_PvP.GetWarModeRewardBonusDefault

**Versions:** Forever, Retail `[FR---]`

```lua
defaultBonus = C_PvP.GetWarModeRewardBonusDefault()
```

| Return | Type | Notes |
|---|---|---|
| `defaultBonus` | `number` |  |

### C_PvP.GetWeeklyChestInfo

**Versions:** Forever, Retail `[FR---]`

```lua
rewardAchieved, lastWeekRewardAchieved, lastWeekRewardClaimed, pvpTierMaxFromWins = C_PvP.GetWeeklyChestInfo()
```

| Return | Type | Notes |
|---|---|---|
| `rewardAchieved` | `bool` |  |
| `lastWeekRewardAchieved` | `bool` |  |
| `lastWeekRewardClaimed` | `bool` |  |
| `pvpTierMaxFromWins` | `number` |  |

### C_PvP.GetWorldPVPAreaInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
info = C_PvP.GetWorldPVPAreaInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`WorldPVPBattlegroundInfo`](#worldpvpbattlegroundinfo) |  |

### C_PvP.GetWorldPvPWaitTime

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
pvpWaitTime = C_PvP.GetWorldPvPWaitTime(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `pvpWaitTime` | `time_t` |  |

### C_PvP.GetZonePVPInfo

**Versions:** all flavors `[FRETM]`

```lua
pvpType, isSubZonePvP, factionName = C_PvP.GetZonePVPInfo()
```

| Return | Type | Notes |
|---|---|---|
| `pvpType` | `cstring` |  |
| `isSubZonePvP` | `bool` |  |
| `factionName` | `cstring?` |  |

Flags: `MayReturnNothing`

### C_PvP.HasArenaSkirmishWinToday

**Versions:** Forever, Retail `[FR---]`

```lua
hasArenaSkirmishWinToday = C_PvP.HasArenaSkirmishWinToday()
```

| Return | Type | Notes |
|---|---|---|
| `hasArenaSkirmishWinToday` | `bool` |  |

### C_PvP.HasMatchStarted

**Versions:** Forever, Retail `[FR---]`

```lua
hasStarted = C_PvP.HasMatchStarted()
```

> Returns true if a match is either active or complete.

| Return | Type | Notes |
|---|---|---|
| `hasStarted` | `bool` |  |

### C_PvP.HasRandomTrainingGroundArenaWinToday

**Versions:** Forever, Retail `[FR---]`

```lua
hasRandomTrainingGroundArenaWinToday = C_PvP.HasRandomTrainingGroundArenaWinToday()
```

| Return | Type | Notes |
|---|---|---|
| `hasRandomTrainingGroundArenaWinToday` | `bool` |  |

### C_PvP.HasRandomTrainingGroundBGWinToday

**Versions:** Forever, Retail `[FR---]`

```lua
hasRandomTrainingGroundBGWinToday = C_PvP.HasRandomTrainingGroundBGWinToday()
```

| Return | Type | Notes |
|---|---|---|
| `hasRandomTrainingGroundBGWinToday` | `bool` |  |

### C_PvP.IsActiveBattlefield

**Versions:** Forever, Retail `[FR---]`

```lua
isActiveBattlefield = C_PvP.IsActiveBattlefield()
```

| Return | Type | Notes |
|---|---|---|
| `isActiveBattlefield` | `bool` |  |

### C_PvP.IsActiveMatchRegistered

**Versions:** Forever, Retail `[FR---]`

```lua
registered = C_PvP.IsActiveMatchRegistered()
```

| Return | Type | Notes |
|---|---|---|
| `registered` | `bool` |  |

### C_PvP.IsArena

**Versions:** Forever, Retail `[FR---]`

```lua
isArena = C_PvP.IsArena()
```

| Return | Type | Notes |
|---|---|---|
| `isArena` | `bool` |  |

### C_PvP.IsBattleground

**Versions:** Forever, Retail `[FR---]`

```lua
isBattleground = C_PvP.IsBattleground()
```

| Return | Type | Notes |
|---|---|---|
| `isBattleground` | `bool` |  |

### C_PvP.IsBattlegroundEnlistmentBonusActive

**Versions:** Forever, Retail `[FR---]`

```lua
battlegroundActive, brawlActive = C_PvP.IsBattlegroundEnlistmentBonusActive()
```

| Return | Type | Notes |
|---|---|---|
| `battlegroundActive` | `bool` |  |
| `brawlActive` | `bool` |  |

### C_PvP.IsBrawlSoloRBG

**Versions:** all flavors `[FRETM]`

```lua
isBrawlSoloRBG = C_PvP.IsBrawlSoloRBG()
```

| Return | Type | Notes |
|---|---|---|
| `isBrawlSoloRBG` | `bool` |  |

### C_PvP.IsBrawlSoloShuffle

**Versions:** all flavors `[FRETM]`

```lua
isBrawlSoloShuffle = C_PvP.IsBrawlSoloShuffle()
```

| Return | Type | Notes |
|---|---|---|
| `isBrawlSoloShuffle` | `bool` |  |

### C_PvP.IsInBrawl

**Versions:** all flavors `[FRETM]`

```lua
isInBrawl = C_PvP.IsInBrawl()
```

| Return | Type | Notes |
|---|---|---|
| `isInBrawl` | `bool` |  |

### C_PvP.IsInRatedMatchWithDeserterPenalty

**Versions:** Forever, Retail `[FR---]`

```lua
isInRatedMatchWithDeserterPenalty = C_PvP.IsInRatedMatchWithDeserterPenalty()
```

| Return | Type | Notes |
|---|---|---|
| `isInRatedMatchWithDeserterPenalty` | `bool` |  |

### C_PvP.IsMatchActive

**Versions:** Forever, Retail `[FR---]`

```lua
isActive = C_PvP.IsMatchActive()
```

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### C_PvP.IsMatchComplete

**Versions:** Forever, Retail `[FR---]`

```lua
isComplete = C_PvP.IsMatchComplete()
```

| Return | Type | Notes |
|---|---|---|
| `isComplete` | `bool` |  |

### C_PvP.IsMatchConsideredArena

**Versions:** Forever, Retail `[FR---]`

```lua
asArena = C_PvP.IsMatchConsideredArena()
```

| Return | Type | Notes |
|---|---|---|
| `asArena` | `bool` |  |

### C_PvP.IsMatchFactional

**Versions:** Forever, Retail `[FR---]`

```lua
isFactional = C_PvP.IsMatchFactional()
```

| Return | Type | Notes |
|---|---|---|
| `isFactional` | `bool` |  |

### C_PvP.IsPVPMap

**Versions:** all flavors `[FRETM]`

```lua
isPVPMap = C_PvP.IsPVPMap()
```

| Return | Type | Notes |
|---|---|---|
| `isPVPMap` | `bool` |  |

### C_PvP.IsRatedArena

**Versions:** Forever, Retail `[FR---]`

```lua
isRatedArena = C_PvP.IsRatedArena()
```

| Return | Type | Notes |
|---|---|---|
| `isRatedArena` | `bool` |  |

### C_PvP.IsRatedBattleground

**Versions:** Forever, Retail `[FR---]`

```lua
isRatedBattleground = C_PvP.IsRatedBattleground()
```

| Return | Type | Notes |
|---|---|---|
| `isRatedBattleground` | `bool` |  |

### C_PvP.IsRatedMap

**Versions:** all flavors `[FRETM]`

```lua
isRatedMap = C_PvP.IsRatedMap()
```

| Return | Type | Notes |
|---|---|---|
| `isRatedMap` | `bool` |  |

### C_PvP.IsRatedSoloRBG

**Versions:** all flavors `[FRETM]`

```lua
isRatedSoloRBG = C_PvP.IsRatedSoloRBG()
```

| Return | Type | Notes |
|---|---|---|
| `isRatedSoloRBG` | `bool` |  |

### C_PvP.IsRatedSoloShuffle

**Versions:** all flavors `[FRETM]`

```lua
isRatedSoloShuffle = C_PvP.IsRatedSoloShuffle()
```

| Return | Type | Notes |
|---|---|---|
| `isRatedSoloShuffle` | `bool` |  |

### C_PvP.IsSoloRBG

**Versions:** all flavors `[FRETM]`

```lua
isSoloRBG = C_PvP.IsSoloRBG()
```

| Return | Type | Notes |
|---|---|---|
| `isSoloRBG` | `bool` |  |

### C_PvP.IsSoloShuffle

**Versions:** all flavors `[FRETM]`

```lua
isSoloShuffle = C_PvP.IsSoloShuffle()
```

| Return | Type | Notes |
|---|---|---|
| `isSoloShuffle` | `bool` |  |

### C_PvP.IsSubZonePVPPOI

**Versions:** all flavors `[FRETM]`

```lua
result = C_PvP.IsSubZonePVPPOI()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_PvP.IsTrainingGroundsArena

**Versions:** Forever, Retail `[FR---]`

```lua
isTrainingGroundsArena = C_PvP.IsTrainingGroundsArena(lfgDungeonsID)
```

| Argument | Type | Notes |
|---|---|---|
| `lfgDungeonsID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isTrainingGroundsArena` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.IsTrainingGroundsBG

**Versions:** Forever, Retail `[FR---]`

```lua
isTrainingGroundsBG = C_PvP.IsTrainingGroundsBG(lfgDungeonsID)
```

| Argument | Type | Notes |
|---|---|---|
| `lfgDungeonsID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isTrainingGroundsBG` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.IsWarModeActive

**Versions:** Forever, Retail `[FR---]`

```lua
warModeActive = C_PvP.IsWarModeActive()
```

| Return | Type | Notes |
|---|---|---|
| `warModeActive` | `bool` |  |

### C_PvP.IsWarModeDesired

**Versions:** all flavors `[FRETM]`

```lua
warModeDesired = C_PvP.IsWarModeDesired()
```

| Return | Type | Notes |
|---|---|---|
| `warModeDesired` | `bool` |  |

### C_PvP.IsWarModeFeatureEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
warModeEnabled = C_PvP.IsWarModeFeatureEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `warModeEnabled` | `bool` |  |

### C_PvP.JoinBattlefield

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
C_PvP.JoinBattlefield(battlemasterListId)
```

| Argument | Type | Notes |
|---|---|---|
| `battlemasterListId` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
C_PvP.JoinBattlefield(battlemasterListId, joinAsGroup?, instanceIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `battlemasterListId` | `number` |  |
| `joinAsGroup` | `bool?` |  |
| `instanceIndex` | `luaIndex?` |  |

Flags: `HasRestrictions`

### C_PvP.JoinBrawl

**Versions:** Forever, Retail `[FR---]`

```lua
C_PvP.JoinBrawl(isSpecialBrawl)
```

| Argument | Type | Notes |
|---|---|---|
| `isSpecialBrawl` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.JoinRandomTrainingGroundArena

**Versions:** Forever, Retail `[FR---]`

```lua
C_PvP.JoinRandomTrainingGroundArena()
```

### C_PvP.JoinRandomTrainingGroundBG

**Versions:** Forever, Retail `[FR---]`

```lua
C_PvP.JoinRandomTrainingGroundBG()
```

### C_PvP.JoinRatedBGBlitz

**Versions:** Forever, Retail `[FR---]`

```lua
C_PvP.JoinRatedBGBlitz()
```

### C_PvP.JoinTrainingGround

**Versions:** Forever, Retail `[FR---]`

```lua
C_PvP.JoinTrainingGround(trainingGroundID)
```

| Argument | Type | Notes |
|---|---|---|
| `trainingGroundID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.RequestCrowdControlSpell

**Versions:** all flavors `[FRETM]`

```lua
C_PvP.RequestCrowdControlSpell(playerToken)
```

| Argument | Type | Notes |
|---|---|---|
| `playerToken` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.SetLocklistMap

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_PvP.SetLocklistMap(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

### C_PvP.SetPVP

**Versions:** all flavors `[FRETM]`

```lua
C_PvP.SetPVP(enablePVP)
```

| Argument | Type | Notes |
|---|---|---|
| `enablePVP` | `bool` | default `False` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PvP.SetSelectedBattlefieldByIndex

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_PvP.SetSelectedBattlefieldByIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

### C_PvP.SetWarModeDesired

**Versions:** Forever, Retail `[FR---]`

```lua
C_PvP.SetWarModeDesired(warModeDesired)
```

| Argument | Type | Notes |
|---|---|---|
| `warModeDesired` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PvP.StartSoloRBGWarGameByName

**Versions:** Forever, Retail `[FR---]`

```lua
success = C_PvP.StartSoloRBGWarGameByName(args)
```

| Argument | Type | Notes |
|---|---|---|
| `args` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.StartSpectatorSoloRBGWarGame

**Versions:** Forever, Retail `[FR---]`

```lua
success = C_PvP.StartSpectatorSoloRBGWarGame(opaqueID1, opaqueID2, specifiedMap, tournamentRules)
```

| Argument | Type | Notes |
|---|---|---|
| `opaqueID1` | `number` |  |
| `opaqueID2` | `number` |  |
| `specifiedMap` | `cstring` |  |
| `tournamentRules` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.TogglePVP

**Versions:** all flavors `[FRETM]`

```lua
C_PvP.TogglePVP()
```

Flags: `HasRestrictions`

### C_PvP.ToggleWarMode

**Versions:** Forever, Retail `[FR---]`

```lua
C_PvP.ToggleWarMode()
```

Flags: `HasRestrictions`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ARENA_OPPONENT_UPDATE](#arena_opponent_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ARENA_PREP_OPPONENT_SPECIALIZATIONS](#arena_prep_opponent_specializations) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ARENA_REGISTRAR_CLOSED](#arena_registrar_closed) | · | · | ✓ | ✓ | ✓ |
| [ARENA_REGISTRAR_SHOW](#arena_registrar_show) | · | · | ✓ | ✓ | ✓ |
| [ARENA_REGISTRAR_UPDATE](#arena_registrar_update) | · | · | ✓ | ✓ | ✓ |
| [ARENA_SEASON_WORLD_STATE](#arena_season_world_state) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ARENA_TEAM_INVITE_REQUEST](#arena_team_invite_request) | · | · | ✓ | ✓ | ✓ |
| [ARENA_TEAM_ROSTER_UPDATE](#arena_team_roster_update) | · | · | ✓ | ✓ | ✓ |
| [ARENA_TEAM_UPDATE](#arena_team_update) | · | · | ✓ | ✓ | ✓ |
| [BATTLEFIELDS_CLOSED](#battlefields_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BATTLEFIELDS_SHOW](#battlefields_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BATTLEFIELD_AUTO_QUEUE](#battlefield_auto_queue) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BATTLEFIELD_AUTO_QUEUE_EJECT](#battlefield_auto_queue_eject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BATTLEFIELD_QUEUE_TIMEOUT](#battlefield_queue_timeout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BATTLEGROUND_OBJECTIVES_UPDATE](#battleground_objectives_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BATTLEGROUND_POINTS_UPDATE](#battleground_points_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GDF_SIM_COMPLETE](#gdf_sim_complete) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HONOR_LEVEL_UPDATE](#honor_level_update) | ✓ | ✓ | · | · | · |
| [NOTIFY_PVP_AFK_RESULT](#notify_pvp_afk_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_ENTERING_BATTLEGROUND](#player_entering_battleground) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_JOINED_PVP_MATCH](#player_joined_pvp_match) | ✓ | ✓ | · | · | · |
| [PLAYER_PVP_FLAG_CHANGED](#player_pvp_flag_changed) | ✓ | · | · | · | · |
| [POST_MATCH_CURRENCY_REWARD_UPDATE](#post_match_currency_reward_update) | ✓ | ✓ | · | · | · |
| [POST_MATCH_ITEM_REWARD_UPDATE](#post_match_item_reward_update) | ✓ | ✓ | · | · | · |
| [PVPQUEUE_ANYWHERE_SHOW](#pvpqueue_anywhere_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PVPQUEUE_ANYWHERE_UPDATE_AVAILABLE](#pvpqueue_anywhere_update_available) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PVP_BRAWL_INFO_UPDATED](#pvp_brawl_info_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PVP_MATCH_ACTIVE](#pvp_match_active) | ✓ | ✓ | · | · | · |
| [PVP_MATCH_COMPLETE](#pvp_match_complete) | ✓ | ✓ | · | · | · |
| [PVP_MATCH_INACTIVE](#pvp_match_inactive) | ✓ | ✓ | · | · | · |
| [PVP_MATCH_STATE_CHANGED](#pvp_match_state_changed) | ✓ | ✓ | · | · | · |
| [PVP_RATED_STATS_UPDATE](#pvp_rated_stats_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PVP_REWARDS_UPDATE](#pvp_rewards_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PVP_ROLE_POPUP_HIDE](#pvp_role_popup_hide) | ✓ | ✓ | · | · | · |
| [PVP_ROLE_POPUP_SHOW](#pvp_role_popup_show) | ✓ | ✓ | · | · | · |
| [PVP_ROLE_UPDATE](#pvp_role_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PVP_SPECIAL_EVENT_INFO_UPDATED](#pvp_special_event_info_updated) | ✓ | ✓ | · | · | · |
| [PVP_TYPES_ENABLED](#pvp_types_enabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PVP_VEHICLE_INFO_UPDATED](#pvp_vehicle_info_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PVP_WORLDSTATE_UPDATE](#pvp_worldstate_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAINING_GROUNDS_ENABLED_STATUS_UPDATED](#training_grounds_enabled_status_updated) | ✓ | ✓ | · | · | · |
| [UPDATE_ACTIVE_BATTLEFIELD](#update_active_battlefield) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_BATTLEFIELD_SCORE](#update_battlefield_score) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_BATTLEFIELD_STATUS](#update_battlefield_status) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WARGAME_INVITE_SENT](#wargame_invite_sent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WARGAME_REQUESTED](#wargame_requested) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WARGAME_REQUEST_RESPONSE](#wargame_request_response) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WAR_MODE_STATUS_UPDATE](#war_mode_status_update) | ✓ | ✓ | · | · | · |
| [WORLD_PVP_QUEUE](#world_pvp_queue) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ARENA_OPPONENT_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitToken` | `cstring` |  |
| `updateReason` | `cstring` |  |

Flags: `SynchronousEvent`

### ARENA_PREP_OPPONENT_SPECIALIZATIONS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ARENA_REGISTRAR_CLOSED

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### ARENA_REGISTRAR_SHOW

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### ARENA_REGISTRAR_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### ARENA_SEASON_WORLD_STATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ARENA_TEAM_INVITE_REQUEST

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `inviter` | `cstring` |  |
| `teamName` | `cstring` |  |

Flags: `SynchronousEvent`

### ARENA_TEAM_ROSTER_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `allowQuery` | `bool?` |  |

Flags: `SynchronousEvent`

### ARENA_TEAM_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### BATTLEFIELDS_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BATTLEFIELDS_SHOW

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isArena` | `bool?` |  |
| `battleMasterListID` | `number?` |  |

Flags: `SynchronousEvent`

### BATTLEFIELD_AUTO_QUEUE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BATTLEFIELD_AUTO_QUEUE_EJECT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BATTLEFIELD_QUEUE_TIMEOUT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BATTLEGROUND_OBJECTIVES_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BATTLEGROUND_POINTS_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GDF_SIM_COMPLETE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HONOR_LEVEL_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `isHigherLevel` | `bool` |  |

Flags: `SynchronousEvent`

### NOTIFY_PVP_AFK_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `offender` | `cstring` |  |
| `numBlackMarksOnOffender` | `number` |  |
| `numPlayersIHaveReported` | `number` |  |

Flags: `SynchronousEvent`

### PLAYER_ENTERING_BATTLEGROUND

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_JOINED_PVP_MATCH

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_PVP_FLAG_CHANGED

**Versions:** Forever `[F----]`

| Payload | Type | Notes |
|---|---|---|
| `isPvpFlagged` | `bool` |  |

Flags: `SynchronousEvent`

### POST_MATCH_CURRENCY_REWARD_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `reward` | [`PVPPostMatchCurrencyReward`](#pvppostmatchcurrencyreward) |  |

Flags: `SynchronousEvent`

### POST_MATCH_ITEM_REWARD_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PVPQUEUE_ANYWHERE_SHOW

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PVPQUEUE_ANYWHERE_UPDATE_AVAILABLE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PVP_BRAWL_INFO_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PVP_MATCH_ACTIVE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PVP_MATCH_COMPLETE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `winner` | `number` |  |
| `duration` | `time_t` |  |

Flags: `SynchronousEvent`

### PVP_MATCH_INACTIVE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PVP_MATCH_STATE_CHANGED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PVP_RATED_STATS_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PVP_REWARDS_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PVP_ROLE_POPUP_HIDE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `readyCheckInfo` | [`PvpReadyCheckInfo?`](#pvpreadycheckinfo) |  |

Flags: `SynchronousEvent`

### PVP_ROLE_POPUP_SHOW

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `readyCheckInfo` | [`PvpReadyCheckInfo`](#pvpreadycheckinfo) |  |

Flags: `SynchronousEvent`

### PVP_ROLE_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PVP_SPECIAL_EVENT_INFO_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PVP_TYPES_ENABLED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `wargameBattlegrounds` | `bool` |  |
| `ratedBattlegrounds` | `bool` |  |
| `ratedArenas` | `bool` |  |
| `ratedSoloShuffle` | `bool` |  |
| `ratedBGBlitz` | `bool` |  |

Flags: `SynchronousEvent`

### PVP_VEHICLE_INFO_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### PVP_WORLDSTATE_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRAINING_GROUNDS_ENABLED_STATUS_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_ACTIVE_BATTLEFIELD

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_BATTLEFIELD_SCORE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_BATTLEFIELD_STATUS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `battleFieldIndex` | `number` |  |

Flags: `SynchronousEvent`

### WARGAME_INVITE_SENT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### WARGAME_REQUESTED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `opposingPartyMemberName` | `cstring` |  |
| `battlegroundName` | `cstring` |  |
| `timeoutSeconds` | `time_t` |  |
| `tournamentRules` | `bool` |  |

Flags: `SynchronousEvent`

### WARGAME_REQUEST_RESPONSE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `responderGUID` | `WOWGUID` |  |
| `responderName` | `cstring?` |  |
| `accepted` | `bool` |  |

Flags: `SynchronousEvent`

### WAR_MODE_STATUS_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `warModeEnabled` | `bool` |  |

Flags: `SynchronousEvent`

### WORLD_PVP_QUEUE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### BattlefieldCurrencyReward

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `quantity` | `number` |  |

### BattlefieldItemReward

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `texture` | `fileID` |  |
| `quantity` | `number` |  |

### BattlefieldRewards

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |
| `roleShortageBonus` | [`RoleShortageReward?`](#roleshortagereward) |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | [`BattlefieldItemReward[]?`](#battlefielditemreward) |  |
| `currencyRewards` | [`BattlefieldCurrencyReward[]?`](#battlefieldcurrencyreward) |  |

### BattlefieldVehicleInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |
| `name` | `cstring` |  |
| `isOccupied` | `bool` |  |
| `atlas` | `textureAtlas` |  |
| `textureWidth` | `number` |  |
| `textureHeight` | `number` |  |
| `facing` | `number` |  |
| `isPlayer` | `bool` |  |
| `isAlive` | `bool` |  |
| `shouldDrawBelowPlayerBlips` | `bool` |  |

### BattlegroundInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `icon` | `fileID?` |  |
| `gameType` | `cstring` |  |
| `shortDescription` | `cstring` |  |
| `longDescription` | `cstring` |  |
| `mapDescription` | `cstring` |  |
| `maxPlayers` | `number` |  |
| `battlegroundID` | `number?` |  |
| `lfgDungeonID` | `number?` |  |
| `mapID` | `number?` |  |
| `isHoliday` | `bool` |  |
| `isRandom` | `bool` |  |
| `canEnter` | `bool` |  |
| `isTrainingGround` | `bool` |  |

### BattlemasterListInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `matchmakingType` | [`PvPMatchmakingType`](PVPMgrConstants.md#pvpmatchmakingtype) |  |
| `minPlayers` | `number` |  |
| `maxPlayers` | `number` |  |
| `icon` | `fileID` |  |
| `longDescription` | `string` |  |
| `shortDescription` | `string` |  |

### BrawlType

Lua: `Enum.BrawlType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Battleground` | 1 |
| `Arena` | 2 |
| `LFG` | 3 |
| `SoloShuffle` | 4 |
| `SoloRbg` | 5 |

### HonorRewardInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `honorLevelName` | `string` |  |
| `badgeFileDataID` | `fileID` |  |
| `achievementRewardedID` | `number` |  |

### LevelUpBattlegroundInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `icon` | `fileID` |  |
| `name` | `string` |  |
| `isEpic` | `bool` |  |

### MatchPVPStatColumn

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `pvpStatID` | `number` |  |
| `columnHeaderID` | `number` |  |
| `orderIndex` | `number` |  |
| `name` | `string` |  |
| `tooltipTitle` | `string` |  |
| `tooltip` | `string` |  |

### PVPPersonalRatedInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `personalRating` | `number` |  |
| `bestSeasonRating` | `number` |  |
| `bestWeeklyRating` | `number` |  |
| `seasonPlayed` | `number` |  |
| `seasonWon` | `number` |  |
| `weeklyPlayed` | `number` |  |
| `weeklyWon` | `number` |  |
| `lastWeeksBestRating` | `number` |  |
| `hasWonBracketToday` | `bool` |  |
| `tier` | `number` |  |
| `ranking` | `number?` |  |
| `roundsSeasonPlayed` | `number` |  |
| `roundsSeasonWon` | `number` |  |
| `roundsWeeklyPlayed` | `number` |  |
| `roundsWeeklyWon` | `number` |  |

### PVPPostMatchCurrencyReward

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `currencyType` | `number` |  |
| `quantityChanged` | `number` |  |

### PVPPostMatchItemReward

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `type` | `string` |  |
| `link` | `string` |  |
| `quantity` | `number` |  |
| `specID` | `number` |  |
| `sex` | `number` |  |
| `isUpgraded` | `bool` |  |

### PVPScoreInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `killingBlows` | `number` |  |
| `honorableKills` | `number` |  |
| `deaths` | `number` |  |
| `honorGained` | `number` |  |
| `faction` | `number` | NeverSecret |
| `raceName` | `string` | NeverSecret |
| `gender` | `number` | NeverSecret |
| `className` | `string` | NeverSecret |
| `classToken` | `string` | NeverSecret |
| `damageDone` | `number` |  |
| `healingDone` | `number` |  |
| `rating` | `number` |  |
| `ratingChange` | `number` |  |
| `prematchMMR` | `number` |  |
| `mmrChange` | `number` |  |
| `postmatchMMR` | `number` |  |
| `talentSpec` | `string` |  |
| `honorLevel` | `number` | NeverSecret |
| `roleAssigned` | `number` |  |
| `stats` | [`PVPStatInfo[]`](#pvpstatinfo) |  |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `killingBlows` | `number` |  |
| `honorableKills` | `number` |  |
| `deaths` | `number` |  |
| `honorGained` | `number` |  |
| `faction` | `number` | NeverSecret |
| `raceName` | `string` | NeverSecret |
| `className` | `string` | NeverSecret |
| `classToken` | `string` | NeverSecret |
| `damageDone` | `number` |  |
| `healingDone` | `number` |  |
| `rating` | `number` |  |
| `ratingChange` | `number` |  |
| `prematchMMR` | `number` |  |
| `mmrChange` | `number` |  |
| `postmatchMMR` | `number` |  |
| `talentSpec` | `string` |  |
| `honorLevel` | `number` |  |
| `roleAssigned` | `number` |  |
| `stats` | [`PVPStatInfo[]`](#pvpstatinfo) |  |

### PVPStatInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `pvpStatID` | `number` | NeverSecret |
| `pvpStatValue` | `number` |  |
| `orderIndex` | `number` | NeverSecret |
| `name` | `string` | NeverSecret |
| `tooltip` | `string` | NeverSecret |
| `iconName` | `string` | NeverSecret |

### PVPTeamInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `size` | `number` |  |
| `rating` | `number` |  |
| `ratingNew` | `number` |  |
| `ratingMMR` | `number` |  |

### PvPMatchState

Lua: `Enum.PvPMatchState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Inactive` | 0 |
| `Waiting` | 1 |
| `StartUp` | 2 |
| `Engaged` | 3 |
| `PostRound` | 4 |
| `Complete` | 5 |

### PvpBrawlInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `brawlID` | `number` |  |
| `name` | `string` |  |
| `shortDescription` | `string` |  |
| `longDescription` | `string` |  |
| `canQueue` | `bool` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `groupsAllowed` | `bool` |  |
| `crossFactionAllowed` | `bool` | default `False` |
| `timeLeftUntilNextChange` | `number?` |  |
| `brawlType` | [`BrawlType`](#brawltype) |  |
| `mapNames` | `string[]` |  |
| `includesAllArenas` | `bool` | default `False` |
| `minItemLevel` | `number` | default `0` |
| `shouldHideRewardIcon` | `bool` | default `False` |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `brawlID` | `number` |  |
| `name` | `string` |  |
| `shortDescription` | `string` |  |
| `longDescription` | `string` |  |
| `active` | `bool` |  |
| `canQueue` | `bool` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `groupsAllowed` | `bool` |  |
| `crossFactionAllowed` | `bool` | default `False` |
| `timeLeftUntilNextChange` | `number?` |  |
| `lfgDungeonID` | `number` |  |
| `brawlType` | [`BrawlType`](#brawltype) |  |
| `mapNames` | `string[]` |  |
| `includesAllArenas` | `bool` | default `False` |
| `minItemLevel` | `number` | default `0` |
| `shouldHideRewardIcon` | `bool` | default `False` |

### PvpReadyCheckInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `roles` | [`PvpRoleQueueInfo[]`](#pvprolequeueinfo) |  |
| `numPlayersAccepted` | `number` |  |
| `numPlayersDeclined` | `number` |  |
| `totalNumPlayers` | `number` |  |

### PvpRoleQueueInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `role` | `cstring` |  |
| `totalRole` | `number` |  |
| `totalAccepted` | `number` |  |
| `totalDeclined` | `number` |  |

### PvpScalingData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `scalingDataID` | `number` |  |
| `specializationID` | `number` |  |
| `name` | `cstring` |  |
| `value` | `number` |  |

### PvpTierInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `descendRating` | `number` |  |
| `ascendRating` | `number` |  |
| `descendTier` | `number` |  |
| `ascendTier` | `number` |  |
| `pvpTierEnum` | `number` |  |
| `tierIconID` | `fileID` |  |

### RandomBGInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `canQueue` | `bool` |  |
| `bgID` | `number` |  |
| `bgIndex` | `luaIndex` |  |
| `hasRandomWinToday` | `bool` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `name` | `string` |  |

### RatedBGBlitzSpecStats

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `weeklyMostPlayedSpecID` | `number` |  |
| `weeklyMostPlayedSpecGames` | `number` |  |
| `seasonMostPlayedSpecID` | `number` |  |
| `seasonMostPlayedSpecGames` | `number` |  |

### RatedMatchDeserterPenalty

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `personalRatingChange` | `number` |  |
| `queuePenaltySpellID` | `number` |  |
| `queuePenaltyDuration` | `number` |  |

### RatedSoloShuffleSpecStats

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `weeklyMostPlayedSpecID` | `number` |  |
| `weeklyMostPlayedSpecRounds` | `number` |  |
| `seasonMostPlayedSpecID` | `number` |  |
| `seasonMostPlayedSpecRounds` | `number` |  |

### RoleShortageReward

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `validRoles` | `cstring[]` |  |
| `rewardSpellID` | `number` |  |
| `rewardItemID` | `number` |  |

### WorldPVPBattlegroundInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `bgID` | `number` |  |
| `name` | `string` |  |
| `isActive` | `bool` |  |
| `canQueue` | `bool` |  |
| `canEnter` | `bool` |  |
| `startTime` | `time_t` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
