# C_GameRules

- **Present in:** all flavors
- **Namespace:** `C_GameRules` (functions are called as `C_GameRules.Name(...)`)
- **Blizzard system name(s):** GameRules
- **Source file(s):** `GameRulesDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AccountHasSDEnabled](#c_gamerulesaccounthassdenabled) | ✓ | ✓ | · | · | · |
| [AlreadyShownOnce](#c_gamerulesalreadyshownonce) | · | ✓ | · | · | · |
| [AutoConnectToGameModeRealm](#c_gamerulesautoconnecttogamemoderealm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesGameModeHavePromo](#c_gamerulesdoesgamemodehavepromo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveGameMode](#c_gamerulesgetactivegamemode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveGameModeForSplashScreen](#c_gamerulesgetactivegamemodeforsplashscreen) | · | ✓ | · | · | · |
| [GetActiveGameModeRecIdForSplashScreen](#c_gamerulesgetactivegamemoderecidforsplashscreen) | · | ✓ | · | · | · |
| [GetCurrentEventRealmQueues](#c_gamerulesgetcurrenteventrealmqueues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentGameModeDisplayInfo](#c_gamerulesgetcurrentgamemodedisplayinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentGameModeRecordID](#c_gamerulesgetcurrentgamemoderecordid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDisplayedGameModeRecordIDAtIndex](#c_gamerulesgetdisplayedgamemoderecordidatindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetForeverExperiencePreset](#c_gamerulesgetforeverexperiencepreset) | ✓ | ✓ | · | · | · |
| [GetGameModeDisplayInfoByRecordID](#c_gamerulesgetgamemodedisplayinfobyrecordid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGameModeGlueScreenName](#c_gamerulesgetgamemodegluescreenname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGameModePromoGlobalString](#c_gamerulesgetgamemodepromoglobalstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGameRuleAsFloat](#c_gamerulesgetgameruleasfloat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGameRuleAsFrameStrata](#c_gamerulesgetgameruleasframestrata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumDisplayedGameModes](#c_gamerulesgetnumdisplayedgamemodes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAccountKeyBindingsEnabled](#c_gamerulesisaccountkeybindingsenabled) | · | ✓ | · | · | · |
| [IsCharacterlessLoginActive](#c_gamerulesischaracterlessloginactive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsClassAllowedForGameMode](#c_gamerulesisclassallowedforgamemode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGameModeEnabled](#c_gamerulesisgamemodeenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGameRuleActive](#c_gamerulesisgameruleactive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHardcoreActive](#c_gamerulesishardcoreactive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsMultiActionBarVisibilityForced](#c_gamerulesismultiactionbarvisibilityforced) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPersonalResourceDisplayEnabled](#c_gamerulesispersonalresourcedisplayenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPlunderstorm](#c_gamerulesisplunderstorm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRewardsShopEnabled](#c_gamerulesisrewardsshopenabled) | · | ✓ | · | · | · |
| [IsSDHDToggleEnabled](#c_gamerulesissdhdtoggleenabled) | ✓ | ✓ | · | · | · |
| [IsSelfFoundAllowed](#c_gamerulesisselffoundallowed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsStandard](#c_gamerulesisstandard) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsWoWHack](#c_gamerulesiswowhack) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAlreadyShownOnce](#c_gamerulessetalreadyshownonce) | · | ✓ | · | · | · |
| [SetForeverExperiencePresetPostLogin](#c_gamerulessetforeverexperiencepresetpostlogin) | ✓ | ✓ | · | · | · |
| [SetForeverExperiencePresetPreLogin](#c_gamerulessetforeverexperiencepresetprelogin) | ✓ | ✓ | · | · | · |
| [SetSDHDToggleValue](#c_gamerulessetsdhdtogglevalue) | ✓ | ✓ | · | · | · |
| [ShouldShowGameModeSplashScreen](#c_gamerulesshouldshowgamemodesplashscreen) | · | ✓ | · | · | · |

### C_GameRules.AccountHasSDEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
isSDEnabled = C_GameRules.AccountHasSDEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isSDEnabled` | `bool` |  |

### C_GameRules.AlreadyShownOnce

**Versions:** Retail `[-R---]`

```lua
alreadyShownOnce = C_GameRules.AlreadyShownOnce()
```

| Return | Type | Notes |
|---|---|---|
| `alreadyShownOnce` | `bool` |  |

### C_GameRules.AutoConnectToGameModeRealm

**Versions:** all flavors `[FRETM]`

```lua
C_GameRules.AutoConnectToGameModeRealm(gameModeRecordID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.DoesGameModeHavePromo

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

```lua
gameMode = C_GameRules.GetActiveGameMode()
```

| Return | Type | Notes |
|---|---|---|
| `gameMode` | `GameMode` |  |

### C_GameRules.GetActiveGameModeForSplashScreen

**Versions:** Retail `[-R---]`

```lua
activeGameModeForSplashScreen = C_GameRules.GetActiveGameModeForSplashScreen()
```

| Return | Type | Notes |
|---|---|---|
| `activeGameModeForSplashScreen` | `GameMode?` |  |

### C_GameRules.GetActiveGameModeRecIdForSplashScreen

**Versions:** Retail `[-R---]`

```lua
activeGameModeRecIdForSplashScreen = C_GameRules.GetActiveGameModeRecIdForSplashScreen()
```

| Return | Type | Notes |
|---|---|---|
| `activeGameModeRecIdForSplashScreen` | `number?` |  |

### C_GameRules.GetCurrentEventRealmQueues

**Versions:** all flavors `[FRETM]`

```lua
eventRealmQueues = C_GameRules.GetCurrentEventRealmQueues()
```

| Return | Type | Notes |
|---|---|---|
| `eventRealmQueues` | [`EventRealmQueues`](GameRulesConstants.md#eventrealmqueues) |  |

### C_GameRules.GetCurrentGameModeDisplayInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_GameRules.GetCurrentGameModeDisplayInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`GameModeDisplayInfo?`](#gamemodedisplayinfo) |  |

### C_GameRules.GetCurrentGameModeRecordID

**Versions:** all flavors `[FRETM]`

```lua
gameModeRecordID = C_GameRules.GetCurrentGameModeRecordID()
```

| Return | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

### C_GameRules.GetDisplayedGameModeRecordIDAtIndex

**Versions:** all flavors `[FRETM]`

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

### C_GameRules.GetForeverExperiencePreset

**Versions:** Forever, Retail `[FR---]`

```lua
preset = C_GameRules.GetForeverExperiencePreset()
```

| Return | Type | Notes |
|---|---|---|
| `preset` | [`ForeverExperiencePreset?`](#foreverexperiencepreset) |  |

### C_GameRules.GetGameModeDisplayInfoByRecordID

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

```lua
screenName = C_GameRules.GetGameModeGlueScreenName()
```

| Return | Type | Notes |
|---|---|---|
| `screenName` | `cstring` |  |

### C_GameRules.GetGameModePromoGlobalString

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

```lua
numDisplayedGameModes = C_GameRules.GetNumDisplayedGameModes()
```

| Return | Type | Notes |
|---|---|---|
| `numDisplayedGameModes` | `number` |  |

### C_GameRules.IsAccountKeyBindingsEnabled

**Versions:** Retail `[-R---]`

```lua
active = C_GameRules.IsAccountKeyBindingsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsCharacterlessLoginActive

**Versions:** all flavors `[FRETM]`

```lua
active = C_GameRules.IsCharacterlessLoginActive()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsClassAllowedForGameMode

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

```lua
active = C_GameRules.IsHardcoreActive()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsMultiActionBarVisibilityForced

**Versions:** all flavors `[FRETM]`

```lua
valid = C_GameRules.IsMultiActionBarVisibilityForced()
```

| Return | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

### C_GameRules.IsPersonalResourceDisplayEnabled

**Versions:** all flavors `[FRETM]`

```lua
isPersonalResourceDisplayEnabled = C_GameRules.IsPersonalResourceDisplayEnabled()
```

> Checks the game rule as well as nameplateShowSelf

| Return | Type | Notes |
|---|---|---|
| `isPersonalResourceDisplayEnabled` | `bool` |  |

### C_GameRules.IsPlunderstorm

**Versions:** all flavors `[FRETM]`

```lua
active = C_GameRules.IsPlunderstorm()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsRewardsShopEnabled

**Versions:** Retail `[-R---]`

```lua
enabled = C_GameRules.IsRewardsShopEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_GameRules.IsSDHDToggleEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
isEnabled = C_GameRules.IsSDHDToggleEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_GameRules.IsSelfFoundAllowed

**Versions:** all flavors `[FRETM]`

```lua
active = C_GameRules.IsSelfFoundAllowed()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsStandard

**Versions:** all flavors `[FRETM]`

```lua
active = C_GameRules.IsStandard()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsWoWHack

**Versions:** all flavors `[FRETM]`

```lua
active = C_GameRules.IsWoWHack()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.SetAlreadyShownOnce

**Versions:** Retail `[-R---]`

```lua
C_GameRules.SetAlreadyShownOnce(alreadyShownOnce)
```

| Argument | Type | Notes |
|---|---|---|
| `alreadyShownOnce` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.SetForeverExperiencePresetPostLogin

**Versions:** Forever, Retail `[FR---]`

```lua
C_GameRules.SetForeverExperiencePresetPostLogin(preset)
```

| Argument | Type | Notes |
|---|---|---|
| `preset` | [`ForeverExperiencePreset`](#foreverexperiencepreset) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.SetForeverExperiencePresetPreLogin

**Versions:** Forever, Retail `[FR---]`

```lua
C_GameRules.SetForeverExperiencePresetPreLogin(preset)
```

| Argument | Type | Notes |
|---|---|---|
| `preset` | [`ForeverExperiencePreset`](#foreverexperiencepreset) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.SetSDHDToggleValue

**Versions:** Forever, Retail `[FR---]`

```lua
C_GameRules.SetSDHDToggleValue(setToSD, usageLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `setToSD` | `bool` |  |
| `usageLocation` | [`SdToggleUsageLocationUI`](#sdtoggleusagelocationui) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.ShouldShowGameModeSplashScreen

**Versions:** Retail `[-R---]`

```lua
shouldShowGameModeSplashScreen = C_GameRules.ShouldShowGameModeSplashScreen()
```

| Return | Type | Notes |
|---|---|---|
| `shouldShowGameModeSplashScreen` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ACTIVE_GAME_MODE_UPDATED](#active_game_mode_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AVAILABLE_GAME_MODES_UPDATED](#available_game_modes_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EVENT_REALM_QUEUES_UPDATED](#event_realm_queues_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GAME_MODE_DISPLAY_INFO_UPDATED](#game_mode_display_info_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GAME_MODE_DISPLAY_MODE_TOGGLE_DISABLED](#game_mode_display_mode_toggle_disabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GAME_RULES_CHANGED](#game_rules_changed) | ✓ | ✓ | · | · | · |
| [SETTINGS_HEADER_TEXT_UPDATE](#settings_header_text_update) | ✓ | ✓ | · | · | · |

### ACTIVE_GAME_MODE_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `gameMode` | `GameMode` |  |

Flags: `SynchronousEvent`

### AVAILABLE_GAME_MODES_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### EVENT_REALM_QUEUES_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `eventRealmQueues` | [`EventRealmQueues`](GameRulesConstants.md#eventrealmqueues) |  |

Flags: `SynchronousEvent`

### GAME_MODE_DISPLAY_INFO_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GAME_MODE_DISPLAY_MODE_TOGGLE_DISABLED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |
| `disabled` | `bool` |  |

Flags: `SynchronousEvent`

### GAME_RULES_CHANGED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SETTINGS_HEADER_TEXT_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ForeverExperiencePreset

Lua: `Enum.ForeverExperiencePreset`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Classic` | 0 |
| `Enhanced` | 1 |

### GameModeDisplayInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `logo` | `fileID` |  |
| `logoHeight` | `number` |  |
| `logoVerticalOffset` | `number` |  |
| `logoShrunkenHeight` | `number` |  |
| `logoUsesDarkBackdrop` | `bool` |  |
| `characterCreateExtraHeight` | `number` |  |
| `characterCreateOuterBorder` | `fileID` |  |

### SdToggleUsageLocationUI

Lua: `Enum.SdToggleUsageLocationUI`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `BeforeLogin` | 0 |
| `CharacterCreation` | 1 |
| `BarberShop` | 2 |
| `OptionsMenu` | 3 |
