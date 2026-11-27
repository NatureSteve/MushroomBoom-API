# LuaDurationObjectAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** LuaDurationObjectAPI
- **Source file(s):** `LuaDurationObjectAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [Assign](#objassign) | ✓ | ✓ | ✓ | ✓ |
| [Copy](#objcopy) | ✓ | ✓ | ✓ | ✓ |
| [EvaluateElapsedDuration](#objevaluateelapsedduration) | ✓ | ✓ | ✓ | ✓ |
| [EvaluateElapsedPercent](#objevaluateelapsedpercent) | ✓ | ✓ | ✓ | ✓ |
| [EvaluateRemainingDuration](#objevaluateremainingduration) | ✓ | ✓ | ✓ | ✓ |
| [EvaluateRemainingPercent](#objevaluateremainingpercent) | ✓ | ✓ | ✓ | ✓ |
| [EvaluateTotalDuration](#objevaluatetotalduration) | ✓ | ✓ | ✓ | ✓ |
| [FormatElapsedDuration](#objformatelapsedduration) | ✓ | ✓ | ✓ | ✓ |
| [FormatRemainingDuration](#objformatremainingduration) | ✓ | ✓ | ✓ | ✓ |
| [FormatTotalDuration](#objformattotalduration) | ✓ | ✓ | ✓ | ✓ |
| [GetClock](#objgetclock) | ✓ | ✓ | ✓ | ✓ |
| [GetClockTime](#objgetclocktime) | ✓ | ✓ | ✓ | ✓ |
| [GetElapsedDuration](#objgetelapsedduration) | ✓ | ✓ | ✓ | ✓ |
| [GetElapsedPercent](#objgetelapsedpercent) | ✓ | ✓ | ✓ | ✓ |
| [GetEndTime](#objgetendtime) | ✓ | ✓ | ✓ | ✓ |
| [GetModRate](#objgetmodrate) | ✓ | ✓ | ✓ | ✓ |
| [GetRemainingDuration](#objgetremainingduration) | ✓ | ✓ | ✓ | ✓ |
| [GetRemainingPercent](#objgetremainingpercent) | ✓ | ✓ | ✓ | ✓ |
| [GetStartTime](#objgetstarttime) | ✓ | ✓ | ✓ | ✓ |
| [GetTotalDuration](#objgettotalduration) | ✓ | ✓ | ✓ | ✓ |
| [HasExpired](#objhasexpired) | ✓ | ✓ | ✓ | ✓ |
| [HasSecretValues](#objhassecretvalues) | ✓ | ✓ | ✓ | ✓ |
| [HasStarted](#objhasstarted) | ✓ | ✓ | ✓ | ✓ |
| [IsActive](#objisactive) | ✓ | ✓ | ✓ | ✓ |
| [IsZero](#objiszero) | ✓ | ✓ | ✓ | ✓ |
| [Reset](#objreset) | ✓ | ✓ | ✓ | ✓ |
| [SetClock](#objsetclock) | ✓ | ✓ | ✓ | ✓ |
| [SetTimeFromEnd](#objsettimefromend) | ✓ | ✓ | ✓ | ✓ |
| [SetTimeFromStart](#objsettimefromstart) | ✓ | ✓ | ✓ | ✓ |
| [SetTimeSpan](#objsettimespan) | ✓ | ✓ | ✓ | ✓ |
| [SetToDefaults](#objsettodefaults) | ✓ | ✓ | ✓ | ✓ |

### Assign

**Versions:** all flavors `[RETM]`

```lua
obj:Assign(other)
```

> Copies another duration object and assigns it to this one.

| Argument | Type | Notes |
|---|---|---|
| `other` | `LuaDurationObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### Copy

**Versions:** all flavors `[RETM]`

```lua
copy = obj:Copy()
```

> Returns a copy of this duration object.

| Return | Type | Notes |
|---|---|---|
| `copy` | `LuaDurationObject` |  |

Flags: `ReturnsNeverSecret`

### EvaluateElapsedDuration

**Versions:** all flavors `[RETM]`

```lua
result = obj:EvaluateElapsedDuration(curve, modifier)
```

> Calculates the elapsed duration in seconds and evaluates it against a supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretWhenCurveSecret`, `SecretArguments=AllowedWhenUntainted`

### EvaluateElapsedPercent

**Versions:** all flavors `[RETM]`

```lua
result = obj:EvaluateElapsedPercent(curve, modifier)
```

> Calculates the elapsed duration as a percentage value and evaluates it against a supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretWhenCurveSecret`, `SecretArguments=AllowedWhenUntainted`

### EvaluateRemainingDuration

**Versions:** all flavors `[RETM]`

```lua
result = obj:EvaluateRemainingDuration(curve, modifier)
```

> Calculates the remaining duration in seconds and evaluates it against a supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretWhenCurveSecret`, `SecretArguments=AllowedWhenUntainted`

### EvaluateRemainingPercent

**Versions:** all flavors `[RETM]`

```lua
result = obj:EvaluateRemainingPercent(curve, modifier)
```

> Calculates the remaining duration as a percentage value and evaluates it against a supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretWhenCurveSecret`, `SecretArguments=AllowedWhenUntainted`

### EvaluateTotalDuration

**Versions:** all flavors `[RETM]`

```lua
result = obj:EvaluateTotalDuration(curve, modifier)
```

> Calculates the total duration in seconds and evaluates it against a supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretWhenCurveSecret`, `SecretArguments=AllowedWhenUntainted`

### FormatElapsedDuration

**Versions:** all flavors `[RETM]`

```lua
formatted = obj:FormatElapsedDuration(formatter, modifier)
```

> Formats the elapsed duration of this object to a string.

| Argument | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter` |  |
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `formatted` | `string` |  |

Flags: `SecretWhenNumericFormatterSecret`, `SecretArguments=AllowedWhenUntainted`

### FormatRemainingDuration

**Versions:** all flavors `[RETM]`

```lua
formatted = obj:FormatRemainingDuration(formatter, modifier)
```

> Formats the remaining duration of this object to a string.

| Argument | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter` |  |
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `formatted` | `string` |  |

Flags: `SecretWhenNumericFormatterSecret`, `SecretArguments=AllowedWhenUntainted`

### FormatTotalDuration

**Versions:** all flavors `[RETM]`

```lua
formatted = obj:FormatTotalDuration(formatter, modifier)
```

> Formats the total duration of this object to a string.

| Argument | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter` |  |
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `formatted` | `string` |  |

Flags: `SecretWhenNumericFormatterSecret`, `SecretArguments=AllowedWhenUntainted`

### GetClock

**Versions:** all flavors `[RETM]`

```lua
clock = obj:GetClock()
```

> Returns the clock source used by this object.

| Return | Type | Notes |
|---|---|---|
| `clock` | `LuaDurationClock?` | If nil, the duration object is using an internal default clock source equivalent to GetTime(). |

### GetClockTime

**Versions:** all flavors `[RETM]`

```lua
clockTime = obj:GetClockTime()
```

> Returns the current time of the clock source used by this object.

| Return | Type | Notes |
|---|---|---|
| `clockTime` | `FrameTime` |  |

### GetElapsedDuration

**Versions:** all flavors `[RETM]`

**Signature in Retail:**

```lua
elapsedDuration = obj:GetElapsedDuration(modifier)
```

> Calculates the elapsed duration of the stored time span.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `elapsedDuration` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
elapsedDuration = obj:GetElapsedDuration(modifier)
```

> Calculates the elapsed duration of the stored time span.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `elapsedDuration` | `DurationSeconds` |  |

### GetElapsedPercent

**Versions:** all flavors `[RETM]`

```lua
elapsedPercent = obj:GetElapsedPercent(modifier)
```

> Calculates the elapsed duration as a percentage value.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `elapsedPercent` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetEndTime

**Versions:** all flavors `[RETM]`

```lua
endTime = obj:GetEndTime(modifier)
```

> Calculates the end time of the stored time span.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `endTime` | `FrameTime` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetModRate

**Versions:** all flavors `[RETM]`

```lua
modRate = obj:GetModRate()
```

> Returns the divisor used to convert a duration from real time to base time.

| Return | Type | Notes |
|---|---|---|
| `modRate` | `number` |  |

### GetRemainingDuration

**Versions:** all flavors `[RETM]`

**Signature in Retail:**

```lua
remainingDuration = obj:GetRemainingDuration(modifier)
```

> Calculates the remaining duration of the stored time span.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `remainingDuration` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
remainingDuration = obj:GetRemainingDuration(modifier)
```

> Calculates the remaining duration of the stored time span.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `remainingDuration` | `DurationSeconds` |  |

### GetRemainingPercent

**Versions:** all flavors `[RETM]`

```lua
remainingPercent = obj:GetRemainingPercent(modifier)
```

> Calculates the remaining duration as a percentage value.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `remainingPercent` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetStartTime

**Versions:** all flavors `[RETM]`

```lua
startTime = obj:GetStartTime(modifier)
```

> Calculates the start time of the stored time span.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `startTime` | `FrameTime` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetTotalDuration

**Versions:** all flavors `[RETM]`

**Signature in Retail:**

```lua
totalDuration = obj:GetTotalDuration(modifier)
```

> Calculates the total duration of the stored time span.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `totalDuration` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
totalDuration = obj:GetTotalDuration(modifier)
```

> Calculates the total duration of the stored time span.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `totalDuration` | `DurationSeconds` |  |

### HasExpired

**Versions:** all flavors `[RETM]`

```lua
hasExpired = obj:HasExpired(modifier)
```

> Returns true once the duration has reached its end time.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `hasExpired` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HasSecretValues

**Versions:** all flavors `[RETM]`

```lua
hasSecretValues = obj:HasSecretValues()
```

> Returns true if the duration has been configured with any secret values.

| Return | Type | Notes |
|---|---|---|
| `hasSecretValues` | `bool` |  |

Flags: `ReturnsNeverSecret`

### HasStarted

**Versions:** all flavors `[RETM]`

```lua
hasStarted = obj:HasStarted(modifier)
```

> Returns true once the duration has reached its start time.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `hasStarted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsActive

**Versions:** all flavors `[RETM]`

```lua
isActive = obj:IsActive(modifier)
```

> Returns true while the duration is at or after its start time and before its end time.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) | default `RealTime` |

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsZero

**Versions:** all flavors `[RETM]`

```lua
isZero = obj:IsZero()
```

> Returns true if the duration object is measuring a zero duration time span.

| Return | Type | Notes |
|---|---|---|
| `isZero` | `bool` |  |

### Reset

**Versions:** all flavors `[RETM]`

```lua
obj:Reset()
```

> Resets the duration object to represent a zero duration time span.

### SetClock

**Versions:** all flavors `[RETM]`

```lua
obj:SetClock(clock?)
```

> Configures the clock source used by this object.

| Argument | Type | Notes |
|---|---|---|
| `clock` | `LuaDurationClock?` | If nil, the duration object will use an internal default clock source equivalent to GetTime(). |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTimeFromEnd

**Versions:** all flavors `[RETM]`

**Signature in Retail:**

```lua
obj:SetTimeFromEnd(endTime, duration, modRate)
```

> Configures the duration object to represent an end time and a duration.

| Argument | Type | Notes |
|---|---|---|
| `endTime` | `FrameTime` |  |
| `duration` | `Seconds` |  |
| `modRate` | `number` | default `1`; Optional divisor for converting this time span to a base time. |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:SetTimeFromEnd(endTime, duration, modRate)
```

> Configures the duration object to represent an end time and a duration.

| Argument | Type | Notes |
|---|---|---|
| `endTime` | `FrameTime` |  |
| `duration` | `DurationSeconds` |  |
| `modRate` | `number` | default `1`; Optional divisor for converting this time span to a base time. |

### SetTimeFromStart

**Versions:** all flavors `[RETM]`

**Signature in Retail:**

```lua
obj:SetTimeFromStart(startTime, duration, modRate)
```

> Configures the duration object to represent a start time and a duration.

| Argument | Type | Notes |
|---|---|---|
| `startTime` | `FrameTime` |  |
| `duration` | `Seconds` |  |
| `modRate` | `number` | default `1`; Optional divisor for converting this time span to a base time. |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:SetTimeFromStart(startTime, duration, modRate)
```

> Configures the duration object to represent a start time and a duration.

| Argument | Type | Notes |
|---|---|---|
| `startTime` | `FrameTime` |  |
| `duration` | `DurationSeconds` |  |
| `modRate` | `number` | default `1`; Optional divisor for converting this time span to a base time. |

### SetTimeSpan

**Versions:** all flavors `[RETM]`

```lua
obj:SetTimeSpan(startTime, endTime)
```

> Configures the duration object to represent a fixed start and end time span. If the end time is earlier than the start time, the duration will clamp to zero.

| Argument | Type | Notes |
|---|---|---|
| `startTime` | `FrameTime` |  |
| `endTime` | `FrameTime` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetToDefaults

**Versions:** all flavors `[RETM]`

```lua
obj:SetToDefaults()
```

> Resets all state on the duration, and clears the secret values flag.
