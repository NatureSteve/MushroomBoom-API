# SimpleRegionAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleRegionAPI
- **Source file(s):** `SimpleRegionAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAlpha](#objgetalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDrawLayer](#objgetdrawlayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEffectiveScale](#objgeteffectivescale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScale](#objgetscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetVertexColor](#objgetvertexcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsIgnoringParentAlpha](#objisignoringparentalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsIgnoringParentScale](#objisignoringparentscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsObjectLoaded](#objisobjectloaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAlpha](#objsetalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAlphaFromBoolean](#objsetalphafromboolean) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDrawLayer](#objsetdrawlayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIgnoreParentAlpha](#objsetignoreparentalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIgnoreParentScale](#objsetignoreparentscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetScale](#objsetscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetVertexColor](#objsetvertexcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetVertexColorFromBoolean](#objsetvertexcolorfromboolean) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetAlpha

**Versions:** all flavors `[FRETM]`

```lua
alpha = obj:GetAlpha()
```

| Return | Type | Notes |
|---|---|---|
| `alpha` | `SingleColorValue` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Alpha']`

### GetDrawLayer

**Versions:** all flavors `[FRETM]`

```lua
layer, sublayer = obj:GetDrawLayer()
```

| Return | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |
| `sublayer` | `number` |  |

### GetEffectiveScale

**Versions:** all flavors `[FRETM]`

```lua
effectiveScale = obj:GetEffectiveScale()
```

| Return | Type | Notes |
|---|---|---|
| `effectiveScale` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Scale']`

### GetScale

**Versions:** all flavors `[FRETM]`

```lua
scale = obj:GetScale()
```

| Return | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Scale']`

### GetVertexColor

**Versions:** all flavors `[FRETM]`

```lua
colorR, colorG, colorB, colorA = obj:GetVertexColor()
```

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `MayReturnNothing`, `SecretReturnsForAspect=['Enum.SecretAspect.VertexColor', 'Enum.SecretAspect.Alpha']`

### IsIgnoringParentAlpha

**Versions:** all flavors `[FRETM]`

```lua
isIgnoring = obj:IsIgnoringParentAlpha()
```

| Return | Type | Notes |
|---|---|---|
| `isIgnoring` | `bool` |  |

### IsIgnoringParentScale

**Versions:** all flavors `[FRETM]`

```lua
isIgnoring = obj:IsIgnoringParentScale()
```

| Return | Type | Notes |
|---|---|---|
| `isIgnoring` | `bool` |  |

### IsObjectLoaded

**Versions:** all flavors `[FRETM]`

```lua
isLoaded = obj:IsObjectLoaded()
```

| Return | Type | Notes |
|---|---|---|
| `isLoaded` | `bool` |  |

### SetAlpha

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `SingleColorValue` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Alpha']`, `SecretArguments=AllowedWhenTainted`

### SetAlphaFromBoolean

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAlphaFromBoolean(value, alphaIfTrue, alphaIfFalse)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `bool` |  |
| `alphaIfTrue` | `SingleColorValue` | default `255` |
| `alphaIfFalse` | `SingleColorValue` | default `0` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Alpha']`, `SecretArguments=AllowedWhenTainted`

### SetDrawLayer

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDrawLayer(layer, sublevel)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |
| `sublevel` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetIgnoreParentAlpha

**Versions:** all flavors `[FRETM]`

```lua
obj:SetIgnoreParentAlpha(ignore)
```

| Argument | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetIgnoreParentScale

**Versions:** all flavors `[FRETM]`

```lua
obj:SetIgnoreParentScale(ignore)
```

| Argument | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### SetScale

**Versions:** all flavors `[FRETM]`

```lua
obj:SetScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.Scale']`, `SecretArguments=AllowedWhenUntainted`

### SetVertexColor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetVertexColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.VertexColor', 'Enum.SecretAspect.Alpha']`, `SecretArguments=AllowedWhenTainted`

### SetVertexColorFromBoolean

**Versions:** all flavors `[FRETM]`

```lua
obj:SetVertexColorFromBoolean(value, colorIfTrue, colorIfFalse)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `bool` |  |
| `colorIfTrue` | `colorRGBA (ColorMixin)` |  |
| `colorIfFalse` | `colorRGBA (ColorMixin)` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.VertexColor', 'Enum.SecretAspect.Alpha']`, `SecretArguments=AllowedWhenTainted`
