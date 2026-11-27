# C_CovenantSanctumUI

- **Present in:** Retail
- **Namespace:** `C_CovenantSanctumUI` (functions are called as `C_CovenantSanctumUI.Name(...)`)
- **Blizzard system name(s):** CovenantSanctumUI
- **Source file(s):** `CovenantSanctumDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CanAccessReservoir](#c_covenantsanctumuicanaccessreservoir) | ✓ | · | · | · |
| [CanDepositAnima](#c_covenantsanctumuicandepositanima) | ✓ | · | · | · |
| [DepositAnima](#c_covenantsanctumuidepositanima) | ✓ | · | · | · |
| [EndInteraction](#c_covenantsanctumuiendinteraction) | ✓ | · | · | · |
| [GetAnimaInfo](#c_covenantsanctumuigetanimainfo) | ✓ | · | · | · |
| [GetCurrentTalentTreeID](#c_covenantsanctumuigetcurrenttalenttreeid) | ✓ | · | · | · |
| [GetFeatures](#c_covenantsanctumuigetfeatures) | ✓ | · | · | · |
| [GetRenownLevel](#c_covenantsanctumuigetrenownlevel) | ✓ | · | · | · |
| [GetRenownLevels](#c_covenantsanctumuigetrenownlevels) | ✓ | · | · | · |
| [GetRenownRewardsForLevel](#c_covenantsanctumuigetrenownrewardsforlevel) | ✓ | · | · | · |
| [GetSanctumType](#c_covenantsanctumuigetsanctumtype) | ✓ | · | · | · |
| [GetSoulCurrencies](#c_covenantsanctumuigetsoulcurrencies) | ✓ | · | · | · |
| [HasMaximumRenown](#c_covenantsanctumuihasmaximumrenown) | ✓ | · | · | · |
| [IsPlayerInRenownCatchUpMode](#c_covenantsanctumuiisplayerinrenowncatchupmode) | ✓ | · | · | · |
| [IsWeeklyRenownCapped](#c_covenantsanctumuiisweeklyrenowncapped) | ✓ | · | · | · |
| [RequestCatchUpState](#c_covenantsanctumuirequestcatchupstate) | ✓ | · | · | · |

### C_CovenantSanctumUI.CanAccessReservoir

**Versions:** Retail `[R---]`

```lua
canAccess = C_CovenantSanctumUI.CanAccessReservoir()
```

| Return | Type | Notes |
|---|---|---|
| `canAccess` | `bool` |  |

### C_CovenantSanctumUI.CanDepositAnima

**Versions:** Retail `[R---]`

```lua
canDeposit = C_CovenantSanctumUI.CanDepositAnima()
```

| Return | Type | Notes |
|---|---|---|
| `canDeposit` | `bool` |  |

### C_CovenantSanctumUI.DepositAnima

**Versions:** Retail `[R---]`

```lua
C_CovenantSanctumUI.DepositAnima()
```

### C_CovenantSanctumUI.EndInteraction

**Versions:** Retail `[R---]`

```lua
C_CovenantSanctumUI.EndInteraction()
```

### C_CovenantSanctumUI.GetAnimaInfo

**Versions:** Retail `[R---]`

```lua
currencyID, maxDisplayableValue = C_CovenantSanctumUI.GetAnimaInfo()
```

| Return | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `maxDisplayableValue` | `number` |  |

### C_CovenantSanctumUI.GetCurrentTalentTreeID

**Versions:** Retail `[R---]`

```lua
currentTalentTreeID = C_CovenantSanctumUI.GetCurrentTalentTreeID()
```

| Return | Type | Notes |
|---|---|---|
| `currentTalentTreeID` | `number?` |  |

### C_CovenantSanctumUI.GetFeatures

**Versions:** Retail `[R---]`

```lua
features = C_CovenantSanctumUI.GetFeatures()
```

| Return | Type | Notes |
|---|---|---|
| `features` | [`CovenantSanctumFeatureInfo[]`](#covenantsanctumfeatureinfo) |  |

### C_CovenantSanctumUI.GetRenownLevel

**Versions:** Retail `[R---]`

```lua
level = C_CovenantSanctumUI.GetRenownLevel()
```

| Return | Type | Notes |
|---|---|---|
| `level` | `number` |  |

### C_CovenantSanctumUI.GetRenownLevels

**Versions:** Retail `[R---]`

```lua
levels = C_CovenantSanctumUI.GetRenownLevels(covenantID)
```

| Argument | Type | Notes |
|---|---|---|
| `covenantID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `levels` | [`CovenantSanctumRenownLevelInfo[]`](#covenantsanctumrenownlevelinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CovenantSanctumUI.GetRenownRewardsForLevel

**Versions:** Retail `[R---]`

```lua
rewards = C_CovenantSanctumUI.GetRenownRewardsForLevel(covenantID, renownLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `covenantID` | `number` |  |
| `renownLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `rewards` | [`CovenantSanctumRenownRewardInfo[]`](#covenantsanctumrenownrewardinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CovenantSanctumUI.GetSanctumType

**Versions:** Retail `[R---]`

```lua
sanctumType = C_CovenantSanctumUI.GetSanctumType()
```

| Return | Type | Notes |
|---|---|---|
| `sanctumType` | [`GarrTalentFeatureSubtype?`](GarrisonConstants.md#garrtalentfeaturesubtype) |  |

### C_CovenantSanctumUI.GetSoulCurrencies

**Versions:** Retail `[R---]`

```lua
currencyIDs = C_CovenantSanctumUI.GetSoulCurrencies()
```

| Return | Type | Notes |
|---|---|---|
| `currencyIDs` | `number[]` |  |

### C_CovenantSanctumUI.HasMaximumRenown

**Versions:** Retail `[R---]`

```lua
hasMaxRenown = C_CovenantSanctumUI.HasMaximumRenown()
```

| Return | Type | Notes |
|---|---|---|
| `hasMaxRenown` | `bool` |  |

### C_CovenantSanctumUI.IsPlayerInRenownCatchUpMode

**Versions:** Retail `[R---]`

```lua
isInCatchUpMode = C_CovenantSanctumUI.IsPlayerInRenownCatchUpMode()
```

| Return | Type | Notes |
|---|---|---|
| `isInCatchUpMode` | `bool` |  |

### C_CovenantSanctumUI.IsWeeklyRenownCapped

**Versions:** Retail `[R---]`

```lua
isWeeklyCapped = C_CovenantSanctumUI.IsWeeklyRenownCapped()
```

| Return | Type | Notes |
|---|---|---|
| `isWeeklyCapped` | `bool` |  |

### C_CovenantSanctumUI.RequestCatchUpState

**Versions:** Retail `[R---]`

```lua
C_CovenantSanctumUI.RequestCatchUpState()
```

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [COVENANT_RENOWN_CATCH_UP_STATE_UPDATE](#covenant_renown_catch_up_state_update) | ✓ | · | · | · |
| [COVENANT_SANCTUM_RENOWN_LEVEL_CHANGED](#covenant_sanctum_renown_level_changed) | ✓ | · | · | · |

### COVENANT_RENOWN_CATCH_UP_STATE_UPDATE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### COVENANT_SANCTUM_RENOWN_LEVEL_CHANGED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `newRenownLevel` | `number` |  |
| `oldRenownLevel` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CovenantSanctumFeatureInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `garrTalentTreeID` | `number` |  |
| `featureType` | `number` |  |
| `uiOrder` | `number` |  |

### CovenantSanctumRenownLevelInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `locked` | `bool` |  |
| `isMilestone` | `bool` |  |
| `isCapstone` | `bool` |  |

### CovenantSanctumRenownRewardInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `uiOrder` | `number` |  |
| `itemID` | `number?` |  |
| `spellID` | `number?` |  |
| `mountID` | `number?` |  |
| `transmogID` | `number?` |  |
| `transmogSetID` | `number?` |  |
| `titleMaskID` | `number?` |  |
| `garrFollowerID` | `number?` |  |
| `transmogIllusionSourceID` | `number?` |  |
| `icon` | `fileID?` |  |
| `name` | `cstring?` |  |
| `description` | `cstring?` |  |
| `toastDescription` | `cstring?` |  |
