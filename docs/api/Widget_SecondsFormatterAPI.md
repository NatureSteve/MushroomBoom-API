# SecondsFormatterAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SecondsFormatterAPI
- **Source file(s):** `SecondsFormatterAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanApproximate](#objcanapproximate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanRoundUpIntervals](#objcanroundupintervals) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanRoundUpLastUnit](#objcanrounduplastunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EvaluateDesiredUnitCount](#objevaluatedesiredunitcount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EvaluateMaxInterval](#objevaluatemaxinterval) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EvaluateMinInterval](#objevaluatemininterval) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Format](#objformat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FormatZero](#objformatzero) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetApproximationSeconds](#objgetapproximationseconds) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetConvertToLower](#objgetconverttolower) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDefaultAbbreviation](#objgetdefaultabbreviation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDesiredUnitCount](#objgetdesiredunitcount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDesiredUnitCountCurve](#objgetdesiredunitcountcurve) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxInterval](#objgetmaxinterval) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxIntervalCurve](#objgetmaxintervalcurve) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMillisecondsThreshold](#objgetmillisecondsthreshold) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMinInterval](#objgetmininterval) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMinIntervalCurve](#objgetminintervalcurve) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRounding](#objgetrounding) | ✓ | ✓ | · | · | · |
| [GetStripIntervalWhitespace](#objgetstripintervalwhitespace) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Reset](#objreset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetApproximationSeconds](#objsetapproximationseconds) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCanRoundUpIntervals](#objsetcanroundupintervals) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCanRoundUpLastUnit](#objsetcanrounduplastunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetConvertToLower](#objsetconverttolower) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDefaultAbbreviation](#objsetdefaultabbreviation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDesiredUnitCount](#objsetdesiredunitcount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDesiredUnitCountCurve](#objsetdesiredunitcountcurve) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMaxInterval](#objsetmaxinterval) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMaxIntervalCurve](#objsetmaxintervalcurve) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMillisecondsThreshold](#objsetmillisecondsthreshold) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMinInterval](#objsetmininterval) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMinIntervalCurve](#objsetminintervalcurve) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRounding](#objsetrounding) | ✓ | ✓ | · | · | · |
| [SetStripIntervalWhitespace](#objsetstripintervalwhitespace) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CanApproximate

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
canApproximate = obj:CanApproximate(seconds)
```

> Returns true if the given number of seconds is within an appropriate range for approximated formatting.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

| Return | Type | Notes |
|---|---|---|
| `canApproximate` | `bool` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
canApproximate = obj:CanApproximate(seconds)
```

> Returns true if the given number of seconds is within an appropriate range for approximated formatting.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `DurationSecondsDouble` |  |

| Return | Type | Notes |
|---|---|---|
| `canApproximate` | `bool` |  |

### CanRoundUpIntervals

**Versions:** all flavors `[FRETM]`

```lua
canRound = obj:CanRoundUpIntervals()
```

> Returns true if the formatter can promote values to higher interval bands.

| Return | Type | Notes |
|---|---|---|
| `canRound` | `bool` |  |

### CanRoundUpLastUnit

**Versions:** all flavors `[FRETM]`

```lua
canRound = obj:CanRoundUpLastUnit()
```

> Returns true if the formatter should round the final unit up rather than down.

| Return | Type | Notes |
|---|---|---|
| `canRound` | `bool` |  |

### EvaluateDesiredUnitCount

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
count = obj:EvaluateDesiredUnitCount(seconds)
```

> Returns the unit count that a given number of seconds will use for formatting.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
count = obj:EvaluateDesiredUnitCount(seconds)
```

> Returns the unit count that a given number of seconds will use for formatting.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `DurationSecondsDouble` |  |

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

### EvaluateMaxInterval

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
interval = obj:EvaluateMaxInterval(seconds)
```

> Returns the maximum interval band that a given number of seconds will use for formatting.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

| Return | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval`](SecondsFormatterShared.md#secondsformatterinterval) |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
interval = obj:EvaluateMaxInterval(seconds)
```

> Returns the maximum interval band that a given number of seconds will use for formatting.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `DurationSecondsDouble` |  |

| Return | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval`](SecondsFormatterShared.md#secondsformatterinterval) |  |

### EvaluateMinInterval

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
interval = obj:EvaluateMinInterval(seconds)
```

> Returns the minimum interval band that a given number of seconds will use for formatting.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

| Return | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval`](SecondsFormatterShared.md#secondsformatterinterval) |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
interval = obj:EvaluateMinInterval(seconds)
```

> Returns the minimum interval band that a given number of seconds will use for formatting.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `DurationSecondsDouble` |  |

| Return | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval`](SecondsFormatterShared.md#secondsformatterinterval) |  |

### Format

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
formattedSeconds = obj:Format(seconds, abbreviation?)
```

> Formats a number of seconds and returns the resulting string.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |
| `abbreviation` | [`SecondsFormatterAbbreviation?`](SecondsFormatterShared.md#secondsformatterabbreviation) | Optional abbreviation mode to use in-place of the default. |

| Return | Type | Notes |
|---|---|---|
| `formattedSeconds` | `string` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
formattedSeconds = obj:Format(seconds, abbreviation?)
```

> Formats a number of seconds and returns the resulting string.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `DurationSecondsDouble` |  |
| `abbreviation` | [`SecondsFormatterAbbreviation?`](SecondsFormatterShared.md#secondsformatterabbreviation) | Optional abbreviation mode to use in-place of the default. |

| Return | Type | Notes |
|---|---|---|
| `formattedSeconds` | `string` |  |

### FormatZero

**Versions:** all flavors `[FRETM]`

```lua
formattedSeconds = obj:FormatZero(abbreviation?)
```

> Returns formatted string representing a zero second duration.

| Argument | Type | Notes |
|---|---|---|
| `abbreviation` | [`SecondsFormatterAbbreviation?`](SecondsFormatterShared.md#secondsformatterabbreviation) | Optional abbreviation mode to use in-place of the default. |

| Return | Type | Notes |
|---|---|---|
| `formattedSeconds` | `string` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetApproximationSeconds

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
approximationSeconds = obj:GetApproximationSeconds()
```

> Returns the threshold below which numeric values are formatted as approximated strings.

| Return | Type | Notes |
|---|---|---|
| `approximationSeconds` | `Seconds` |  |

**Signature in Era, TBC, MoP:**

```lua
approximationSeconds = obj:GetApproximationSeconds()
```

> Returns the threshold below which numeric values are formatted as approximated strings.

| Return | Type | Notes |
|---|---|---|
| `approximationSeconds` | `DurationSecondsDouble` |  |

### GetConvertToLower

**Versions:** all flavors `[FRETM]`

```lua
convert = obj:GetConvertToLower()
```

> Returns true if the formatter should lowercase all unit format strings.

| Return | Type | Notes |
|---|---|---|
| `convert` | `bool` |  |

### GetDefaultAbbreviation

**Versions:** all flavors `[FRETM]`

```lua
abbreviation = obj:GetDefaultAbbreviation()
```

> Returns the default abbreviation mode used for formatting.

| Return | Type | Notes |
|---|---|---|
| `abbreviation` | [`SecondsFormatterAbbreviation?`](SecondsFormatterShared.md#secondsformatterabbreviation) |  |

### GetDesiredUnitCount

**Versions:** all flavors `[FRETM]`

```lua
count = obj:GetDesiredUnitCount()
```

> Returns the desired unit count for formatting.

| Return | Type | Notes |
|---|---|---|
| `count` | `number?` | Nil if configured to use a curve. |

### GetDesiredUnitCountCurve

**Versions:** all flavors `[FRETM]`

```lua
curve = obj:GetDesiredUnitCountCurve()
```

> Returns the desired unit count curve for formatting.

| Return | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject?` | Nil if configured to static unit count. |

### GetMaxInterval

**Versions:** all flavors `[FRETM]`

```lua
interval = obj:GetMaxInterval()
```

> Returns the maximum interval band permitted for formatting.

| Return | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval?`](SecondsFormatterShared.md#secondsformatterinterval) | Nil if configured to use a curve. |

### GetMaxIntervalCurve

**Versions:** all flavors `[FRETM]`

```lua
curve = obj:GetMaxIntervalCurve()
```

> Returns the maximum interval band curve permitted for formatting.

| Return | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject?` | Nil if configured to static interval band. |

### GetMillisecondsThreshold

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
threshold = obj:GetMillisecondsThreshold()
```

> Returns the threshold below which a value will be formatted as a decimal number of seconds with one place for milliseconds (eg. '3.4')

| Return | Type | Notes |
|---|---|---|
| `threshold` | `Seconds` |  |

**Signature in Era, TBC, MoP:**

```lua
threshold = obj:GetMillisecondsThreshold()
```

> Returns the threshold below which a value will be formatted as a decimal number of seconds with one place for milliseconds (eg. '3.4')

| Return | Type | Notes |
|---|---|---|
| `threshold` | `DurationSecondsDouble` |  |

### GetMinInterval

**Versions:** all flavors `[FRETM]`

```lua
interval = obj:GetMinInterval()
```

> Returns the minimum interval band permitted for formatting.

| Return | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval?`](SecondsFormatterShared.md#secondsformatterinterval) | Nil if configured to use a curve. |

### GetMinIntervalCurve

**Versions:** all flavors `[FRETM]`

```lua
curve = obj:GetMinIntervalCurve()
```

> Returns the minimum interval band curve permitted for formatting.

| Return | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject?` | Nil if configured to static interval band. |

### GetRounding

**Versions:** Forever, Retail `[FR---]`

```lua
rounding = obj:GetRounding()
```

> Returns how fractional seconds are rounded when not displaying milliseconds.

| Return | Type | Notes |
|---|---|---|
| `rounding` | [`SecondsFormatterRounding`](SecondsFormatterShared.md#secondsformatterrounding) | The configured rounding mode. |

### GetStripIntervalWhitespace

**Versions:** all flavors `[FRETM]`

```lua
strip = obj:GetStripIntervalWhitespace()
```

> Returns the whitespace stripping mode of the formatter.

| Return | Type | Notes |
|---|---|---|
| `strip` | [`SecondsFormatterIntervalWhitespace`](SecondsFormatterShared.md#secondsformatterintervalwhitespace) |  |

### Reset

**Versions:** all flavors `[FRETM]`

```lua
obj:Reset()
```

> Resets all stored configuration of the formatter.

### SetApproximationSeconds

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
obj:SetApproximationSeconds(seconds)
```

> Configures the formatter to render numeric values between zero and this value as approximated strings (eg. '< 1m').

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:SetApproximationSeconds(seconds)
```

> Configures the formatter to render numeric values between zero and this value as approximated strings (eg. '< 1m').

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `DurationSecondsDouble` |  |

### SetCanRoundUpIntervals

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCanRoundUpIntervals(canRound)
```

> Configures the formatter to promote intervals if values are large enough (eg. '60m' -> '1h').

| Argument | Type | Notes |
|---|---|---|
| `canRound` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCanRoundUpLastUnit

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCanRoundUpLastUnit(canRound)
```

> Configures the formatter to round the last formatted unit up, rather than down.

| Argument | Type | Notes |
|---|---|---|
| `canRound` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetConvertToLower

**Versions:** all flavors `[FRETM]`

```lua
obj:SetConvertToLower(convert)
```

> Configures the formatter to convert all interval format strings to lowercase.

| Argument | Type | Notes |
|---|---|---|
| `convert` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetDefaultAbbreviation

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDefaultAbbreviation(abbreviation)
```

> Sets the default abbreviation mode used for formatting.

| Argument | Type | Notes |
|---|---|---|
| `abbreviation` | [`SecondsFormatterAbbreviation`](SecondsFormatterShared.md#secondsformatterabbreviation) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetDesiredUnitCount

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDesiredUnitCount(count)
```

> Sets the desired unit count used for formatting.

| Argument | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetDesiredUnitCountCurve

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDesiredUnitCountCurve(curve)
```

> Sets the desired unit count used for formatting to a curve that will be evaluated with seconds values to produce a desired unit count.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMaxInterval

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMaxInterval(interval)
```

> Sets the maximum interval band used for formatting.

| Argument | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval`](SecondsFormatterShared.md#secondsformatterinterval) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMaxIntervalCurve

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMaxIntervalCurve(curve)
```

> Sets the maximum interval band used for formatting to a curve that will be evaluated with seconds values to produce a value matching a SecondsFormatterInterval enum member.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMillisecondsThreshold

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
obj:SetMillisecondsThreshold(threshold)
```

> Sets the threshold below which a value will be formatted as a decimal number of seconds with one place for milliseconds (eg. '3.4')

| Argument | Type | Notes |
|---|---|---|
| `threshold` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:SetMillisecondsThreshold(threshold)
```

> Sets the threshold below which a value will be formatted as a decimal number of seconds with one place for milliseconds (eg. '3.4')

| Argument | Type | Notes |
|---|---|---|
| `threshold` | `DurationSecondsDouble` |  |

### SetMinInterval

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMinInterval(interval)
```

> Sets the minimum interval band used for formatting.

| Argument | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval`](SecondsFormatterShared.md#secondsformatterinterval) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMinIntervalCurve

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMinIntervalCurve(curve)
```

> Sets the minimum interval band used for formatting to a curve that will be evaluated with seconds values to produce a value matching a SecondsFormatterInterval enum member.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRounding

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetRounding(rounding)
```

> Sets how fractional seconds are rounded when not displaying milliseconds.

| Argument | Type | Notes |
|---|---|---|
| `rounding` | [`SecondsFormatterRounding`](SecondsFormatterShared.md#secondsformatterrounding) | The rounding mode to use. |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetStripIntervalWhitespace

**Versions:** all flavors `[FRETM]`

```lua
obj:SetStripIntervalWhitespace(strip)
```

> Sets the whitespace stripping mode for the formatter.

| Argument | Type | Notes |
|---|---|---|
| `strip` | [`SecondsFormatterIntervalWhitespace`](SecondsFormatterShared.md#secondsformatterintervalwhitespace) |  |

Flags: `SecretArguments=AllowedWhenUntainted`
