# FrameAPICooldown

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPICooldown
- **Source file(s):** `FrameAPICooldownDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [Clear](#objclear) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCooldownDisplayDuration](#objgetcooldowndisplayduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCooldownDuration](#objgetcooldownduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCooldownTimes](#objgetcooldowntimes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCountdownAbbrevThreshold](#objgetcountdownabbrevthreshold) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCountdownFontString](#objgetcountdownfontstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCountdownFormatter](#objgetcountdownformatter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCountdownMillisecondsThreshold](#objgetcountdownmillisecondsthreshold) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDrawBling](#objgetdrawbling) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDrawEdge](#objgetdrawedge) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDrawSwipe](#objgetdrawswipe) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEdgeScale](#objgetedgescale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHideCountdownNumbers](#objgethidecountdownnumbers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMinimumCountdownDuration](#objgetminimumcountdownduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetReverse](#objgetreverse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRotation](#objgetrotation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUseAuraDisplayTime](#objgetuseauradisplaytime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPaused](#objispaused) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Pause](#objpause) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Resume](#objresume) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetBlingTexture](#objsetblingtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCooldown](#objsetcooldown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCooldownDuration](#objsetcooldownduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCooldownFromDurationObject](#objsetcooldownfromdurationobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCooldownFromExpirationTime](#objsetcooldownfromexpirationtime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCooldownUNIX](#objsetcooldownunix) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCountdownAbbrevThreshold](#objsetcountdownabbrevthreshold) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCountdownFont](#objsetcountdownfont) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCountdownFormatter](#objsetcountdownformatter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCountdownMillisecondsThreshold](#objsetcountdownmillisecondsthreshold) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDrawBling](#objsetdrawbling) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDrawEdge](#objsetdrawedge) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDrawSwipe](#objsetdrawswipe) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetEdgeColor](#objsetedgecolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetEdgeScale](#objsetedgescale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetEdgeTexture](#objsetedgetexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHideCountdownNumbers](#objsethidecountdownnumbers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMinimumCountdownDuration](#objsetminimumcountdownduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPaused](#objsetpaused) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetReverse](#objsetreverse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRotation](#objsetrotation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSwipeColor](#objsetswipecolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSwipeTexture](#objsetswipetexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTexCoordRange](#objsettexcoordrange) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUseAuraDisplayTime](#objsetuseauradisplaytime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUseCircularEdge](#objsetusecircularedge) | ✓ | ✓ | ✓ | ✓ | ✓ |

### Clear

**Versions:** all flavors `[FRETM]`

```lua
obj:Clear()
```

Flags: `IsProtectedFunction`

### GetCooldownDisplayDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = obj:GetCooldownDisplayDuration()
```

> The returned duration unit is milliseconds, unaffected by modRate.

| Return | Type | Notes |
|---|---|---|
| `duration` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Cooldown']`

### GetCooldownDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = obj:GetCooldownDuration()
```

> The returned duration unit is milliseconds and is multiplied by the modRate.

| Return | Type | Notes |
|---|---|---|
| `duration` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Cooldown']`

### GetCooldownTimes

**Versions:** all flavors `[FRETM]`

```lua
start, duration = obj:GetCooldownTimes()
```

| Return | Type | Notes |
|---|---|---|
| `start` | `number` |  |
| `duration` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Cooldown']`

### GetCountdownAbbrevThreshold

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
seconds = obj:GetCountdownAbbrevThreshold()
```

> Returns the threshold below which cooldown numbers are displayed as an abbreviated form without a unit suffix (eg. '1:31').

| Return | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

**Signature in Era, TBC, MoP:**

```lua
seconds = obj:GetCountdownAbbrevThreshold()
```

> Returns the threshold below which cooldown numbers are displayed as an abbreviated form without a unit suffix (eg. '1:31').

| Return | Type | Notes |
|---|---|---|
| `seconds` | `DurationSecondsPrimitive` |  |

### GetCountdownFontString

**Versions:** all flavors `[FRETM]`

```lua
countdownString = obj:GetCountdownFontString()
```

| Return | Type | Notes |
|---|---|---|
| `countdownString` | `SimpleFontString` |  |

### GetCountdownFormatter

**Versions:** all flavors `[FRETM]`

```lua
formatter = obj:GetCountdownFormatter()
```

| Return | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter?` |  |

### GetCountdownMillisecondsThreshold

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
seconds = obj:GetCountdownMillisecondsThreshold()
```

> Returns the threshold below which cooldown numbers are displayed as a decimal value with one place for milliseconds (eg. '8.7').

| Return | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

**Signature in Era, TBC, MoP:**

```lua
seconds = obj:GetCountdownMillisecondsThreshold()
```

> Returns the threshold below which cooldown numbers are displayed as a decimal value with one place for milliseconds (eg. '8.7').

| Return | Type | Notes |
|---|---|---|
| `seconds` | `DurationSecondsPrimitive` |  |

### GetDrawBling

**Versions:** all flavors `[FRETM]`

```lua
drawBling = obj:GetDrawBling()
```

| Return | Type | Notes |
|---|---|---|
| `drawBling` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.CooldownStyle']`

### GetDrawEdge

**Versions:** all flavors `[FRETM]`

```lua
drawEdge = obj:GetDrawEdge()
```

| Return | Type | Notes |
|---|---|---|
| `drawEdge` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.CooldownStyle']`

### GetDrawSwipe

**Versions:** all flavors `[FRETM]`

```lua
drawSwipe = obj:GetDrawSwipe()
```

| Return | Type | Notes |
|---|---|---|
| `drawSwipe` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.CooldownStyle']`

### GetEdgeScale

**Versions:** all flavors `[FRETM]`

```lua
edgeScale = obj:GetEdgeScale()
```

| Return | Type | Notes |
|---|---|---|
| `edgeScale` | `number` |  |

### GetHideCountdownNumbers

**Versions:** all flavors `[FRETM]`

```lua
hideNumbers = obj:GetHideCountdownNumbers()
```

| Return | Type | Notes |
|---|---|---|
| `hideNumbers` | `bool` |  |

### GetMinimumCountdownDuration

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
milliseconds = obj:GetMinimumCountdownDuration()
```

| Return | Type | Notes |
|---|---|---|
| `milliseconds` | `Milliseconds` |  |

**Signature in Era, TBC, MoP:**

```lua
milliseconds = obj:GetMinimumCountdownDuration()
```

| Return | Type | Notes |
|---|---|---|
| `milliseconds` | `DurationMillisecondsPrimitive` |  |

### GetReverse

**Versions:** all flavors `[FRETM]`

```lua
reverse = obj:GetReverse()
```

| Return | Type | Notes |
|---|---|---|
| `reverse` | `bool` |  |

### GetRotation

**Versions:** all flavors `[FRETM]`

```lua
rotationRadians = obj:GetRotation()
```

| Return | Type | Notes |
|---|---|---|
| `rotationRadians` | `number` |  |

### GetUseAuraDisplayTime

**Versions:** all flavors `[FRETM]`

```lua
useAuraDisplayTime = obj:GetUseAuraDisplayTime()
```

| Return | Type | Notes |
|---|---|---|
| `useAuraDisplayTime` | `bool` |  |

### IsPaused

**Versions:** all flavors `[FRETM]`

```lua
isPaused = obj:IsPaused()
```

| Return | Type | Notes |
|---|---|---|
| `isPaused` | `bool` |  |

### Pause

**Versions:** all flavors `[FRETM]`

```lua
obj:Pause()
```

### Resume

**Versions:** all flavors `[FRETM]`

```lua
obj:Resume()
```

### SetBlingTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetBlingTexture(texture, colorR, colorG, colorB, colorA)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `FileAsset` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCooldown

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
obj:SetCooldown(start, duration, modRate)
```

| Argument | Type | Notes |
|---|---|---|
| `start` | `Seconds` |  |
| `duration` | `Seconds` |  |
| `modRate` | `number` | default `1` |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.Cooldown']`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:SetCooldown(start, duration, modRate)
```

| Argument | Type | Notes |
|---|---|---|
| `start` | `DurationSeconds` |  |
| `duration` | `DurationSeconds` |  |
| `modRate` | `number` | default `1` |

### SetCooldownDuration

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
obj:SetCooldownDuration(duration, modRate)
```

| Argument | Type | Notes |
|---|---|---|
| `duration` | `Seconds` |  |
| `modRate` | `number` | default `1` |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.Cooldown']`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:SetCooldownDuration(duration, modRate)
```

| Argument | Type | Notes |
|---|---|---|
| `duration` | `DurationSeconds` |  |
| `modRate` | `number` | default `1` |

### SetCooldownFromDurationObject

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCooldownFromDurationObject(duration, clearIfZero)
```

| Argument | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |
| `clearIfZero` | `bool` | default `True` |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### SetCooldownFromExpirationTime

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
obj:SetCooldownFromExpirationTime(expirationTime, duration, modRate)
```

| Argument | Type | Notes |
|---|---|---|
| `expirationTime` | `Seconds` |  |
| `duration` | `Seconds` |  |
| `modRate` | `number` | default `1` |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.Cooldown']`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:SetCooldownFromExpirationTime(expirationTime, duration, modRate)
```

| Argument | Type | Notes |
|---|---|---|
| `expirationTime` | `DurationSeconds` |  |
| `duration` | `DurationSeconds` |  |
| `modRate` | `number` | default `1` |

### SetCooldownUNIX

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCooldownUNIX(start, duration, modRate)
```

| Argument | Type | Notes |
|---|---|---|
| `start` | `number` |  |
| `duration` | `number` |  |
| `modRate` | `number` | default `1` |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.Cooldown']`, `SecretArguments=AllowedWhenUntainted`

### SetCountdownAbbrevThreshold

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
obj:SetCountdownAbbrevThreshold(seconds)
```

> Sets the threshold below which cooldown numbers are displayed as an abbreviated form without a unit suffix (eg. '1:31').

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` | Number of seconds below which numbers will be abbreviated. If above one hour or below one minute, no abbreviation will be performed. |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:SetCountdownAbbrevThreshold(seconds)
```

> Sets the threshold below which cooldown numbers are displayed as an abbreviated form without a unit suffix (eg. '1:31').

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `DurationSecondsPrimitive` | Number of seconds below which numbers will be abbreviated. If above one hour or below one minute, no abbreviation will be performed. |

### SetCountdownFont

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCountdownFont(fontName)
```

| Argument | Type | Notes |
|---|---|---|
| `fontName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCountdownFormatter

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCountdownFormatter(formatter?)
```

| Argument | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCountdownMillisecondsThreshold

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
obj:SetCountdownMillisecondsThreshold(seconds)
```

> Sets the threshold below which cooldown numbers are displayed as a decimal value with one place for milliseconds (eg. '8.7').

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` | Number of seconds below which numbers are displayed with milliseconds. |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:SetCountdownMillisecondsThreshold(seconds)
```

> Sets the threshold below which cooldown numbers are displayed as a decimal value with one place for milliseconds (eg. '8.7').

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `DurationSecondsPrimitive` | Number of seconds below which numbers are displayed with milliseconds. |

### SetDrawBling

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDrawBling(drawBling)
```

| Argument | Type | Notes |
|---|---|---|
| `drawBling` | `bool` | default `False` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.CooldownStyle']`, `SecretArguments=AllowedWhenTainted`

### SetDrawEdge

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDrawEdge(drawEdge)
```

| Argument | Type | Notes |
|---|---|---|
| `drawEdge` | `bool` | default `False` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.CooldownStyle']`, `SecretArguments=AllowedWhenTainted`

### SetDrawSwipe

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDrawSwipe(drawSwipe)
```

| Argument | Type | Notes |
|---|---|---|
| `drawSwipe` | `bool` | default `False` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.CooldownStyle']`, `SecretArguments=AllowedWhenTainted`

### SetEdgeColor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetEdgeColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.CooldownStyle']`, `SecretArguments=AllowedWhenTainted`

### SetEdgeScale

**Versions:** all flavors `[FRETM]`

```lua
obj:SetEdgeScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetEdgeTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetEdgeTexture(texture, colorR, colorG, colorB, colorA)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `FileAsset` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetHideCountdownNumbers

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHideCountdownNumbers(hideNumbers)
```

| Argument | Type | Notes |
|---|---|---|
| `hideNumbers` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMinimumCountdownDuration

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
obj:SetMinimumCountdownDuration(milliseconds)
```

> Controls the minimum duration above which countdown text will be shown. This is applied based upon the total duration of the cooldown, not the remaining duration as it ticks down.

| Argument | Type | Notes |
|---|---|---|
| `milliseconds` | `Milliseconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:SetMinimumCountdownDuration(milliseconds)
```

> Controls the minimum duration above which countdown text will be shown. This is applied based upon the total duration of the cooldown, not the remaining duration as it ticks down.

| Argument | Type | Notes |
|---|---|---|
| `milliseconds` | `DurationMillisecondsPrimitive` |  |

### SetPaused

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPaused(paused)
```

| Argument | Type | Notes |
|---|---|---|
| `paused` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetReverse

**Versions:** all flavors `[FRETM]`

```lua
obj:SetReverse(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRotation

**Versions:** all flavors `[FRETM]`

```lua
obj:SetRotation(rotationRadians)
```

| Argument | Type | Notes |
|---|---|---|
| `rotationRadians` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSwipeColor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetSwipeColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.CooldownStyle']`, `SecretArguments=AllowedWhenTainted`

### SetSwipeTexture

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
obj:SetSwipeTexture(texture?, colorR, colorG, colorB, colorA)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `FileAsset?` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
obj:SetSwipeTexture(texture, colorR, colorG, colorB, colorA)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `FileAsset` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTexCoordRange

**Versions:** all flavors `[FRETM]`

```lua
obj:SetTexCoordRange(low, high)
```

| Argument | Type | Notes |
|---|---|---|
| `low` | `vector2 (Vector2DMixin)` |  |
| `high` | `vector2 (Vector2DMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUseAuraDisplayTime

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUseAuraDisplayTime(useAuraDisplayTime)
```

> Aura durations are displayed slightly differently than cooldown durations. Setting this to true will adjust the display logic to stay in sync with aura timers.

| Argument | Type | Notes |
|---|---|---|
| `useAuraDisplayTime` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUseCircularEdge

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUseCircularEdge(useCircularEdge)
```

| Argument | Type | Notes |
|---|---|---|
| `useCircularEdge` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`
