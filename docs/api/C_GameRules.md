# C_GameRules

- **Present in:** all flavors
- **Namespace:** `C_GameRules` (functions are called as `C_GameRules.Name(...)`)
- **Blizzard system name(s):** GameRules
- **Source file(s):** `GameRulesDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AutoConnectToGameModeRealm](#c_gamerulesautoconnecttogamemoderealm) | ✓ | ✓ | ✓ | ✓ |
| [DoesGameModeHavePromo](#c_gamerulesdoesgamemodehavepromo) | ✓ | ✓ | ✓ | ✓ |
| [GetActiveGameMode](#c_gamerulesgetactivegamemode) | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentEventRealmQueues](#c_gamerulesgetcurrenteventrealmqueues) | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentGameModeDisplayInfo](#c_gamerulesgetcurrentgamemodedisplayinfo) | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentGameModeRecordID](#c_gamerulesgetcurrentgamemoderecordid) | ✓ | ✓ | ✓ | ✓ |
| [GetDisplayedGameModeRecordIDAtIndex](#c_gamerulesgetdisplayedgamemoderecordidatindex) | ✓ | ✓ | ✓ | ✓ |
| [GetGameModeDisplayInfoByRecordID](#c_gamerulesgetgamemodedisplayinfobyrecordid) | ✓ | ✓ | ✓ | ✓ |
| [GetGameModeGlueScreenName](#c_gamerulesgetgamemodegluescreenname) | ✓ | ✓ | ✓ | ✓ |
| [GetGameModePromoGlobalString](#c_gamerulesgetgamemodepromoglobalstring) | ✓ | ✓ | ✓ | ✓ |
| [GetGameRuleAsFloat](#c_gamerulesgetgameruleasfloat) | ✓ | ✓ | ✓ | ✓ |
| [GetGameRuleAsFrameStrata](#c_gamerulesgetgameruleasframestrata) | ✓ | ✓ | ✓ | ✓ |
| [GetNumDisplayedGameModes](#c_gamerulesgetnumdisplayedgamemodes) | ✓ | ✓ | ✓ | ✓ |
| [IsCharacterlessLoginActive](#c_gamerulesischaracterlessloginactive) | ✓ | ✓ | ✓ | ✓ |
| [IsClassAllowedForGameMode](#c_gamerulesisclassallowedforgamemode) | ✓ | ✓ | ✓ | ✓ |
| [IsGameModeEnabled](#c_gamerulesisgamemodeenabled) | ✓ | ✓ | ✓ | ✓ |
| [IsGameRuleActive](#c_gamerulesisgameruleactive) | ✓ | ✓ | ✓ | ✓ |
| [IsHardcoreActive](#c_gamerulesishardcoreactive) | · | ✓ | ✓ | ✓ |
| [IsMultiActionBarVisibilityForced](#c_gamerulesismultiactionbarvisibilityforced) | ✓ | ✓ | ✓ | ✓ |
| [IsPersonalResourceDisplayEnabled](#c_gamerulesispersonalresourcedisplayenabled) | ✓ | ✓ | ✓ | ✓ |
| [IsPlunderstorm](#c_gamerulesisplunderstorm) | ✓ | ✓ | ✓ | ✓ |
| [IsSelfFoundAllowed](#c_gamerulesisselffoundallowed) | · | ✓ | ✓ | ✓ |
| [IsStandard](#c_gamerulesisstandard) | ✓ | ✓ | ✓ | ✓ |
| [IsWoWHack](#c_gamerulesiswowhack) | ✓ | ✓ | ✓ | ✓ |

### C_GameRules.AutoConnectToGameModeRealm

**Versions:** all flavors `[RETM]`

```lua
C_GameRules.AutoConnectToGameModeRealm(gameModeRecordID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.DoesGameModeHavePromo

**Versions:** all flavors `[RETM]`

```lua
hasPromo = C_GameRules.DoesGameModeHavePromo(gameModeRecordID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasPromo` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.GetActiveGameMode

**Versions:** all flavors `[RETM]`

```lua
gameMode = C_GameRules.GetActiveGameMode()
```

| Return | Type | Notes |
|---|---|---|
| `gameMode` | `GameMode` |  |

### C_GameRules.GetCurrentEventRealmQueues

**Versions:** all flavors `[RETM]`

```lua
eventRealmQueues = C_GameRules.GetCurrentEventRealmQueues()
```

| Return | Type | Notes |
|---|---|---|
| `eventRealmQueues` | [`EventRealmQueues`](GameRulesConstants.md#eventrealmqueues) |  |

### C_GameRules.GetCurrentGameModeDisplayInfo

**Versions:** all flavors `[RETM]`

```lua
info = C_GameRules.GetCurrentGameModeDisplayInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`GameModeDisplayInfo?`](#gamemodedisplayinfo) |  |

### C_GameRules.GetCurrentGameModeRecordID

**Versions:** all flavors `[RETM]`

```lua
gameModeRecordID = C_GameRules.GetCurrentGameModeRecordID()
```

| Return | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

### C_GameRules.GetDisplayedGameModeRecordIDAtIndex

**Versions:** all flavors `[RETM]`

```lua
gameModeRecordID = C_GameRules.GetDisplayedGameModeRecordIDAtIndex(displayIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `displayIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.GetGameModeDisplayInfoByRecordID

**Versions:** all flavors `[RETM]`

```lua
info = C_GameRules.GetGameModeDisplayInfoByRecordID(gameModeRecordID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`GameModeDisplayInfo?`](#gamemodedisplayinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.GetGameModeGlueScreenName

**Versions:** all flavors `[RETM]`

```lua
screenName = C_GameRules.GetGameModeGlueScreenName()
```

| Return | Type | Notes |
|---|---|---|
| `screenName` | `cstring` |  |

### C_GameRules.GetGameModePromoGlobalString

**Versions:** all flavors `[RETM]`

```lua
promoGlobalString = C_GameRules.GetGameModePromoGlobalString(gameModeRecordID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `promoGlobalString` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.GetGameRuleAsFloat

**Versions:** all flavors `[RETM]`

```lua
value = C_GameRules.GetGameRuleAsFloat(gameRule, decimalPlaces)
```

> Returns the numeric value specified in the Game Rule, multiplied by 0.1 for every decimal place requested

| Argument | Type | Notes |
|---|---|---|
| `gameRule` | `GameRule` |  |
| `decimalPlaces` | `number` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `value` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.GetGameRuleAsFrameStrata

**Versions:** all flavors `[RETM]`

```lua
frameStrata = C_GameRules.GetGameRuleAsFrameStrata(gameRule)
```

> Returns the value specified in the Game Rule converted to a frame strata

| Argument | Type | Notes |
|---|---|---|
| `gameRule` | `GameRule` |  |

| Return | Type | Notes |
|---|---|---|
| `frameStrata` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.GetNumDisplayedGameModes

**Versions:** all flavors `[RETM]`

```lua
numDisplayedGameModes = C_GameRules.GetNumDisplayedGameModes()
```

| Return | Type | Notes |
|---|---|---|
| `numDisplayedGameModes` | `number` |  |

### C_GameRules.IsCharacterlessLoginActive

**Versions:** all flavors `[RETM]`

```lua
active = C_GameRules.IsCharacterlessLoginActive()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsClassAllowedForGameMode

**Versions:** all flavors `[RETM]`

```lua
valid = C_GameRules.IsClassAllowedForGameMode(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.IsGameModeEnabled

**Versions:** all flavors `[RETM]`

```lua
enabled = C_GameRules.IsGameModeEnabled(gameModeRecordID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.IsGameRuleActive

**Versions:** all flavors `[RETM]`

```lua
isActive = C_GameRules.IsGameRuleActive(gameRule)
```

| Argument | Type | Notes |
|---|---|---|
| `gameRule` | `GameRule` |  |

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.IsHardcoreActive

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
active = C_GameRules.IsHardcoreActive()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsMultiActionBarVisibilityForced

**Versions:** all flavors `[RETM]`

```lua
valid = C_GameRules.IsMultiActionBarVisibilityForced()
```

| Return | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

### C_GameRules.IsPersonalResourceDisplayEnabled

**Versions:** all flavors `[RETM]`

```lua
isPersonalResourceDisplayEnabled = C_GameRules.IsPersonalResourceDisplayEnabled()
```

> Checks the game rule as well as nameplateShowSelf

| Return | Type | Notes |
|---|---|---|
| `isPersonalResourceDisplayEnabled` | `bool` |  |

### C_GameRules.IsPlunderstorm

**Versions:** all flavors `[RETM]`

```lua
active = C_GameRules.IsPlunderstorm()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsSelfFoundAllowed

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
active = C_GameRules.IsSelfFoundAllowed()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsStandard

**Versions:** all flavors `[RETM]`

```lua
active = C_GameRules.IsStandard()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsWoWHack

**Versions:** all flavors `[RETM]`

```lua
active = C_GameRules.IsWoWHack()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ACTIVE_GAME_MODE_UPDATED](#active_game_mode_updated) | ✓ | ✓ | ✓ | ✓ |
| [AVAILABLE_GAME_MODES_UPDATED](#available_game_modes_updated) | ✓ | ✓ | ✓ | ✓ |
| [EVENT_REALM_QUEUES_UPDATED](#event_realm_queues_updated) | ✓ | ✓ | ✓ | ✓ |
| [GAME_MODE_DISPLAY_INFO_UPDATED](#game_mode_display_info_updated) | ✓ | ✓ | ✓ | ✓ |
| [GAME_MODE_DISPLAY_MODE_TOGGLE_DISABLED](#game_mode_display_mode_toggle_disabled) | ✓ | ✓ | ✓ | ✓ |

### ACTIVE_GAME_MODE_UPDATED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `gameMode` | `GameMode` |  |

Flags: `SynchronousEvent`

### AVAILABLE_GAME_MODES_UPDATED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### EVENT_REALM_QUEUES_UPDATED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `eventRealmQueues` | [`EventRealmQueues`](GameRulesConstants.md#eventrealmqueues) |  |

Flags: `SynchronousEvent`

### GAME_MODE_DISPLAY_INFO_UPDATED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### GAME_MODE_DISPLAY_MODE_TOGGLE_DISABLED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |
| `disabled` | `bool` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### GameModeDisplayInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `logo` | `fileID` |  |
| `logoHeight` | `number` |  |
| `logoVerticalOffset` | `number` |  |
| `logoShrunkenHeight` | `number` |  |
| `logoUsesDarkBackdrop` | `bool` |  |
| `characterCreateExtraHeight` | `number` |  |
| `characterCreateOuterBorder` | `fileID` |  |
