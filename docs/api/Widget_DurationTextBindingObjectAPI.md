# DurationTextBindingObjectAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** DurationTextBindingObjectAPI
- **Source file(s):** `DurationTextBindingObjectAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [Assign](#objassign) | ✓ | ✓ | · | · | · |
| [CanFormatText](#objcanformattext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanUpdateFontString](#objcanupdatefontstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearTextColorCurve](#objcleartextcolorcurve) | ✓ | ✓ | · | · | · |
| [Copy](#objcopy) | ✓ | ✓ | · | · | · |
| [Disable](#objdisable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Enable](#objenable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDuration](#objgetduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetExpiredText](#objgetexpiredtext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFontString](#objgetfontstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFormattedText](#objgetformattedtext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFormattedTextColor](#objgetformattedtextcolor) | ✓ | ✓ | · | · | · |
| [GetTextColorCurve](#objgettextcolorcurve) | ✓ | ✓ | · | · | · |
| [GetTimeModifier](#objgettimemodifier) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUpdateInterval](#objgetupdateinterval) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetZeroDurationText](#objgetzerodurationtext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasSecretValues](#objhassecretvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEnabled](#objisenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDuration](#objsetduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetEnabled](#objsetenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetExpiredText](#objsetexpiredtext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFontString](#objsetfontstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFormatter](#objsetformatter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTextColorCurve](#objsettextcolorcurve) | ✓ | ✓ | · | · | · |
| [SetTextFormat](#objsettextformat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTimeModifier](#objsettimemodifier) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetToDefaults](#objsettodefaults) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUpdateInterval](#objsetupdateinterval) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetZeroDurationText](#objsetzerodurationtext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UpdateFontString](#objupdatefontstring) | ✓ | ✓ | ✓ | ✓ | ✓ |

### Assign

**Versions:** Forever, Retail `[FR---]`

```lua
obj:Assign(other)
```

> Copies another duration text binding and assigns it to this one.

| Argument | Type | Notes |
|---|---|---|
| `other` | `DurationTextBinding` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### CanFormatText

**Versions:** all flavors `[FRETM]`

```lua
canFormatText = obj:CanFormatText()
```

> Returns true if this binding has enough configuration to produce formatted text.

| Return | Type | Notes |
|---|---|---|
| `canFormatText` | `bool` |  |

### CanUpdateFontString

**Versions:** all flavors `[FRETM]`

```lua
canUpdateText = obj:CanUpdateFontString()
```

> Returns true if this binding has enough configuration to update its font string with formatted text.

| Return | Type | Notes |
|---|---|---|
| `canUpdateText` | `bool` |  |

### ClearTextColorCurve

**Versions:** Forever, Retail `[FR---]`

```lua
obj:ClearTextColorCurve()
```

> Clears the text color curve used by this binding.

### Copy

**Versions:** Forever, Retail `[FR---]`

```lua
copy = obj:Copy()
```

> Returns a copy of this duration text binding.

| Return | Type | Notes |
|---|---|---|
| `copy` | `DurationTextBinding` |  |

Flags: `ReturnsNeverSecret`

### Disable

**Versions:** all flavors `[FRETM]`

```lua
obj:Disable()
```

> Disables automatic updates for this duration text binding.

### Enable

**Versions:** all flavors `[FRETM]`

```lua
obj:Enable()
```

> Enables automatic updates for this duration text binding.

### GetDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = obj:GetDuration()
```

> Returns the duration object used by this duration text binding.

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject?` |  |

### GetExpiredText

**Versions:** all flavors `[FRETM]`

```lua
text = obj:GetExpiredText()
```

> Returns the text shown when the duration has fully expired.

| Return | Type | Notes |
|---|---|---|
| `text` | `string?` |  |

### GetFontString

**Versions:** all flavors `[FRETM]`

```lua
fontString = obj:GetFontString()
```

> Returns the font string updated by this duration text binding.

| Return | Type | Notes |
|---|---|---|
| `fontString` | `SimpleFontString?` |  |

### GetFormattedText

**Versions:** all flavors `[FRETM]`

```lua
text = obj:GetFormattedText()
```

> Returns the text that would currently be assigned to the configured font string.

| Return | Type | Notes |
|---|---|---|
| `text` | `string` | ConditionalSecret |

### GetFormattedTextColor

**Versions:** Forever, Retail `[FR---]`

```lua
color = obj:GetFormattedTextColor()
```

> Returns the text color that would currently be assigned to the configured font string.

| Return | Type | Notes |
|---|---|---|
| `color` | `colorRGBA (ColorMixin)` | ConditionalSecret |

Flags: `MayReturnNothing`

### GetTextColorCurve

**Versions:** Forever, Retail `[FR---]`

```lua
curve, property = obj:GetTextColorCurve()
```

> Returns the text color curve used by this binding.

| Return | Type | Notes |
|---|---|---|
| `curve` | `LuaColorCurveObject` |  |
| `property` | [`DurationTextBindingProperty`](DurationTextBindingShared.md#durationtextbindingproperty) |  |

Flags: `MayReturnNothing`

### GetTimeModifier

**Versions:** all flavors `[FRETM]`

```lua
modifier = obj:GetTimeModifier()
```

> Returns the time modifier used when sampling duration values for this binding.

| Return | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) |  |

### GetUpdateInterval

**Versions:** all flavors `[FRETM]`

```lua
updateInterval = obj:GetUpdateInterval()
```

> Returns the minimum number of seconds between automatic text updates. A value of zero updates every game tick.

| Return | Type | Notes |
|---|---|---|
| `updateInterval` | `number` |  |

### GetZeroDurationText

**Versions:** all flavors `[FRETM]`

```lua
text = obj:GetZeroDurationText()
```

> Returns the text shown when the duration is not configured, or represents a zero-duration time span.

| Return | Type | Notes |
|---|---|---|
| `text` | `string?` |  |

### HasSecretValues

**Versions:** all flavors `[FRETM]`

```lua
hasSecretValues = obj:HasSecretValues()
```

> Returns true if the duration text binding has been configured with any secret values.

| Return | Type | Notes |
|---|---|---|
| `hasSecretValues` | `bool` |  |

Flags: `ReturnsNeverSecret`

### IsEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = obj:IsEnabled()
```

> Returns true if this duration text binding updates its font string automatically.

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### SetDuration

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDuration(duration)
```

> Configures the duration object used by this duration text binding.

| Argument | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetEnabled

**Versions:** all flavors `[FRETM]`

```lua
obj:SetEnabled(enabled)
```

> Configures whether this duration text binding updates its font string automatically.

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetExpiredText

**Versions:** all flavors `[FRETM]`

```lua
obj:SetExpiredText(text?)
```

> Configures the text shown when the duration has fully expired.

| Argument | Type | Notes |
|---|---|---|
| `text` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFontString

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFontString(fontString)
```

> Configures the font string updated by this duration text binding.

| Argument | Type | Notes |
|---|---|---|
| `fontString` | `SimpleFontString` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFormatter

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFormatter(formatter)
```

> Configures the text format used by this duration text binding to display the remaining duration using the supplied formatter.

| Argument | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTextColorCurve

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetTextColorCurve(curve, property)
```

> Configures this duration text binding to adjust fontstring text color by evaluating a duration property through a curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaColorCurveObject` |  |
| `property` | [`DurationTextBindingProperty`](DurationTextBindingShared.md#durationtextbindingproperty) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTextFormat

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
obj:SetTextFormat(formatString, components)
```

> Configures the text format used by this duration text binding. The format string may contain '{}' placeholders, each of which is substituted by the corresponding component in the supplied array.

| Argument | Type | Notes |
|---|---|---|
| `formatString` | `stringView` |  |
| `components` | [`DurationTextBindingFormatComponent[]`](DurationTextBindingShared.md#durationtextbindingformatcomponent) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:SetTextFormat(format, components)
```

> Configures the text format used by this duration text binding. The format string may contain '{}' placeholders, each of which is substituted by the corresponding component in the supplied array.

| Argument | Type | Notes |
|---|---|---|
| `format` | `string` |  |
| `components` | [`DurationTextBindingFormatComponent[]`](DurationTextBindingShared.md#durationtextbindingformatcomponent) |  |

### SetTimeModifier

**Versions:** all flavors `[FRETM]`

```lua
obj:SetTimeModifier(modifier)
```

> Configures the time modifier used when sampling duration values for this binding.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](LuaDurationObjectShared.md#durationtimemodifier) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetToDefaults

**Versions:** all flavors `[FRETM]`

```lua
obj:SetToDefaults()
```

> Resets this duration text binding to its default state, clearing the configured font string, duration, format, formatter, and fallback text.

### SetUpdateInterval

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUpdateInterval(updateInterval)
```

> Configures the minimum number of seconds between automatic text updates. A value of zero updates every game tick.

| Argument | Type | Notes |
|---|---|---|
| `updateInterval` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetZeroDurationText

**Versions:** all flavors `[FRETM]`

```lua
obj:SetZeroDurationText(text?)
```

> Configures the text shown when the duration is not configured, or represents a zero-duration time span.

| Argument | Type | Notes |
|---|---|---|
| `text` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UpdateFontString

**Versions:** all flavors `[FRETM]`

```lua
obj:UpdateFontString()
```

> Immediately updates the configured font string from the current duration state.
