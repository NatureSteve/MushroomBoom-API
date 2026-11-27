# UnitHealPredictionCalculatorAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** UnitHealPredictionCalculatorAPI
- **Source file(s):** `UnitHealPredictionCalculatorAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [EvaluateCurrentHealthPercent](#objevaluatecurrenthealthpercent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EvaluateMissingHealthPercent](#objevaluatemissinghealthpercent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentHealth](#objgetcurrenthealth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentHealthPercent](#objgetcurrenthealthpercent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDamageAbsorbClampMode](#objgetdamageabsorbclampmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDamageAbsorbs](#objgetdamageabsorbs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHealAbsorbClampMode](#objgethealabsorbclampmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHealAbsorbMode](#objgethealabsorbmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHealAbsorbs](#objgethealabsorbs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIncomingHealClampMode](#objgetincominghealclampmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIncomingHealOverflowPercent](#objgetincominghealoverflowpercent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIncomingHeals](#objgetincomingheals) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaximumDamageAbsorbs](#objgetmaximumdamageabsorbs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaximumHealAbsorbs](#objgetmaximumhealabsorbs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaximumHealth](#objgetmaximumhealth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaximumHealthMode](#objgetmaximumhealthmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaximumIncomingHeals](#objgetmaximumincomingheals) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMissingHealth](#objgetmissinghealth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMissingHealthPercent](#objgetmissinghealthpercent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPredictedValues](#objgetpredictedvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTotalDamageAbsorbs](#objgettotaldamageabsorbs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTotalHealAbsorbs](#objgettotalhealabsorbs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTotalIncomingHeals](#objgettotalincomingheals) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTotalIncomingHealsFromHealer](#objgettotalincominghealsfromhealer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasSecretValues](#objhassecretvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Reset](#objreset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetPredictedValues](#objresetpredictedvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDamageAbsorbClampMode](#objsetdamageabsorbclampmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHealAbsorbClampMode](#objsethealabsorbclampmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHealAbsorbMode](#objsethealabsorbmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIncomingHealClampMode](#objsetincominghealclampmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIncomingHealOverflowPercent](#objsetincominghealoverflowpercent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMaximumHealthMode](#objsetmaximumhealthmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPredictedValues](#objsetpredictedvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetToDefaults](#objsettodefaults) | ✓ | ✓ | ✓ | ✓ | ✓ |

### EvaluateCurrentHealthPercent

**Versions:** all flavors `[FRETM]`

```lua
result = obj:EvaluateCurrentHealthPercent(curve)
```

> Calculates the percentage of current unit health and evaluates it against the supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### EvaluateMissingHealthPercent

**Versions:** all flavors `[FRETM]`

```lua
result = obj:EvaluateMissingHealthPercent(curve)
```

> Calculates the percentage of missing unit health and evaluates it against the supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetCurrentHealth

**Versions:** all flavors `[FRETM]`

```lua
currentHealth = obj:GetCurrentHealth()
```

> Returns the base amount of unit health.

| Return | Type | Notes |
|---|---|---|
| `currentHealth` | `number` |  |

### GetCurrentHealthPercent

**Versions:** all flavors `[FRETM]`

```lua
currentHealthPercent = obj:GetCurrentHealthPercent()
```

> Returns the percentage of current unit health.

| Return | Type | Notes |
|---|---|---|
| `currentHealthPercent` | `number` |  |

### GetDamageAbsorbClampMode

**Versions:** all flavors `[FRETM]`

```lua
damageAbsorbClampMode = obj:GetDamageAbsorbClampMode()
```

> Returns the configured damage absorb clamping mode.

| Return | Type | Notes |
|---|---|---|
| `damageAbsorbClampMode` | [`UnitDamageAbsorbClampMode`](UnitHealPredictionCalculatorShared.md#unitdamageabsorbclampmode) |  |

Flags: `ReturnsNeverSecret`

### GetDamageAbsorbs

**Versions:** all flavors `[FRETM]`

```lua
amount, clamped = obj:GetDamageAbsorbs()
```

> Calculates damage absorb values and clamping according to the configured options.

| Return | Type | Notes |
|---|---|---|
| `amount` | `number` | Amount of applied damage absorb affects with potential reductions from clamping included. |
| `clamped` | `bool` | If true, the value is in excess of the clamp boundary. |

### GetHealAbsorbClampMode

**Versions:** all flavors `[FRETM]`

```lua
healAbsorbClampMode = obj:GetHealAbsorbClampMode()
```

> Returns the configured heal absorb clamping mode.

| Return | Type | Notes |
|---|---|---|
| `healAbsorbClampMode` | [`UnitHealAbsorbClampMode`](UnitHealPredictionCalculatorShared.md#unithealabsorbclampmode) |  |

Flags: `ReturnsNeverSecret`

### GetHealAbsorbMode

**Versions:** all flavors `[FRETM]`

```lua
healAbsorbMode = obj:GetHealAbsorbMode()
```

> Returns the configured heal absorb processing mode.

| Return | Type | Notes |
|---|---|---|
| `healAbsorbMode` | [`UnitHealAbsorbMode`](UnitHealPredictionCalculatorShared.md#unithealabsorbmode) |  |

Flags: `ReturnsNeverSecret`

### GetHealAbsorbs

**Versions:** all flavors `[FRETM]`

```lua
amount, clamped = obj:GetHealAbsorbs()
```

> Calculates heal absorb values and clamping according to the configured options.

| Return | Type | Notes |
|---|---|---|
| `amount` | `number` | Amount of applied heal absorb affects with potential reductions from incoming heals and clamping included. |
| `clamped` | `bool` | If true, the value is in excess of the clamp boundary. |

### GetIncomingHealClampMode

**Versions:** all flavors `[FRETM]`

```lua
incomingHealClampMode = obj:GetIncomingHealClampMode()
```

> Returns the configured incoming heal clamping mode.

| Return | Type | Notes |
|---|---|---|
| `incomingHealClampMode` | [`UnitIncomingHealClampMode`](UnitHealPredictionCalculatorShared.md#unitincominghealclampmode) |  |

Flags: `ReturnsNeverSecret`

### GetIncomingHealOverflowPercent

**Versions:** all flavors `[FRETM]`

```lua
incomingHealOverflowPercent = obj:GetIncomingHealOverflowPercent()
```

> Returns the configured incoming heal maximum overflow percentage.

| Return | Type | Notes |
|---|---|---|
| `incomingHealOverflowPercent` | `number` |  |

Flags: `ReturnsNeverSecret`

### GetIncomingHeals

**Versions:** all flavors `[FRETM]`

```lua
amount, amountFromHealer, amountFromOthers, clamped = obj:GetIncomingHeals()
```

> Calculates incoming heal values and clamping according to the configured options.

| Return | Type | Notes |
|---|---|---|
| `amount` | `number` | Amount of incoming heals across all units with potential reductions from heal absorb effects included. |
| `amountFromHealer` | `number` | Amount of incoming heals from the healer unit. Will never exceed the all-units value. |
| `amountFromOthers` | `number` | Amount of incoming heals from units other than theh healer. Calculated as the difference between amount and amount-from-healer. |
| `clamped` | `bool` | If true, the value is in excess of the clamp boundary. |

### GetMaximumDamageAbsorbs

**Versions:** all flavors `[FRETM]`

```lua
maximumDamageAbsorbs = obj:GetMaximumDamageAbsorbs()
```

> Returns the maximum clamping amount for damage absorbs.

| Return | Type | Notes |
|---|---|---|
| `maximumDamageAbsorbs` | `number` |  |

### GetMaximumHealAbsorbs

**Versions:** all flavors `[FRETM]`

```lua
maximumHealAbsorbs = obj:GetMaximumHealAbsorbs()
```

> Returns the maximum clamping amount for heal absorbs.

| Return | Type | Notes |
|---|---|---|
| `maximumHealAbsorbs` | `number` |  |

### GetMaximumHealth

**Versions:** all flavors `[FRETM]`

```lua
maximumHealth = obj:GetMaximumHealth()
```

> Returns the base amount of maximum unit health.

| Return | Type | Notes |
|---|---|---|
| `maximumHealth` | `number` |  |

### GetMaximumHealthMode

**Versions:** all flavors `[FRETM]`

```lua
maximumHealthMode = obj:GetMaximumHealthMode()
```

> Returns the configured maximum health mode.

| Return | Type | Notes |
|---|---|---|
| `maximumHealthMode` | [`UnitMaximumHealthMode`](UnitHealPredictionCalculatorShared.md#unitmaximumhealthmode) |  |

Flags: `ReturnsNeverSecret`

### GetMaximumIncomingHeals

**Versions:** all flavors `[FRETM]`

```lua
maximumIncomingHeals = obj:GetMaximumIncomingHeals()
```

> Returns the maximum clamping amount for incoming heals.

| Return | Type | Notes |
|---|---|---|
| `maximumIncomingHeals` | `number` |  |

### GetMissingHealth

**Versions:** all flavors `[FRETM]`

```lua
missingHealth = obj:GetMissingHealth()
```

> Returns the base amount of missing unit health.

| Return | Type | Notes |
|---|---|---|
| `missingHealth` | `number` |  |

### GetMissingHealthPercent

**Versions:** all flavors `[FRETM]`

```lua
missingHealthPercent = obj:GetMissingHealthPercent()
```

> Returns the percentage of missing unit health.

| Return | Type | Notes |
|---|---|---|
| `missingHealthPercent` | `number` |  |

### GetPredictedValues

**Versions:** all flavors `[FRETM]`

```lua
predictedValues = obj:GetPredictedValues()
```

> Returns the raw total figures used for data calculations.

| Return | Type | Notes |
|---|---|---|
| `predictedValues` | [`UnitHealPredictionValues`](UnitHealPredictionCalculatorShared.md#unithealpredictionvalues) |  |

### GetTotalDamageAbsorbs

**Versions:** all flavors `[FRETM]`

```lua
totalDamageAbsorbs = obj:GetTotalDamageAbsorbs()
```

> Returns the base total amount of all applied damage absorb shields.

| Return | Type | Notes |
|---|---|---|
| `totalDamageAbsorbs` | `number` |  |

### GetTotalHealAbsorbs

**Versions:** all flavors `[FRETM]`

```lua
totalHealAbsorbs = obj:GetTotalHealAbsorbs()
```

> Returns the base total amount of all applied heal absorption effects.

| Return | Type | Notes |
|---|---|---|
| `totalHealAbsorbs` | `number` |  |

### GetTotalIncomingHeals

**Versions:** all flavors `[FRETM]`

```lua
totalIncomingHeals = obj:GetTotalIncomingHeals()
```

> Returns the base total amount of all incoming heals.

| Return | Type | Notes |
|---|---|---|
| `totalIncomingHeals` | `number` |  |

### GetTotalIncomingHealsFromHealer

**Versions:** all flavors `[FRETM]`

```lua
totalIncomingHealsFromHealer = obj:GetTotalIncomingHealsFromHealer()
```

> Returns the base total amount of all incoming heals from the healer unit, if any.

| Return | Type | Notes |
|---|---|---|
| `totalIncomingHealsFromHealer` | `number` |  |

### HasSecretValues

**Versions:** all flavors `[FRETM]`

```lua
hasSecretValues = obj:HasSecretValues()
```

> Returns true if the object has been configured with any secret values.

| Return | Type | Notes |
|---|---|---|
| `hasSecretValues` | `bool` |  |

Flags: `ReturnsNeverSecret`

### Reset

**Versions:** all flavors `[FRETM]`

```lua
obj:Reset()
```

> Resets all stored state on the object.

### ResetPredictedValues

**Versions:** all flavors `[FRETM]`

```lua
obj:ResetPredictedValues()
```

> Resets all stored healing values used for calculations.

### SetDamageAbsorbClampMode

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDamageAbsorbClampMode(damageAbsorbClampMode)
```

> Changes the clamping mode used when calculating damage absorb amounts.

| Argument | Type | Notes |
|---|---|---|
| `damageAbsorbClampMode` | [`UnitDamageAbsorbClampMode`](UnitHealPredictionCalculatorShared.md#unitdamageabsorbclampmode) |  |

Flags: `SecretArguments=NotAllowed`

### SetHealAbsorbClampMode

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHealAbsorbClampMode(healAbsorbClampMode)
```

> Changes the clamping mode used when calculating heal absorb amounts.

| Argument | Type | Notes |
|---|---|---|
| `healAbsorbClampMode` | [`UnitHealAbsorbClampMode`](UnitHealPredictionCalculatorShared.md#unithealabsorbclampmode) |  |

Flags: `SecretArguments=NotAllowed`

### SetHealAbsorbMode

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHealAbsorbMode(healAbsorbMode)
```

> Changes the processing mode used when calculating both heal absorb and incoming heal amounts.

| Argument | Type | Notes |
|---|---|---|
| `healAbsorbMode` | [`UnitHealAbsorbMode`](UnitHealPredictionCalculatorShared.md#unithealabsorbmode) |  |

Flags: `SecretArguments=NotAllowed`

### SetIncomingHealClampMode

**Versions:** all flavors `[FRETM]`

```lua
obj:SetIncomingHealClampMode(incomingHealClampMode)
```

> Changes the clamping mode used when calculating incoming heal amounts.

| Argument | Type | Notes |
|---|---|---|
| `incomingHealClampMode` | [`UnitIncomingHealClampMode`](UnitHealPredictionCalculatorShared.md#unitincominghealclampmode) |  |

Flags: `SecretArguments=NotAllowed`

### SetIncomingHealOverflowPercent

**Versions:** all flavors `[FRETM]`

```lua
obj:SetIncomingHealOverflowPercent(incomingHealOverflowPercent)
```

> Changes the maximum overflow percentage for incoming heals. Increasing this to a value over 1.0 will mean that incoming heals can extend beyond maximum health.

| Argument | Type | Notes |
|---|---|---|
| `incomingHealOverflowPercent` | `number` |  |

Flags: `SecretArguments=NotAllowed`

### SetMaximumHealthMode

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMaximumHealthMode(maximumHealthMode)
```

> Changes the calculation mode for maximum health values used for clamping.

| Argument | Type | Notes |
|---|---|---|
| `maximumHealthMode` | [`UnitMaximumHealthMode`](UnitHealPredictionCalculatorShared.md#unitmaximumhealthmode) |  |

Flags: `SecretArguments=NotAllowed`

### SetPredictedValues

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPredictedValues(predictedValues)
```

> Sets the healing values used for all calculations.

| Argument | Type | Notes |
|---|---|---|
| `predictedValues` | [`UnitHealPredictionValues`](UnitHealPredictionCalculatorShared.md#unithealpredictionvalues) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetToDefaults

**Versions:** all flavors `[FRETM]`

```lua
obj:SetToDefaults()
```

> Resets all state on the object, and clears the secret values flag.
