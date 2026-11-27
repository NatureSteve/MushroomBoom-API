# C_CovenantSanctumUI

- **Present in:** Forever, Retail
- **Namespace:** `C_CovenantSanctumUI` (functions are called as `C_CovenantSanctumUI.Name(...)`)
- **Blizzard system name(s):** CovenantSanctumUI
- **Source file(s):** `CovenantSanctumDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanAccessReservoir](#c_covenantsanctumuicanaccessreservoir) | ✓ | ✓ | · | · | · |
| [CanDepositAnima](#c_covenantsanctumuicandepositanima) | ✓ | ✓ | · | · | · |
| [DepositAnima](#c_covenantsanctumuidepositanima) | ✓ | ✓ | · | · | · |
| [EndInteraction](#c_covenantsanctumuiendinteraction) | ✓ | ✓ | · | · | · |
| [GetAnimaInfo](#c_covenantsanctumuigetanimainfo) | ✓ | ✓ | · | · | · |
| [GetCurrentTalentTreeID](#c_covenantsanctumuigetcurrenttalenttreeid) | ✓ | ✓ | · | · | · |
| [GetFeatures](#c_covenantsanctumuigetfeatures) | ✓ | ✓ | · | · | · |
| [GetRenownLevel](#c_covenantsanctumuigetrenownlevel) | ✓ | ✓ | · | · | · |
| [GetRenownLevels](#c_covenantsanctumuigetrenownlevels) | ✓ | ✓ | · | · | · |
| [GetRenownRewardsForLevel](#c_covenantsanctumuigetrenownrewardsforlevel) | ✓ | ✓ | · | · | · |
| [GetSanctumType](#c_covenantsanctumuigetsanctumtype) | ✓ | ✓ | · | · | · |
| [GetSoulCurrencies](#c_covenantsanctumuigetsoulcurrencies) | ✓ | ✓ | · | · | · |
| [HasMaximumRenown](#c_covenantsanctumuihasmaximumrenown) | ✓ | ✓ | · | · | · |
| [IsPlayerInRenownCatchUpMode](#c_covenantsanctumuiisplayerinrenowncatchupmode) | ✓ | ✓ | · | · | · |
| [IsWeeklyRenownCapped](#c_covenantsanctumuiisweeklyrenowncapped) | ✓ | ✓ | · | · | · |
| [RequestCatchUpState](#c_covenantsanctumuirequestcatchupstate) | ✓ | ✓ | · | · | · |

### C_CovenantSanctumUI.CanAccessReservoir

**Versions:** Forever, Retail `[FR---]`

```lua
canAccess = C_CovenantSanctumUI.CanAccessReservoir()
```

| Return | Type | Notes |
|---|---|---|
| `canAccess` | `bool` |  |

### C_CovenantSanctumUI.CanDepositAnima

**Versions:** Forever, Retail `[FR---]`

```lua
canDeposit = C_CovenantSanctumUI.CanDepositAnima()
```

| Return | Type | Notes |
|---|---|---|
| `canDeposit` | `bool` |  |

### C_CovenantSanctumUI.DepositAnima

**Versions:** Forever, Retail `[FR---]`

```lua
C_CovenantSanctumUI.DepositAnima()
```

### C_CovenantSanctumUI.EndInteraction

**Versions:** Forever, Retail `[FR---]`

```lua
C_CovenantSanctumUI.EndInteraction()
```

### C_CovenantSanctumUI.GetAnimaInfo

**Versions:** Forever, Retail `[FR---]`

```lua
currencyID, maxDisplayableValue = C_CovenantSanctumUI.GetAnimaInfo()
```

| Return | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `maxDisplayableValue` | `number` |  |

### C_CovenantSanctumUI.GetCurrentTalentTreeID

**Versions:** Forever, Retail `[FR---]`

```lua
currentTalentTreeID = C_CovenantSanctumUI.GetCurrentTalentTreeID()
```

| Return | Type | Notes |
|---|---|---|
| `currentTalentTreeID` | `number?` |  |

### C_CovenantSanctumUI.GetFeatures

**Versions:** Forever, Retail `[FR---]`

```lua
features = C_CovenantSanctumUI.GetFeatures()
```

| Return | Type | Notes |
|---|---|---|
| `features` | [`CovenantSanctumFeatureInfo[]`](#covenantsanctumfeatureinfo) |  |

### C_CovenantSanctumUI.GetRenownLevel

**Versions:** Forever, Retail `[FR---]`

```lua
level = C_CovenantSanctumUI.GetRenownLevel()
```

| Return | Type | Notes |
|---|---|---|
| `level` | `number` |  |

### C_CovenantSanctumUI.GetRenownLevels

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
sanctumType = C_CovenantSanctumUI.GetSanctumType()
```

| Return | Type | Notes |
|---|---|---|
| `sanctumType` | [`GarrTalentFeatureSubtype?`](GarrisonConstants.md#garrtalentfeaturesubtype) |  |

### C_CovenantSanctumUI.GetSoulCurrencies

**Versions:** Forever, Retail `[FR---]`

```lua
currencyIDs = C_CovenantSanctumUI.GetSoulCurrencies()
```

| Return | Type | Notes |
|---|---|---|
| `currencyIDs` | `number[]` |  |

### C_CovenantSanctumUI.HasMaximumRenown

**Versions:** Forever, Retail `[FR---]`

```lua
hasMaxRenown = C_CovenantSanctumUI.HasMaximumRenown()
```

| Return | Type | Notes |
|---|---|---|
| `hasMaxRenown` | `bool` |  |

### C_CovenantSanctumUI.IsPlayerInRenownCatchUpMode

**Versions:** Forever, Retail `[FR---]`

```lua
isInCatchUpMode = C_CovenantSanctumUI.IsPlayerInRenownCatchUpMode()
```

| Return | Type | Notes |
|---|---|---|
| `isInCatchUpMode` | `bool` |  |

### C_CovenantSanctumUI.IsWeeklyRenownCapped

**Versions:** Forever, Retail `[FR---]`

```lua
isWeeklyCapped = C_CovenantSanctumUI.IsWeeklyRenownCapped()
```

| Return | Type | Notes |
|---|---|---|
| `isWeeklyCapped` | `bool` |  |

### C_CovenantSanctumUI.RequestCatchUpState

**Versions:** Forever, Retail `[FR---]`

```lua
C_CovenantSanctumUI.RequestCatchUpState()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [COVENANT_RENOWN_CATCH_UP_STATE_UPDATE](#covenant_renown_catch_up_state_update) | ✓ | ✓ | · | · | · |
| [COVENANT_SANCTUM_RENOWN_LEVEL_CHANGED](#covenant_sanctum_renown_level_changed) | ✓ | ✓ | · | · | · |

### COVENANT_RENOWN_CATCH_UP_STATE_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### COVENANT_SANCTUM_RENOWN_LEVEL_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `newRenownLevel` | `number` |  |
| `oldRenownLevel` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CovenantSanctumFeatureInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `garrTalentTreeID` | `number` |  |
| `featureType` | `number` |  |
| `uiOrder` | `number` |  |

### CovenantSanctumRenownLevelInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `locked` | `bool` |  |
| `isMilestone` | `bool` |  |
| `isCapstone` | `bool` |  |

### CovenantSanctumRenownRewardInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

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
