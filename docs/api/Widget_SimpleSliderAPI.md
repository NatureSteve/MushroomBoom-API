# SimpleSliderAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleSliderAPI
- **Source file(s):** `SimpleSliderAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [Disable](#objdisable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Enable](#objenable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMinMaxValues](#objgetminmaxvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetObeyStepOnDrag](#objgetobeystepondrag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOrientation](#objgetorientation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStepsPerPage](#objgetstepsperpage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetThumbTexture](#objgetthumbtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetValue](#objgetvalue) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetValueStep](#objgetvaluestep) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDraggingThumb](#objisdraggingthumb) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEnabled](#objisenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetEnabled](#objsetenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMinMaxValues](#objsetminmaxvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetObeyStepOnDrag](#objsetobeystepondrag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOrientation](#objsetorientation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetStepsPerPage](#objsetstepsperpage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetThumbTexture](#objsetthumbtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetValue](#objsetvalue) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetValueStep](#objsetvaluestep) | ✓ | ✓ | ✓ | ✓ | ✓ |

### Disable

**Versions:** all flavors `[FRETM]`

```lua
obj:Disable()
```

### Enable

**Versions:** all flavors `[FRETM]`

```lua
obj:Enable()
```

### GetMinMaxValues

**Versions:** all flavors `[FRETM]`

```lua
minValue, maxValue = obj:GetMinMaxValues()
```

| Return | Type | Notes |
|---|---|---|
| `minValue` | `number` |  |
| `maxValue` | `number` |  |

### GetObeyStepOnDrag

**Versions:** all flavors `[FRETM]`

```lua
isObeyStepOnDrag = obj:GetObeyStepOnDrag()
```

| Return | Type | Notes |
|---|---|---|
| `isObeyStepOnDrag` | `bool` |  |

### GetOrientation

**Versions:** all flavors `[FRETM]`

```lua
orientation = obj:GetOrientation()
```

| Return | Type | Notes |
|---|---|---|
| `orientation` | `Orientation` |  |

### GetStepsPerPage

**Versions:** all flavors `[FRETM]`

```lua
stepsPerPage = obj:GetStepsPerPage()
```

| Return | Type | Notes |
|---|---|---|
| `stepsPerPage` | `number` |  |

### GetThumbTexture

**Versions:** all flavors `[FRETM]`

```lua
texture = obj:GetThumbTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### GetValue

**Versions:** all flavors `[FRETM]`

```lua
value = obj:GetValue()
```

| Return | Type | Notes |
|---|---|---|
| `value` | `number` |  |

### GetValueStep

**Versions:** all flavors `[FRETM]`

```lua
valueStep = obj:GetValueStep()
```

| Return | Type | Notes |
|---|---|---|
| `valueStep` | `number` |  |

### IsDraggingThumb

**Versions:** all flavors `[FRETM]`

```lua
isDraggingThumb = obj:IsDraggingThumb()
```

| Return | Type | Notes |
|---|---|---|
| `isDraggingThumb` | `bool` |  |

### IsEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = obj:IsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### SetEnabled

**Versions:** all flavors `[FRETM]`

```lua
obj:SetEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMinMaxValues

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMinMaxValues(minValue, maxValue)
```

| Argument | Type | Notes |
|---|---|---|
| `minValue` | `number` |  |
| `maxValue` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetObeyStepOnDrag

**Versions:** all flavors `[FRETM]`

```lua
obj:SetObeyStepOnDrag(obeyStepOnDrag)
```

| Argument | Type | Notes |
|---|---|---|
| `obeyStepOnDrag` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetOrientation

**Versions:** all flavors `[FRETM]`

```lua
obj:SetOrientation(orientation)
```

| Argument | Type | Notes |
|---|---|---|
| `orientation` | `Orientation` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetStepsPerPage

**Versions:** all flavors `[FRETM]`

```lua
obj:SetStepsPerPage(stepsPerPage)
```

| Argument | Type | Notes |
|---|---|---|
| `stepsPerPage` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetThumbTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetThumbTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetValue

**Versions:** all flavors `[FRETM]`

```lua
obj:SetValue(value, treatAsMouseEvent)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` |  |
| `treatAsMouseEvent` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetValueStep

**Versions:** all flavors `[FRETM]`

```lua
obj:SetValueStep(valueStep)
```

| Argument | Type | Notes |
|---|---|---|
| `valueStep` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
