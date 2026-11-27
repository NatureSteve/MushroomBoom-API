# SimpleStatusBarAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleStatusBarAPI
- **Source file(s):** `SimpleStatusBarAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetFillStyle](#objgetfillstyle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInterpolatedValue](#objgetinterpolatedvalue) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMinMaxValues](#objgetminmaxvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOrientation](#objgetorientation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRenderMode](#objgetrendermode) | ✓ | ✓ | · | · | · |
| [GetReverseFill](#objgetreversefill) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRotatesTexture](#objgetrotatestexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStatusBarColor](#objgetstatusbarcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStatusBarDesaturation](#objgetstatusbardesaturation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStatusBarTexture](#objgetstatusbartexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTimerDuration](#objgettimerduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetValue](#objgetvalue) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInterpolating](#objisinterpolating) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsStatusBarDesaturated](#objisstatusbardesaturated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetColorFill](#objsetcolorfill) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFillStyle](#objsetfillstyle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMinMaxValues](#objsetminmaxvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOrientation](#objsetorientation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRenderMode](#objsetrendermode) | ✓ | ✓ | · | · | · |
| [SetReverseFill](#objsetreversefill) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRotatesTexture](#objsetrotatestexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetStatusBarColor](#objsetstatusbarcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetStatusBarDesaturated](#objsetstatusbardesaturated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetStatusBarDesaturation](#objsetstatusbardesaturation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetStatusBarTexture](#objsetstatusbartexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTimerDuration](#objsettimerduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetToTargetValue](#objsettotargetvalue) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetValue](#objsetvalue) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetFillStyle

**Versions:** all flavors `[FRETM]`

```lua
fillStyle = obj:GetFillStyle()
```

| Return | Type | Notes |
|---|---|---|
| `fillStyle` | [`StatusBarFillStyle`](SimpleStatusBarConstants.md#statusbarfillstyle) |  |

### GetInterpolatedValue

**Versions:** all flavors `[FRETM]`

```lua
value = obj:GetInterpolatedValue()
```

> Returns the current interpolated value displayed by the bar.

| Return | Type | Notes |
|---|---|---|
| `value` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.BarValue']`

### GetMinMaxValues

**Versions:** all flavors `[FRETM]`

```lua
minValue, maxValue = obj:GetMinMaxValues()
```

| Return | Type | Notes |
|---|---|---|
| `minValue` | `number` |  |
| `maxValue` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.BarValue']`

### GetOrientation

**Versions:** all flavors `[FRETM]`

```lua
orientation = obj:GetOrientation()
```

| Return | Type | Notes |
|---|---|---|
| `orientation` | `Orientation` |  |

### GetRenderMode

**Versions:** Forever, Retail `[FR---]`

```lua
renderMode = obj:GetRenderMode()
```

| Return | Type | Notes |
|---|---|---|
| `renderMode` | [`StatusBarRenderMode`](SimpleStatusBarConstants.md#statusbarrendermode) |  |

### GetReverseFill

**Versions:** all flavors `[FRETM]`

```lua
isReverseFill = obj:GetReverseFill()
```

| Return | Type | Notes |
|---|---|---|
| `isReverseFill` | `bool` |  |

### GetRotatesTexture

**Versions:** all flavors `[FRETM]`

```lua
rotatesTexture = obj:GetRotatesTexture()
```

| Return | Type | Notes |
|---|---|---|
| `rotatesTexture` | `bool` |  |

### GetStatusBarColor

**Versions:** all flavors `[FRETM]`

```lua
colorR, colorG, colorB, colorA = obj:GetStatusBarColor()
```

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.VertexColor', 'Enum.SecretAspect.Alpha']`

### GetStatusBarDesaturation

**Versions:** all flavors `[FRETM]`

```lua
desaturation = obj:GetStatusBarDesaturation()
```

| Return | Type | Notes |
|---|---|---|
| `desaturation` | `normalizedValue` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Desaturation']`

### GetStatusBarTexture

**Versions:** all flavors `[FRETM]`

```lua
texture = obj:GetStatusBarTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### GetTimerDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = obj:GetTimerDuration()
```

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

### GetValue

**Versions:** all flavors `[FRETM]`

```lua
value = obj:GetValue()
```

| Return | Type | Notes |
|---|---|---|
| `value` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.BarValue']`

### IsInterpolating

**Versions:** all flavors `[FRETM]`

```lua
isInterpolating = obj:IsInterpolating()
```

> Returns true if the status bar is currently interpolating toward a target value.

| Return | Type | Notes |
|---|---|---|
| `isInterpolating` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.BarValue']`

### IsStatusBarDesaturated

**Versions:** all flavors `[FRETM]`

```lua
desaturated = obj:IsStatusBarDesaturated()
```

| Return | Type | Notes |
|---|---|---|
| `desaturated` | `bool` |  |

Flags: `RequiresStatusBarDesaturationAccess`, `SecretReturnsForAspect=['Enum.SecretAspect.Desaturation']`

### SetColorFill

**Versions:** all flavors `[FRETM]`

```lua
obj:SetColorFill(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFillStyle

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFillStyle(fillStyle)
```

| Argument | Type | Notes |
|---|---|---|
| `fillStyle` | [`StatusBarFillStyle`](SimpleStatusBarConstants.md#statusbarfillstyle) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMinMaxValues

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMinMaxValues(minValue, maxValue, interpolation)
```

| Argument | Type | Notes |
|---|---|---|
| `minValue` | `number` |  |
| `maxValue` | `number` |  |
| `interpolation` | [`StatusBarInterpolation`](SimpleStatusBarConstants.md#statusbarinterpolation) | default `Immediate`; NeverSecret |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.BarValue']`, `SecretArguments=AllowedWhenTainted`

### SetOrientation

**Versions:** all flavors `[FRETM]`

```lua
obj:SetOrientation(orientation)
```

| Argument | Type | Notes |
|---|---|---|
| `orientation` | `Orientation` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRenderMode

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetRenderMode(renderMode)
```

| Argument | Type | Notes |
|---|---|---|
| `renderMode` | [`StatusBarRenderMode`](SimpleStatusBarConstants.md#statusbarrendermode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetReverseFill

**Versions:** all flavors `[FRETM]`

```lua
obj:SetReverseFill(isReverseFill)
```

| Argument | Type | Notes |
|---|---|---|
| `isReverseFill` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRotatesTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetRotatesTexture(rotatesTexture)
```

| Argument | Type | Notes |
|---|---|---|
| `rotatesTexture` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetStatusBarColor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetStatusBarColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.VertexColor', 'Enum.SecretAspect.Alpha']`, `SecretArguments=AllowedWhenTainted`

### SetStatusBarDesaturated

**Versions:** all flavors `[FRETM]`

```lua
obj:SetStatusBarDesaturated(desaturated)
```

| Argument | Type | Notes |
|---|---|---|
| `desaturated` | `bool` | default `False` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Desaturation']`, `SecretArguments=AllowedWhenTainted`

### SetStatusBarDesaturation

**Versions:** all flavors `[FRETM]`

```lua
obj:SetStatusBarDesaturation(desaturation)
```

| Argument | Type | Notes |
|---|---|---|
| `desaturation` | `normalizedValue` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Desaturation']`, `SecretArguments=AllowedWhenTainted`

### SetStatusBarTexture

**Versions:** all flavors `[FRETM]`

```lua
success = obj:SetStatusBarTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetTimerDuration

**Versions:** all flavors `[FRETM]`

```lua
obj:SetTimerDuration(duration, interpolation, direction)
```

| Argument | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |
| `interpolation` | [`StatusBarInterpolation`](SimpleStatusBarConstants.md#statusbarinterpolation) | default `Immediate` |
| `direction` | [`StatusBarTimerDirection`](SimpleStatusBarConstants.md#statusbartimerdirection) | default `ElapsedTime` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetToTargetValue

**Versions:** all flavors `[FRETM]`

```lua
obj:SetToTargetValue()
```

> Immediately finishes any interpolation of the bar and snaps it to the target value.

### SetValue

**Versions:** all flavors `[FRETM]`

```lua
obj:SetValue(value, interpolation)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` |  |
| `interpolation` | [`StatusBarInterpolation`](SimpleStatusBarConstants.md#statusbarinterpolation) | default `Immediate`; NeverSecret |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.BarValue']`, `SecretArguments=AllowedWhenTainted`
