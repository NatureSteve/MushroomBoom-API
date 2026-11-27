# Expansion

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Expansion
- **Source file(s):** `ExpansionDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CanUpgradeToCurrentExpansion](#canupgradetocurrentexpansion) | ✓ | ✓ | ✓ | ✓ |
| [DoesCurrentLocaleSellExpansionLevels](#doescurrentlocalesellexpansionlevels) | ✓ | ✓ | ✓ | ✓ |
| [GetAccountExpansionLevel](#getaccountexpansionlevel) | ✓ | ✓ | ✓ | ✓ |
| [GetClientDisplayExpansionLevel](#getclientdisplayexpansionlevel) | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentRegionName](#getcurrentregionname) | ✓ | · | · | · |
| [GetExpansionDisplayInfo](#getexpansiondisplayinfo) | ✓ | ✓ | ✓ | ✓ |
| [GetExpansionForLevel](#getexpansionforlevel) | ✓ | ✓ | ✓ | ✓ |
| [GetExpansionLevel](#getexpansionlevel) | ✓ | ✓ | ✓ | ✓ |
| [GetExpansionTrialInfo](#getexpansiontrialinfo) | ✓ | ✓ | ✓ | ✓ |
| [GetMaxLevelForExpansionLevel](#getmaxlevelforexpansionlevel) | ✓ | ✓ | ✓ | ✓ |
| [GetMaxLevelForLatestExpansion](#getmaxlevelforlatestexpansion) | ✓ | ✓ | ✓ | ✓ |
| [GetMaxLevelForPlayerExpansion](#getmaxlevelforplayerexpansion) | ✓ | ✓ | ✓ | ✓ |
| [GetMaximumExpansionLevel](#getmaximumexpansionlevel) | ✓ | ✓ | ✓ | ✓ |
| [GetMinimumExpansionLevel](#getminimumexpansionlevel) | ✓ | ✓ | ✓ | ✓ |
| [GetNumExpansions](#getnumexpansions) | ✓ | ✓ | ✓ | ✓ |
| [GetServerExpansionLevel](#getserverexpansionlevel) | ✓ | ✓ | ✓ | ✓ |
| [GetUpgradeExpansionLevel](#getupgradeexpansionlevel) | ✓ | · | · | · |
| [IsDemonHunterAvailable](#isdemonhunteravailable) | ✓ | · | · | · |
| [IsExpansionTrial](#isexpansiontrial) | ✓ | ✓ | ✓ | ✓ |
| [IsTrialAccount](#istrialaccount) | ✓ | ✓ | ✓ | ✓ |
| [IsVeteranTrialAccount](#isveterantrialaccount) | ✓ | ✓ | ✓ | ✓ |
| [SendSubscriptionInterstitialResponse](#sendsubscriptioninterstitialresponse) | ✓ | · | · | · |
| [ShouldShowExpansionUpgradeBanner](#shouldshowexpansionupgradebanner) | ✓ | · | · | · |

### CanUpgradeToCurrentExpansion

**Versions:** all flavors `[RETM]`

```lua
canUpgradeExpansion = CanUpgradeToCurrentExpansion()
```

| Return | Type | Notes |
|---|---|---|
| `canUpgradeExpansion` | `bool` |  |

### DoesCurrentLocaleSellExpansionLevels

**Versions:** all flavors `[RETM]`

```lua
regionSellsExpansions = DoesCurrentLocaleSellExpansionLevels()
```

| Return | Type | Notes |
|---|---|---|
| `regionSellsExpansions` | `bool` |  |

### GetAccountExpansionLevel

**Versions:** all flavors `[RETM]`

```lua
expansionLevel = GetAccountExpansionLevel()
```

| Return | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

### GetClientDisplayExpansionLevel

**Versions:** all flavors `[RETM]`

```lua
expansionLevel = GetClientDisplayExpansionLevel()
```

| Return | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

### GetCurrentRegionName

**Versions:** Retail `[R---]`

```lua
regionName = GetCurrentRegionName()
```

| Return | Type | Notes |
|---|---|---|
| `regionName` | `cstring` |  |

### GetExpansionDisplayInfo

**Versions:** all flavors `[RETM]`

```lua
info = GetExpansionDisplayInfo(expansionLevel, desiredReleaseType?)
```

| Argument | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |
| `desiredReleaseType` | [`ReleaseType?`](ExpansionConstants.md#releasetype) |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`ExpansionDisplayInfo?`](#expansiondisplayinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetExpansionForLevel

**Versions:** all flavors `[RETM]`

```lua
expansionLevel = GetExpansionForLevel(playerLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### GetExpansionLevel

**Versions:** all flavors `[RETM]`

```lua
expansionLevel = GetExpansionLevel()
```

| Return | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

### GetExpansionTrialInfo

**Versions:** all flavors `[RETM]`

```lua
isExpansionTrialAccount, expansionTrialRemainingSeconds = GetExpansionTrialInfo()
```

| Return | Type | Notes |
|---|---|---|
| `isExpansionTrialAccount` | `bool` |  |
| `expansionTrialRemainingSeconds` | `time_t?` |  |

### GetMaxLevelForExpansionLevel

**Versions:** all flavors `[RETM]`

```lua
maxLevel = GetMaxLevelForExpansionLevel(expansionLevel)
```

> Maps an expansion level to a maximum character level for that expansion.

| Argument | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `maxLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetMaxLevelForLatestExpansion

**Versions:** all flavors `[RETM]`

```lua
maxLevel = GetMaxLevelForLatestExpansion()
```

| Return | Type | Notes |
|---|---|---|
| `maxLevel` | `number` |  |

### GetMaxLevelForPlayerExpansion

**Versions:** all flavors `[RETM]`

```lua
maxLevel = GetMaxLevelForPlayerExpansion()
```

| Return | Type | Notes |
|---|---|---|
| `maxLevel` | `number` |  |

### GetMaximumExpansionLevel

**Versions:** all flavors `[RETM]`

```lua
expansionLevel = GetMaximumExpansionLevel()
```

| Return | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

### GetMinimumExpansionLevel

**Versions:** all flavors `[RETM]`

```lua
expansionLevel = GetMinimumExpansionLevel()
```

| Return | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

### GetNumExpansions

**Versions:** all flavors `[RETM]`

```lua
numExpansions = GetNumExpansions()
```

| Return | Type | Notes |
|---|---|---|
| `numExpansions` | `number` |  |

### GetServerExpansionLevel

**Versions:** all flavors `[RETM]`

```lua
serverExpansionLevel = GetServerExpansionLevel()
```

| Return | Type | Notes |
|---|---|---|
| `serverExpansionLevel` | `number` |  |

### GetUpgradeExpansionLevel

**Versions:** Retail `[R---]`

```lua
upgradeExpansionLevel = GetUpgradeExpansionLevel()
```

| Return | Type | Notes |
|---|---|---|
| `upgradeExpansionLevel` | `number` |  |

### IsDemonHunterAvailable

**Versions:** Retail `[R---]`

```lua
available = IsDemonHunterAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `available` | `bool` |  |

### IsExpansionTrial

**Versions:** all flavors `[RETM]`

```lua
isExpansionTrialAccount = IsExpansionTrial()
```

| Return | Type | Notes |
|---|---|---|
| `isExpansionTrialAccount` | `bool` |  |

### IsTrialAccount

**Versions:** all flavors `[RETM]`

```lua
isTrialAccount = IsTrialAccount()
```

| Return | Type | Notes |
|---|---|---|
| `isTrialAccount` | `bool` |  |

### IsVeteranTrialAccount

**Versions:** all flavors `[RETM]`

```lua
isVeteranTrialAccount = IsVeteranTrialAccount()
```

| Return | Type | Notes |
|---|---|---|
| `isVeteranTrialAccount` | `bool` |  |

### SendSubscriptionInterstitialResponse

**Versions:** Retail `[R---]`

```lua
SendSubscriptionInterstitialResponse(response)
```

| Argument | Type | Notes |
|---|---|---|
| `response` | [`SubscriptionInterstitialResponseType`](#subscriptioninterstitialresponsetype) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### ShouldShowExpansionUpgradeBanner

**Versions:** Retail `[R---]`

```lua
showUpgradeBanner = ShouldShowExpansionUpgradeBanner()
```

| Return | Type | Notes |
|---|---|---|
| `showUpgradeBanner` | `bool` |  |

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [MAX_EXPANSION_LEVEL_UPDATED](#max_expansion_level_updated) | ✓ | ✓ | ✓ | ✓ |
| [MIN_EXPANSION_LEVEL_UPDATED](#min_expansion_level_updated) | ✓ | ✓ | ✓ | ✓ |
| [SHOW_SUBSCRIPTION_INTERSTITIAL](#show_subscription_interstitial) | ✓ | · | · | · |

### MAX_EXPANSION_LEVEL_UPDATED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### MIN_EXPANSION_LEVEL_UPDATED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### SHOW_SUBSCRIPTION_INTERSTITIAL

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`SubscriptionInterstitialType`](#subscriptioninterstitialtype) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ExpansionDisplayInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `logo` | `fileID` |  |
| `banner` | `textureAtlas` |  |
| `features` | [`ExpansionDisplayInfoFeature[]`](#expansiondisplayinfofeature) |  |
| `highResBackgroundID` | `fileID` |  |
| `lowResBackgroundID` | `fileID` |  |
| `textureKit` | `textureKit` |  |
| `glueAmbianceSoundKit` | `number?` |  |
| `glueMusicSoundKit` | `number?` |  |
| `glueCreditsSoundKit` | `number?` |  |

### ExpansionDisplayInfoFeature

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `icon` | `fileID` |  |
| `text` | `cstring` |  |

### SubscriptionInterstitialResponseType

Lua: `Enum.SubscriptionInterstitialResponseType`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Clicked` | 0 |
| `Closed` | 1 |
| `WebRedirect` | 2 |

### SubscriptionInterstitialType

Lua: `Enum.SubscriptionInterstitialType`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Standard` | 0 |
| `LeftNpeArea` | 1 |
| `MaxLevel` | 2 |
