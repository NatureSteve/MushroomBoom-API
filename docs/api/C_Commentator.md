# C_Commentator

- **Present in:** all flavors
- **Namespace:** `C_Commentator` (functions are called as `C_Commentator.Name(...)`)
- **Blizzard system name(s):** CommentatorFrame
- **Source file(s):** `CommentatorFrameDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddPlayerOverrideName](#c_commentatoraddplayeroverridename) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AddTrackedDefensiveAuras](#c_commentatoraddtrackeddefensiveauras) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AddTrackedOffensiveAuras](#c_commentatoraddtrackedoffensiveauras) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AreTeamsSwapped](#c_commentatorareteamsswapped) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AssignPlayerToTeam](#c_commentatorassignplayertoteam) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AssignPlayersToTeam](#c_commentatorassignplayerstoteam) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AssignPlayersToTeamInCurrentInstance](#c_commentatorassignplayerstoteamincurrentinstance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanUseCommentatorCheats](#c_commentatorcanusecommentatorcheats) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearCameraTarget](#c_commentatorclearcameratarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearFollowTarget](#c_commentatorclearfollowtarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearLookAtTarget](#c_commentatorclearlookattarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EnterInstance](#c_commentatorenterinstance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ExitInstance](#c_commentatorexitinstance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FindSpectatedUnit](#c_commentatorfindspectatedunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FindTeamNameInCurrentInstance](#c_commentatorfindteamnameincurrentinstance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FindTeamNameInDirectory](#c_commentatorfindteamnameindirectory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FlushCommentatorHistory](#c_commentatorflushcommentatorhistory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FollowPlayer](#c_commentatorfollowplayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FollowUnit](#c_commentatorfollowunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ForceFollowTransition](#c_commentatorforcefollowtransition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAdditionalCameraWeight](#c_commentatorgetadditionalcameraweight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAdditionalCameraWeightByToken](#c_commentatorgetadditionalcameraweightbytoken) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllPlayerOverrideNames](#c_commentatorgetallplayeroverridenames) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCamera](#c_commentatorgetcamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCameraCollision](#c_commentatorgetcameracollision) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCameraPosition](#c_commentatorgetcameraposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCombatEventInfo](#c_commentatorgetcombateventinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCommentatorHistory](#c_commentatorgetcommentatorhistory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCommentatorMatchDataState](#c_commentatorgetcommentatormatchdatastate) | ✓ | ✓ | · | · | · |
| [GetCurrentMapID](#c_commentatorgetcurrentmapid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDampeningPercent](#c_commentatorgetdampeningpercent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDistanceBeforeForcedHorizontalConvergence](#c_commentatorgetdistancebeforeforcedhorizontalconvergence) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDurationToForceHorizontalConvergence](#c_commentatorgetdurationtoforcehorizontalconvergence) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetExcludeDistance](#c_commentatorgetexcludedistance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHardlockWeight](#c_commentatorgethardlockweight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHorizontalAngleThresholdToSmooth](#c_commentatorgethorizontalanglethresholdtosmooth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIndirectSpellID](#c_commentatorgetindirectspellid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInstanceInfo](#c_commentatorgetinstanceinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLookAtLerpAmount](#c_commentatorgetlookatlerpamount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapInfo](#c_commentatorgetmapinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMatchDuration](#c_commentatorgetmatchduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxNumPlayersPerTeam](#c_commentatorgetmaxnumplayersperteam) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxNumTeams](#c_commentatorgetmaxnumteams) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMode](#c_commentatorgetmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMsToHoldForHorizontalMovement](#c_commentatorgetmstoholdforhorizontalmovement) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMsToHoldForVerticalMovement](#c_commentatorgetmstoholdforverticalmovement) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMsToSmoothHorizontalChange](#c_commentatorgetmstosmoothhorizontalchange) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMsToSmoothVerticalChange](#c_commentatorgetmstosmoothverticalchange) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumMaps](#c_commentatorgetnummaps) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumPlayers](#c_commentatorgetnumplayers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOrCreateSeries](#c_commentatorgetorcreateseries) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerAuraInfo](#c_commentatorgetplayeraurainfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerAuraInfoByUnit](#c_commentatorgetplayeraurainfobyunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerCooldownInfo](#c_commentatorgetplayercooldowninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerCooldownInfoByUnit](#c_commentatorgetplayercooldowninfobyunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerCrowdControlInfo](#c_commentatorgetplayercrowdcontrolinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerCrowdControlInfoByUnit](#c_commentatorgetplayercrowdcontrolinfobyunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerData](#c_commentatorgetplayerdata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerFlagInfo](#c_commentatorgetplayerflaginfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerFlagInfoByUnit](#c_commentatorgetplayerflaginfobyunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerItemCooldownInfo](#c_commentatorgetplayeritemcooldowninfo) | ✓ | ✓ | · | · | · |
| [GetPlayerItemCooldownInfoByUnit](#c_commentatorgetplayeritemcooldowninfobyunit) | ✓ | ✓ | · | · | · |
| [GetPlayerOverrideName](#c_commentatorgetplayeroverridename) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerSpellCharges](#c_commentatorgetplayerspellcharges) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerSpellChargesByUnit](#c_commentatorgetplayerspellchargesbyunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPositionLerpAmount](#c_commentatorgetpositionlerpamount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSmoothFollowTransitioning](#c_commentatorgetsmoothfollowtransitioning) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSoftlockWeight](#c_commentatorgetsoftlockweight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpeedFactor](#c_commentatorgetspeedfactor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStartLocation](#c_commentatorgetstartlocation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTeamColor](#c_commentatorgetteamcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTeamColorByUnit](#c_commentatorgetteamcolorbyunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTimeLeftInMatch](#c_commentatorgettimeleftinmatch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTrackedSpellID](#c_commentatorgettrackedspellid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTrackedSpells](#c_commentatorgettrackedspells) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTrackedSpellsByUnit](#c_commentatorgettrackedspellsbyunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitData](#c_commentatorgetunitdata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetWargameInfo](#c_commentatorgetwargameinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasTrackedAuras](#c_commentatorhastrackedauras) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSmartCameraLocked](#c_commentatorissmartcameralocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpectating](#c_commentatorisspectating) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsTrackedDefensiveAura](#c_commentatoristrackeddefensiveaura) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsTrackedOffensiveAura](#c_commentatoristrackedoffensiveaura) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsTrackedSpell](#c_commentatoristrackedspell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsTrackedSpellByUnit](#c_commentatoristrackedspellbyunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsUsingSmartCamera](#c_commentatorisusingsmartcamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LookAtPlayer](#c_commentatorlookatplayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveAllOverrideNames](#c_commentatorremovealloverridenames) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemovePlayerOverrideName](#c_commentatorremoveplayeroverridename) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestPlayerCooldownInfo](#c_commentatorrequestplayercooldowninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetFoVTarget](#c_commentatorresetfovtarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetSeriesScores](#c_commentatorresetseriesscores) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetSettings](#c_commentatorresetsettings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetTrackedAuras](#c_commentatorresettrackedauras) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendAddonMessage](#c_commentatorsendaddonmessage) | ✓ | ✓ | · | · | · |
| [SendAddonMessageLogged](#c_commentatorsendaddonmessagelogged) | ✓ | ✓ | · | · | · |
| [SetAdditionalCameraWeight](#c_commentatorsetadditionalcameraweight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAdditionalCameraWeightByToken](#c_commentatorsetadditionalcameraweightbytoken) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetBlocklistedAuras](#c_commentatorsetblocklistedauras) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetBlocklistedCooldowns](#c_commentatorsetblocklistedcooldowns) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetBlocklistedItemCooldowns](#c_commentatorsetblocklisteditemcooldowns) | ✓ | ✓ | · | · | · |
| [SetCamera](#c_commentatorsetcamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCameraCollision](#c_commentatorsetcameracollision) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCameraPosition](#c_commentatorsetcameraposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCheatsEnabled](#c_commentatorsetcheatsenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCommentatorHistory](#c_commentatorsetcommentatorhistory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDistanceBeforeForcedHorizontalConvergence](#c_commentatorsetdistancebeforeforcedhorizontalconvergence) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDurationToForceHorizontalConvergence](#c_commentatorsetdurationtoforcehorizontalconvergence) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetExcludeDistance](#c_commentatorsetexcludedistance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFollowCameraSpeeds](#c_commentatorsetfollowcameraspeeds) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHardlockWeight](#c_commentatorsethardlockweight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHorizontalAngleThresholdToSmooth](#c_commentatorsethorizontalanglethresholdtosmooth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetLookAtLerpAmount](#c_commentatorsetlookatlerpamount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMapAndInstanceIndex](#c_commentatorsetmapandinstanceindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMouseDisabled](#c_commentatorsetmousedisabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMoveSpeed](#c_commentatorsetmovespeed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMsToHoldForHorizontalMovement](#c_commentatorsetmstoholdforhorizontalmovement) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMsToHoldForVerticalMovement](#c_commentatorsetmstoholdforverticalmovement) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMsToSmoothHorizontalChange](#c_commentatorsetmstosmoothhorizontalchange) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMsToSmoothVerticalChange](#c_commentatorsetmstosmoothverticalchange) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPositionLerpAmount](#c_commentatorsetpositionlerpamount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRequestedDebuffCooldowns](#c_commentatorsetrequesteddebuffcooldowns) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRequestedDefensiveCooldowns](#c_commentatorsetrequesteddefensivecooldowns) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRequestedItemCooldowns](#c_commentatorsetrequesteditemcooldowns) | ✓ | ✓ | · | · | · |
| [SetRequestedOffensiveCooldowns](#c_commentatorsetrequestedoffensivecooldowns) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSeriesScore](#c_commentatorsetseriesscore) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSeriesScores](#c_commentatorsetseriesscores) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSmartCameraLocked](#c_commentatorsetsmartcameralocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSmoothFollowTransitioning](#c_commentatorsetsmoothfollowtransitioning) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSoftlockWeight](#c_commentatorsetsoftlockweight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSpeedFactor](#c_commentatorsetspeedfactor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTargetHeightOffset](#c_commentatorsettargetheightoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUseSmartCamera](#c_commentatorsetusesmartcamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SnapCameraLookAtPoint](#c_commentatorsnapcameralookatpoint) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SpellUsesItemCharges](#c_commentatorspellusesitemcharges) | ✓ | ✓ | · | · | · |
| [StartWargame](#c_commentatorstartwargame) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SwapTeamSides](#c_commentatorswapteamsides) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ToggleCheats](#c_commentatortogglecheats) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UpdateMapInfo](#c_commentatorupdatemapinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UpdatePlayerInfo](#c_commentatorupdateplayerinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ZoomIn](#c_commentatorzoomin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ZoomIn_Position](#c_commentatorzoomin_position) | ✓ | ✓ | · | · | · |
| [ZoomOut](#c_commentatorzoomout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ZoomOut_Position](#c_commentatorzoomout_position) | ✓ | ✓ | · | · | · |

### C_Commentator.AddPlayerOverrideName

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.AddPlayerOverrideName(playerName, overrideName)
```

| Argument | Type | Notes |
|---|---|---|
| `playerName` | `string` |  |
| `overrideName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.AddTrackedDefensiveAuras

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.AddTrackedDefensiveAuras(spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIDs` | `number[]` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.AddTrackedOffensiveAuras

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.AddTrackedOffensiveAuras(spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIDs` | `number[]` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.AreTeamsSwapped

**Versions:** all flavors `[FRETM]`

```lua
teamsAreSwapped = C_Commentator.AreTeamsSwapped()
```

| Return | Type | Notes |
|---|---|---|
| `teamsAreSwapped` | `bool` |  |

### C_Commentator.AssignPlayerToTeam

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.AssignPlayerToTeam(playerName, teamName)
```

| Argument | Type | Notes |
|---|---|---|
| `playerName` | `string` |  |
| `teamName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.AssignPlayersToTeam

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.AssignPlayersToTeam(playerName, teamName)
```

| Argument | Type | Notes |
|---|---|---|
| `playerName` | `string[]` |  |
| `teamName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.AssignPlayersToTeamInCurrentInstance

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.AssignPlayersToTeamInCurrentInstance(teamIndex, teamName)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `teamName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.CanUseCommentatorCheats

**Versions:** all flavors `[FRETM]`

```lua
canUseCommentatorCheats = C_Commentator.CanUseCommentatorCheats()
```

| Return | Type | Notes |
|---|---|---|
| `canUseCommentatorCheats` | `bool` |  |

### C_Commentator.ClearCameraTarget

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.ClearCameraTarget()
```

Flags: `RequiresActiveCommentator`

### C_Commentator.ClearFollowTarget

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.ClearFollowTarget()
```

Flags: `RequiresActiveCommentator`

### C_Commentator.ClearLookAtTarget

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.ClearLookAtTarget(lookAtIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `lookAtIndex` | `luaIndex?` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.EnterInstance

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.EnterInstance()
```

Flags: `RequiresCommentator`

### C_Commentator.ExitInstance

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.ExitInstance()
```

Flags: `RequiresCommentator`

### C_Commentator.FindSpectatedUnit

**Versions:** all flavors `[FRETM]`

```lua
playerIndex, teamIndex, isPet = C_Commentator.FindSpectatedUnit(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `playerIndex` | `luaIndex` |  |
| `teamIndex` | `luaIndex` |  |
| `isPet` | `bool` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.FindTeamNameInCurrentInstance

**Versions:** all flavors `[FRETM]`

```lua
teamName = C_Commentator.FindTeamNameInCurrentInstance(teamIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `teamName` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.FindTeamNameInDirectory

**Versions:** all flavors `[FRETM]`

```lua
teamName = C_Commentator.FindTeamNameInDirectory(playerNames)
```

| Argument | Type | Notes |
|---|---|---|
| `playerNames` | `string[]` |  |

| Return | Type | Notes |
|---|---|---|
| `teamName` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.FlushCommentatorHistory

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.FlushCommentatorHistory()
```

### C_Commentator.FollowPlayer

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.FollowPlayer(factionIndex, playerIndex, forceInstantTransition?)
```

| Argument | Type | Notes |
|---|---|---|
| `factionIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `forceInstantTransition` | `bool?` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.FollowUnit

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.FollowUnit(token)
```

| Argument | Type | Notes |
|---|---|---|
| `token` | `string` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.ForceFollowTransition

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.ForceFollowTransition()
```

Flags: `RequiresActiveCommentator`

### C_Commentator.GetAdditionalCameraWeight

**Versions:** all flavors `[FRETM]`

```lua
teamIndex, playerIndex = C_Commentator.GetAdditionalCameraWeight()
```

| Return | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |

Flags: `RequiresActiveCommentator`

### C_Commentator.GetAdditionalCameraWeightByToken

**Versions:** all flavors `[FRETM]`

```lua
weight = C_Commentator.GetAdditionalCameraWeightByToken(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `weight` | `number` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetAllPlayerOverrideNames

**Versions:** all flavors `[FRETM]`

```lua
nameEntries = C_Commentator.GetAllPlayerOverrideNames()
```

| Return | Type | Notes |
|---|---|---|
| `nameEntries` | [`NameOverrideEntry[]`](#nameoverrideentry) |  |

Flags: `RequiresActiveCommentator`

### C_Commentator.GetCamera

**Versions:** all flavors `[FRETM]`

```lua
xPos, yPos, zPos, yaw, pitch, roll, fov = C_Commentator.GetCamera()
```

| Return | Type | Notes |
|---|---|---|
| `xPos` | `number` |  |
| `yPos` | `number` |  |
| `zPos` | `number` |  |
| `yaw` | `number` |  |
| `pitch` | `number` |  |
| `roll` | `number` |  |
| `fov` | `number` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`

### C_Commentator.GetCameraCollision

**Versions:** all flavors `[FRETM]`

```lua
isColliding = C_Commentator.GetCameraCollision()
```

| Return | Type | Notes |
|---|---|---|
| `isColliding` | `bool` |  |

### C_Commentator.GetCameraPosition

**Versions:** all flavors `[FRETM]`

```lua
xPos, yPos, zPos = C_Commentator.GetCameraPosition()
```

| Return | Type | Notes |
|---|---|---|
| `xPos` | `number` |  |
| `yPos` | `number` |  |
| `zPos` | `number` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`

### C_Commentator.GetCombatEventInfo

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.GetCombatEventInfo()
```

Flags: `RequiresActiveCommentator`

### C_Commentator.GetCommentatorHistory

**Versions:** all flavors `[FRETM]`

```lua
history = C_Commentator.GetCommentatorHistory()
```

| Return | Type | Notes |
|---|---|---|
| `history` | [`CommentatorHistory`](#commentatorhistory) |  |

### C_Commentator.GetCommentatorMatchDataState

**Versions:** Forever, Retail `[FR---]`

```lua
state = C_Commentator.GetCommentatorMatchDataState()
```

| Return | Type | Notes |
|---|---|---|
| `state` | [`CommentatorMatchDataState`](#commentatormatchdatastate) |  |

Flags: `RequiresActiveCommentator`

### C_Commentator.GetCurrentMapID

**Versions:** all flavors `[FRETM]`

```lua
mapID = C_Commentator.GetCurrentMapID()
```

| Return | Type | Notes |
|---|---|---|
| `mapID` | `number?` |  |

Flags: `RequiresCommentator`

### C_Commentator.GetDampeningPercent

**Versions:** all flavors `[FRETM]`

```lua
percentage = C_Commentator.GetDampeningPercent()
```

| Return | Type | Notes |
|---|---|---|
| `percentage` | `number` |  |

### C_Commentator.GetDistanceBeforeForcedHorizontalConvergence

**Versions:** all flavors `[FRETM]`

```lua
distance = C_Commentator.GetDistanceBeforeForcedHorizontalConvergence()
```

| Return | Type | Notes |
|---|---|---|
| `distance` | `number` |  |

### C_Commentator.GetDurationToForceHorizontalConvergence

**Versions:** all flavors `[FRETM]`

```lua
ms = C_Commentator.GetDurationToForceHorizontalConvergence()
```

| Return | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

### C_Commentator.GetExcludeDistance

**Versions:** all flavors `[FRETM]`

```lua
excludeDistance = C_Commentator.GetExcludeDistance()
```

| Return | Type | Notes |
|---|---|---|
| `excludeDistance` | `number` |  |

### C_Commentator.GetHardlockWeight

**Versions:** all flavors `[FRETM]`

```lua
weight = C_Commentator.GetHardlockWeight()
```

| Return | Type | Notes |
|---|---|---|
| `weight` | `number` |  |

### C_Commentator.GetHorizontalAngleThresholdToSmooth

**Versions:** all flavors `[FRETM]`

```lua
angle = C_Commentator.GetHorizontalAngleThresholdToSmooth()
```

| Return | Type | Notes |
|---|---|---|
| `angle` | `number` |  |

### C_Commentator.GetIndirectSpellID

**Versions:** all flavors `[FRETM]`

```lua
indirectSpellID = C_Commentator.GetIndirectSpellID(trackedSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `trackedSpellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `indirectSpellID` | `number` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetInstanceInfo

**Versions:** all flavors `[FRETM]`

```lua
mapID, mapName, status, instanceIDLow, instanceIDHigh = C_Commentator.GetInstanceInfo(mapIndex, instanceIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `mapIndex` | `luaIndex` |  |
| `instanceIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `mapName` | `string?` |  |
| `status` | `number` |  |
| `instanceIDLow` | `number` |  |
| `instanceIDHigh` | `number` |  |

Flags: `MayReturnNothing`, `RequiresCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetLookAtLerpAmount

**Versions:** all flavors `[FRETM]`

```lua
amount = C_Commentator.GetLookAtLerpAmount()
```

| Return | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

### C_Commentator.GetMapInfo

**Versions:** all flavors `[FRETM]`

```lua
teamSize, minLevel, maxLevel, numInstances = C_Commentator.GetMapInfo(mapIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `mapIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `teamSize` | `number` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `numInstances` | `number` |  |

Flags: `MayReturnNothing`, `RequiresCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetMatchDuration

**Versions:** all flavors `[FRETM]`

```lua
seconds = C_Commentator.GetMatchDuration()
```

| Return | Type | Notes |
|---|---|---|
| `seconds` | `time_t` |  |

### C_Commentator.GetMaxNumPlayersPerTeam

**Versions:** all flavors `[FRETM]`

```lua
maxNumPlayersPerTeam = C_Commentator.GetMaxNumPlayersPerTeam()
```

| Return | Type | Notes |
|---|---|---|
| `maxNumPlayersPerTeam` | `number` |  |

### C_Commentator.GetMaxNumTeams

**Versions:** all flavors `[FRETM]`

```lua
maxNumTeams = C_Commentator.GetMaxNumTeams()
```

| Return | Type | Notes |
|---|---|---|
| `maxNumTeams` | `number` |  |

### C_Commentator.GetMode

**Versions:** all flavors `[FRETM]`

```lua
commentatorMode = C_Commentator.GetMode()
```

| Return | Type | Notes |
|---|---|---|
| `commentatorMode` | `number` |  |

### C_Commentator.GetMsToHoldForHorizontalMovement

**Versions:** all flavors `[FRETM]`

```lua
ms = C_Commentator.GetMsToHoldForHorizontalMovement()
```

| Return | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

### C_Commentator.GetMsToHoldForVerticalMovement

**Versions:** all flavors `[FRETM]`

```lua
ms = C_Commentator.GetMsToHoldForVerticalMovement()
```

| Return | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

### C_Commentator.GetMsToSmoothHorizontalChange

**Versions:** all flavors `[FRETM]`

```lua
ms = C_Commentator.GetMsToSmoothHorizontalChange()
```

| Return | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

### C_Commentator.GetMsToSmoothVerticalChange

**Versions:** all flavors `[FRETM]`

```lua
ms = C_Commentator.GetMsToSmoothVerticalChange()
```

| Return | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

### C_Commentator.GetNumMaps

**Versions:** all flavors `[FRETM]`

```lua
numMaps = C_Commentator.GetNumMaps()
```

| Return | Type | Notes |
|---|---|---|
| `numMaps` | `number` |  |

### C_Commentator.GetNumPlayers

**Versions:** all flavors `[FRETM]`

```lua
numPlayers = C_Commentator.GetNumPlayers(factionIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `numPlayers` | `number` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetOrCreateSeries

**Versions:** all flavors `[FRETM]`

```lua
data = C_Commentator.GetOrCreateSeries(teamName1, teamName2)
```

| Argument | Type | Notes |
|---|---|---|
| `teamName1` | `string` |  |
| `teamName2` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | [`CommentatorSeries`](#commentatorseries) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerAuraInfo

**Versions:** all flavors `[FRETM]`

```lua
startTime, duration, enable = C_Commentator.GetPlayerAuraInfo(teamIndex, playerIndex, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `bool` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerAuraInfoByUnit

**Versions:** all flavors `[FRETM]`

```lua
startTime, duration, enable = C_Commentator.GetPlayerAuraInfoByUnit(token, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `token` | `UnitToken` |  |
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `bool` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerCooldownInfo

**Versions:** all flavors `[FRETM]`

```lua
startTime, duration, enable = C_Commentator.GetPlayerCooldownInfo(teamIndex, playerIndex, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `bool` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerCooldownInfoByUnit

**Versions:** all flavors `[FRETM]`

```lua
startTime, duration, enable = C_Commentator.GetPlayerCooldownInfoByUnit(unitToken, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `bool` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerCrowdControlInfo

**Versions:** all flavors `[FRETM]`

```lua
spellID, expiration, duration = C_Commentator.GetPlayerCrowdControlInfo(teamIndex, playerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `expiration` | `number` |  |
| `duration` | `number` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerCrowdControlInfoByUnit

**Versions:** all flavors `[FRETM]`

```lua
spellID, expiration, duration = C_Commentator.GetPlayerCrowdControlInfoByUnit(token)
```

| Argument | Type | Notes |
|---|---|---|
| `token` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `expiration` | `number` |  |
| `duration` | `number` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerData

**Versions:** all flavors `[FRETM]`

```lua
info = C_Commentator.GetPlayerData(teamIndex, playerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CommentatorPlayerData?`](#commentatorplayerdata) |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerFlagInfo

**Versions:** all flavors `[FRETM]`

```lua
hasFlag = C_Commentator.GetPlayerFlagInfo(teamIndex, playerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `hasFlag` | `bool` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerFlagInfoByUnit

**Versions:** all flavors `[FRETM]`

```lua
hasFlag = C_Commentator.GetPlayerFlagInfoByUnit(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `hasFlag` | `bool` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerItemCooldownInfo

**Versions:** Forever, Retail `[FR---]`

```lua
startTime, duration, enable = C_Commentator.GetPlayerItemCooldownInfo(teamIndex, playerIndex, itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `bool` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerItemCooldownInfoByUnit

**Versions:** Forever, Retail `[FR---]`

```lua
startTime, duration, enable = C_Commentator.GetPlayerItemCooldownInfoByUnit(unitToken, itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `bool` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerOverrideName

**Versions:** all flavors `[FRETM]`

```lua
overrideName = C_Commentator.GetPlayerOverrideName(originalName)
```

| Argument | Type | Notes |
|---|---|---|
| `originalName` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `overrideName` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerSpellCharges

**Versions:** all flavors `[FRETM]`

```lua
charges, maxCharges, startTime, duration = C_Commentator.GetPlayerSpellCharges(teamIndex, playerIndex, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `charges` | `number` |  |
| `maxCharges` | `number` |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerSpellChargesByUnit

**Versions:** all flavors `[FRETM]`

```lua
charges, maxCharges, startTime, duration = C_Commentator.GetPlayerSpellChargesByUnit(unitToken, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `charges` | `number` |  |
| `maxCharges` | `number` |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |

Flags: `MayReturnNothing`, `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPositionLerpAmount

**Versions:** all flavors `[FRETM]`

```lua
amount = C_Commentator.GetPositionLerpAmount()
```

| Return | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

### C_Commentator.GetSmoothFollowTransitioning

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_Commentator.GetSmoothFollowTransitioning()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `RequiresActiveCommentator`

### C_Commentator.GetSoftlockWeight

**Versions:** all flavors `[FRETM]`

```lua
weight = C_Commentator.GetSoftlockWeight()
```

| Return | Type | Notes |
|---|---|---|
| `weight` | `number` |  |

### C_Commentator.GetSpeedFactor

**Versions:** all flavors `[FRETM]`

```lua
factor = C_Commentator.GetSpeedFactor()
```

| Return | Type | Notes |
|---|---|---|
| `factor` | `number` |  |

### C_Commentator.GetStartLocation

**Versions:** all flavors `[FRETM]`

```lua
pos = C_Commentator.GetStartLocation(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `pos` | `vector3 (Vector3DMixin)` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetTeamColor

**Versions:** all flavors `[FRETM]`

```lua
color = C_Commentator.GetTeamColor(teamIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `color` | `colorRGB (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetTeamColorByUnit

**Versions:** all flavors `[FRETM]`

```lua
color = C_Commentator.GetTeamColorByUnit(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `color` | `colorRGB (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetTimeLeftInMatch

**Versions:** all flavors `[FRETM]`

```lua
timeLeft = C_Commentator.GetTimeLeftInMatch()
```

| Return | Type | Notes |
|---|---|---|
| `timeLeft` | `number?` |  |

### C_Commentator.GetTrackedSpellID

**Versions:** all flavors `[FRETM]`

```lua
trackedSpellID = C_Commentator.GetTrackedSpellID(indirectSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `indirectSpellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `trackedSpellID` | `number` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetTrackedSpells

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
spells, result = C_Commentator.GetTrackedSpells(teamIndex, playerIndex, category)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `category` | [`TrackedSpellCategory`](CommentatorShared.md#trackedspellcategory) |  |

| Return | Type | Notes |
|---|---|---|
| `spells` | `number[]?` |  |
| `result` | [`TrackedSpellsResult`](#trackedspellsresult) |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
spells = C_Commentator.GetTrackedSpells(teamIndex, playerIndex, category)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `category` | [`TrackedSpellCategory`](CommentatorShared.md#trackedspellcategory) |  |

| Return | Type | Notes |
|---|---|---|
| `spells` | `number[]?` |  |

Flags: `RequiresActiveCommentator`

### C_Commentator.GetTrackedSpellsByUnit

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
spells, result = C_Commentator.GetTrackedSpellsByUnit(unitToken, category)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `category` | [`TrackedSpellCategory`](CommentatorShared.md#trackedspellcategory) |  |

| Return | Type | Notes |
|---|---|---|
| `spells` | `number[]?` |  |
| `result` | [`TrackedSpellsResult`](#trackedspellsresult) |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
spells = C_Commentator.GetTrackedSpellsByUnit(unitToken, category)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `category` | [`TrackedSpellCategory`](CommentatorShared.md#trackedspellcategory) |  |

| Return | Type | Notes |
|---|---|---|
| `spells` | `number[]?` |  |

Flags: `RequiresActiveCommentator`

### C_Commentator.GetUnitData

**Versions:** all flavors `[FRETM]`

```lua
data = C_Commentator.GetUnitData(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | [`CommentatorUnitData`](#commentatorunitdata) |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetWargameInfo

**Versions:** all flavors `[FRETM]`

```lua
name, minPlayers, maxPlayers, isArena = C_Commentator.GetWargameInfo(listID)
```

| Argument | Type | Notes |
|---|---|---|
| `listID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `minPlayers` | `number` |  |
| `maxPlayers` | `number` |  |
| `isArena` | `bool` |  |

Flags: `MayReturnNothing`, `RequiresCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.HasTrackedAuras

**Versions:** all flavors `[FRETM]`

```lua
hasOffensiveAura, hasDefensiveAura = C_Commentator.HasTrackedAuras(token)
```

| Argument | Type | Notes |
|---|---|---|
| `token` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `hasOffensiveAura` | `bool` |  |
| `hasDefensiveAura` | `bool` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.IsSmartCameraLocked

**Versions:** all flavors `[FRETM]`

```lua
isSmartCameraLocked = C_Commentator.IsSmartCameraLocked()
```

| Return | Type | Notes |
|---|---|---|
| `isSmartCameraLocked` | `bool` |  |

### C_Commentator.IsSpectating

**Versions:** all flavors `[FRETM]`

```lua
isSpectating = C_Commentator.IsSpectating()
```

| Return | Type | Notes |
|---|---|---|
| `isSpectating` | `bool` |  |

### C_Commentator.IsTrackedDefensiveAura

**Versions:** all flavors `[FRETM]`

```lua
isDefensiveTrigger = C_Commentator.IsTrackedDefensiveAura(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isDefensiveTrigger` | `bool` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.IsTrackedOffensiveAura

**Versions:** all flavors `[FRETM]`

```lua
isOffensiveTrigger = C_Commentator.IsTrackedOffensiveAura(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isOffensiveTrigger` | `bool` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.IsTrackedSpell

**Versions:** all flavors `[FRETM]`

```lua
isTracked = C_Commentator.IsTrackedSpell(teamIndex, playerIndex, spellID, category)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `spellID` | `number` |  |
| `category` | [`TrackedSpellCategory`](CommentatorShared.md#trackedspellcategory) |  |

| Return | Type | Notes |
|---|---|---|
| `isTracked` | `bool` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.IsTrackedSpellByUnit

**Versions:** all flavors `[FRETM]`

```lua
isTracked = C_Commentator.IsTrackedSpellByUnit(unitToken, spellID, category)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `spellID` | `number` |  |
| `category` | [`TrackedSpellCategory`](CommentatorShared.md#trackedspellcategory) |  |

| Return | Type | Notes |
|---|---|---|
| `isTracked` | `bool` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.IsUsingSmartCamera

**Versions:** all flavors `[FRETM]`

```lua
isUsingSmartCamera = C_Commentator.IsUsingSmartCamera()
```

| Return | Type | Notes |
|---|---|---|
| `isUsingSmartCamera` | `bool` |  |

### C_Commentator.LookAtPlayer

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.LookAtPlayer(factionIndex, playerIndex, lookAtIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `factionIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `lookAtIndex` | `luaIndex?` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.RemoveAllOverrideNames

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.RemoveAllOverrideNames()
```

### C_Commentator.RemovePlayerOverrideName

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.RemovePlayerOverrideName(originalPlayerName)
```

| Argument | Type | Notes |
|---|---|---|
| `originalPlayerName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.RequestPlayerCooldownInfo

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.RequestPlayerCooldownInfo(teamIndex, playerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.ResetFoVTarget

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.ResetFoVTarget()
```

### C_Commentator.ResetSeriesScores

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.ResetSeriesScores(teamName1, teamName2)
```

| Argument | Type | Notes |
|---|---|---|
| `teamName1` | `string` |  |
| `teamName2` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.ResetSettings

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.ResetSettings()
```

### C_Commentator.ResetTrackedAuras

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.ResetTrackedAuras()
```

Flags: `RequiresActiveCommentator`

### C_Commentator.SendAddonMessage

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Commentator.SendAddonMessage(prefix, message, chatType?, target?)
```

> Works the same as C_ChatInfo.SendAddonMessage but accepts secrets and is only allowed when outgoing addon comms are allowed (i.e. on tournament realms)

| Argument | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `message` | `cstring` |  |
| `chatType` | `cstring?` | ChatType, defaults to SLASH_CMD_PARTY. |
| `target` | `cstring?` | Only applies for targeted channels |

| Return | Type | Notes |
|---|---|---|
| `result` | [`SendAddonMessageResult`](ChatConstants.md#sendaddonmessageresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SendAddonMessageLogged

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Commentator.SendAddonMessageLogged(prefix, message, chatType?, target?)
```

> Works the same as C_ChatInfo.SendAddonMessageLogged but accepts secrets and is only allowed when outgoing addon comms are allowed (i.e. on tournament realms)

| Argument | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `message` | `cstring` |  |
| `chatType` | `cstring?` | ChatType, defaults to SLASH_CMD_PARTY. |
| `target` | `cstring?` | Only applies for targeted channels |

| Return | Type | Notes |
|---|---|---|
| `result` | [`SendAddonMessageResult?`](ChatConstants.md#sendaddonmessageresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetAdditionalCameraWeight

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetAdditionalCameraWeight(teamIndex, playerIndex, weight)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `weight` | `number` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetAdditionalCameraWeightByToken

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetAdditionalCameraWeightByToken(unitToken, weight)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `weight` | `number` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetBlocklistedAuras

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetBlocklistedAuras(spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetBlocklistedCooldowns

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
C_Commentator.SetBlocklistedCooldowns(specID, spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `spellIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
C_Commentator.SetBlocklistedCooldowns(classID, spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |
| `spellIDs` | `number[]` |  |

### C_Commentator.SetBlocklistedItemCooldowns

**Versions:** Forever, Retail `[FR---]`

```lua
C_Commentator.SetBlocklistedItemCooldowns(itemIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `itemIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetCamera

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetCamera(xPos, yPos, zPos, yaw, pitch, roll, fov)
```

| Argument | Type | Notes |
|---|---|---|
| `xPos` | `number` |  |
| `yPos` | `number` |  |
| `zPos` | `number` |  |
| `yaw` | `number` |  |
| `pitch` | `number` |  |
| `roll` | `number` |  |
| `fov` | `number` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetCameraCollision

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetCameraCollision(collide)
```

| Argument | Type | Notes |
|---|---|---|
| `collide` | `bool` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetCameraPosition

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetCameraPosition(xPos, yPos, zPos, snapToLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `xPos` | `number` |  |
| `yPos` | `number` |  |
| `zPos` | `number` |  |
| `snapToLocation` | `bool` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetCheatsEnabled

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetCheatsEnabled(enableCheats)
```

| Argument | Type | Notes |
|---|---|---|
| `enableCheats` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetCommentatorHistory

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetCommentatorHistory(history)
```

| Argument | Type | Notes |
|---|---|---|
| `history` | [`CommentatorHistory`](#commentatorhistory) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetDistanceBeforeForcedHorizontalConvergence

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetDistanceBeforeForcedHorizontalConvergence(distance)
```

| Argument | Type | Notes |
|---|---|---|
| `distance` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetDurationToForceHorizontalConvergence

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetDurationToForceHorizontalConvergence(ms)
```

| Argument | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetExcludeDistance

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetExcludeDistance(excludeDistance)
```

| Argument | Type | Notes |
|---|---|---|
| `excludeDistance` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetFollowCameraSpeeds

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetFollowCameraSpeeds(elasticSpeed, minSpeed)
```

| Argument | Type | Notes |
|---|---|---|
| `elasticSpeed` | `number` |  |
| `minSpeed` | `number` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetHardlockWeight

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetHardlockWeight(weight)
```

| Argument | Type | Notes |
|---|---|---|
| `weight` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetHorizontalAngleThresholdToSmooth

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetHorizontalAngleThresholdToSmooth(angle)
```

| Argument | Type | Notes |
|---|---|---|
| `angle` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetLookAtLerpAmount

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetLookAtLerpAmount(amount)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMapAndInstanceIndex

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetMapAndInstanceIndex(mapIndex, instanceIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `mapIndex` | `luaIndex` |  |
| `instanceIndex` | `luaIndex` |  |

Flags: `RequiresCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMouseDisabled

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetMouseDisabled(disabled)
```

| Argument | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMoveSpeed

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetMoveSpeed(newSpeed)
```

| Argument | Type | Notes |
|---|---|---|
| `newSpeed` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMsToHoldForHorizontalMovement

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetMsToHoldForHorizontalMovement(ms)
```

| Argument | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMsToHoldForVerticalMovement

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetMsToHoldForVerticalMovement(ms)
```

| Argument | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMsToSmoothHorizontalChange

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetMsToSmoothHorizontalChange(ms)
```

| Argument | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMsToSmoothVerticalChange

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetMsToSmoothVerticalChange(ms)
```

| Argument | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetPositionLerpAmount

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetPositionLerpAmount(amount)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetRequestedDebuffCooldowns

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
C_Commentator.SetRequestedDebuffCooldowns(specID, spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `spellIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
C_Commentator.SetRequestedDebuffCooldowns(classID, spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |
| `spellIDs` | `number[]` |  |

### C_Commentator.SetRequestedDefensiveCooldowns

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
C_Commentator.SetRequestedDefensiveCooldowns(specID, spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `spellIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
C_Commentator.SetRequestedDefensiveCooldowns(classID, spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |
| `spellIDs` | `number[]` |  |

### C_Commentator.SetRequestedItemCooldowns

**Versions:** Forever, Retail `[FR---]`

```lua
C_Commentator.SetRequestedItemCooldowns(itemIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `itemIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetRequestedOffensiveCooldowns

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
C_Commentator.SetRequestedOffensiveCooldowns(specID, spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `spellIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
C_Commentator.SetRequestedOffensiveCooldowns(classID, spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |
| `spellIDs` | `number[]` |  |

### C_Commentator.SetSeriesScore

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetSeriesScore(teamName1, teamName2, scoringTeamName, score)
```

| Argument | Type | Notes |
|---|---|---|
| `teamName1` | `string` |  |
| `teamName2` | `string` |  |
| `scoringTeamName` | `string` |  |
| `score` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetSeriesScores

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetSeriesScores(teamName1, teamName2, score1, score2)
```

| Argument | Type | Notes |
|---|---|---|
| `teamName1` | `string` |  |
| `teamName2` | `string` |  |
| `score1` | `number` |  |
| `score2` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetSmartCameraLocked

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetSmartCameraLocked(locked)
```

| Argument | Type | Notes |
|---|---|---|
| `locked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetSmoothFollowTransitioning

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetSmoothFollowTransitioning(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetSoftlockWeight

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetSoftlockWeight(weight)
```

| Argument | Type | Notes |
|---|---|---|
| `weight` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetSpeedFactor

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetSpeedFactor(factor)
```

| Argument | Type | Notes |
|---|---|---|
| `factor` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetTargetHeightOffset

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetTargetHeightOffset(offset)
```

| Argument | Type | Notes |
|---|---|---|
| `offset` | `number` |  |

Flags: `RequiresActiveCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetUseSmartCamera

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SetUseSmartCamera(useSmartCamera)
```

| Argument | Type | Notes |
|---|---|---|
| `useSmartCamera` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SnapCameraLookAtPoint

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SnapCameraLookAtPoint()
```

Flags: `RequiresActiveCommentator`

### C_Commentator.SpellUsesItemCharges

**Versions:** Forever, Retail `[FR---]`

```lua
spellUsesItemCharges = C_Commentator.SpellUsesItemCharges(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `spellUsesItemCharges` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.StartWargame

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.StartWargame(listID, teamSize, tournamentRules, teamOneCaptain, teamTwoCaptain)
```

| Argument | Type | Notes |
|---|---|---|
| `listID` | `number` |  |
| `teamSize` | `number` |  |
| `tournamentRules` | `bool` |  |
| `teamOneCaptain` | `string` |  |
| `teamTwoCaptain` | `string` |  |

Flags: `RequiresCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SwapTeamSides

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.SwapTeamSides()
```

### C_Commentator.ToggleCheats

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.ToggleCheats()
```

### C_Commentator.UpdateMapInfo

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.UpdateMapInfo(targetPlayer?)
```

| Argument | Type | Notes |
|---|---|---|
| `targetPlayer` | `string?` |  |

Flags: `RequiresCommentator`, `SecretArguments=AllowedWhenUntainted`

### C_Commentator.UpdatePlayerInfo

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.UpdatePlayerInfo()
```

Flags: `RequiresCommentator`

### C_Commentator.ZoomIn

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.ZoomIn()
```

### C_Commentator.ZoomIn_Position

**Versions:** Forever, Retail `[FR---]`

```lua
C_Commentator.ZoomIn_Position(zoomAmount?)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomAmount` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.ZoomOut

**Versions:** all flavors `[FRETM]`

```lua
C_Commentator.ZoomOut()
```

### C_Commentator.ZoomOut_Position

**Versions:** Forever, Retail `[FR---]`

```lua
C_Commentator.ZoomOut_Position(zoomAmount?)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomAmount` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [COMMENTATOR_COMBAT_EVENT](#commentator_combat_event) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMENTATOR_ENTER_WORLD](#commentator_enter_world) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMENTATOR_HISTORY_FLUSHED](#commentator_history_flushed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMENTATOR_IMMEDIATE_FOV_UPDATE](#commentator_immediate_fov_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMENTATOR_MAP_UPDATE](#commentator_map_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMENTATOR_PLAYER_NAME_OVERRIDE_UPDATE](#commentator_player_name_override_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMENTATOR_PLAYER_UPDATE](#commentator_player_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMENTATOR_RESET_SETTINGS](#commentator_reset_settings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMENTATOR_TEAMS_SWAPPED](#commentator_teams_swapped) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMENTATOR_TEAM_NAME_UPDATE](#commentator_team_name_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### COMMENTATOR_COMBAT_EVENT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### COMMENTATOR_ENTER_WORLD

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### COMMENTATOR_HISTORY_FLUSHED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### COMMENTATOR_IMMEDIATE_FOV_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `fov` | `number` |  |

Flags: `SynchronousEvent`

### COMMENTATOR_MAP_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### COMMENTATOR_PLAYER_NAME_OVERRIDE_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `nameToOverride` | `cstring` |  |
| `overrideName` | `cstring?` |  |

Flags: `SynchronousEvent`

### COMMENTATOR_PLAYER_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`, `UniqueEvent`

### COMMENTATOR_RESET_SETTINGS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### COMMENTATOR_TEAMS_SWAPPED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `swapped` | `bool` |  |

Flags: `SynchronousEvent`

### COMMENTATOR_TEAM_NAME_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `teamName` | `string` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CommentatorHistory

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `series` | [`CommentatorSeries[]`](#commentatorseries) |  |
| `teamDirectory` | [`CommentatorTeamDirectoryEntry[]`](#commentatorteamdirectoryentry) |  |
| `overrideNameDirectory` | [`CommentatorOverrideNameEntry[]`](#commentatoroverridenameentry) |  |

### CommentatorMatchDataState

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `receivedPlayerInfo` | `bool` |  |
| `setInstancePlayers` | `bool` |  |
| `requestedCooldownInfo` | `bool` |  |
| `requestedPlayerCooldowns` | [`TeamPlayerRequestedCooldownInfo[]`](#teamplayerrequestedcooldowninfo) |  |

### CommentatorOverrideNameEntry

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `originalName` | `string` |  |
| `newName` | `string` |  |

### CommentatorPlayerData

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `unitToken` | `string` |  |
| `name` | `string` |  |
| `faction` | `number` |  |
| `specialization` | `number` |  |
| `damageDone` | `number` |  |
| `damageTaken` | `number` |  |
| `healingDone` | `number` |  |
| `healingTaken` | `number` |  |
| `kills` | `number` |  |
| `deaths` | `number` |  |
| `soloShuffleRoundWins` | `number` |  |
| `soloShuffleRoundLosses` | `number` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `unitToken` | `string` |  |
| `name` | `string` |  |
| `faction` | `number` |  |
| `specialization` | `number` |  |
| `damageDone` | `number` |  |
| `damageTaken` | `number` |  |
| `healingDone` | `number` |  |
| `healingTaken` | `number` |  |
| `kills` | `number` |  |
| `deaths` | `number` |  |

### CommentatorSeries

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `teams` | [`CommentatorSeriesTeam[]`](#commentatorseriesteam) |  |

### CommentatorSeriesTeam

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `score` | `number` |  |

### CommentatorTeamDirectoryEntry

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `playerName` | `string` |  |
| `teamName` | `string` |  |

### CommentatorTrackedItemCooldown

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `category` | [`TrackedSpellCategory`](CommentatorShared.md#trackedspellcategory) |  |

### CommentatorUnitData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `healthMax` | `number` |  |
| `health` | `number` |  |
| `absorbTotal` | `number` |  |
| `isDeadOrGhost` | `bool` |  |
| `isFeignDeath` | `bool` |  |
| `powerTypeToken` | `string` |  |
| `power` | `number` |  |
| `powerMax` | `number` |  |

### NameOverrideEntry

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `originalName` | `string` |  |
| `overrideName` | `string` |  |

### TeamPlayerRequestedCooldownInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `teamIndex` | `number` |  |
| `playerIndex` | `number` |  |
| `cooldownsRequested` | `number` |  |

### TrackedSpellsResult

Lua: `Enum.TrackedSpellsResult`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `PlayerNotFound` | 1 |
| `NoCooldownInfo` | 2 |
| `MismatchedCooldownInfo` | 3 |
