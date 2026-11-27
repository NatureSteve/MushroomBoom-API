# SimpleColorSelectAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleColorSelectAPI
- **Source file(s):** `SimpleColorSelectAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ClearColorWheelTexture](#objclearcolorwheeltexture) | ✓ | ✓ | ✓ | ✓ |
| [GetColorAlpha](#objgetcoloralpha) | ✓ | ✓ | ✓ | ✓ |
| [GetColorAlphaTexture](#objgetcoloralphatexture) | ✓ | ✓ | ✓ | ✓ |
| [GetColorAlphaThumbTexture](#objgetcoloralphathumbtexture) | ✓ | ✓ | ✓ | ✓ |
| [GetColorHSV](#objgetcolorhsv) | ✓ | ✓ | ✓ | ✓ |
| [GetColorRGB](#objgetcolorrgb) | ✓ | ✓ | ✓ | ✓ |
| [GetColorValueTexture](#objgetcolorvaluetexture) | ✓ | ✓ | ✓ | ✓ |
| [GetColorValueThumbTexture](#objgetcolorvaluethumbtexture) | ✓ | ✓ | ✓ | ✓ |
| [GetColorWheelTexture](#objgetcolorwheeltexture) | ✓ | ✓ | ✓ | ✓ |
| [GetColorWheelThumbTexture](#objgetcolorwheelthumbtexture) | ✓ | ✓ | ✓ | ✓ |
| [SetColorAlpha](#objsetcoloralpha) | ✓ | ✓ | ✓ | ✓ |
| [SetColorAlphaTexture](#objsetcoloralphatexture) | ✓ | ✓ | ✓ | ✓ |
| [SetColorAlphaThumbTexture](#objsetcoloralphathumbtexture) | ✓ | ✓ | ✓ | ✓ |
| [SetColorHSV](#objsetcolorhsv) | ✓ | ✓ | ✓ | ✓ |
| [SetColorRGB](#objsetcolorrgb) | ✓ | ✓ | ✓ | ✓ |
| [SetColorValueTexture](#objsetcolorvaluetexture) | ✓ | ✓ | ✓ | ✓ |
| [SetColorValueThumbTexture](#objsetcolorvaluethumbtexture) | ✓ | ✓ | ✓ | ✓ |
| [SetColorWheelTexture](#objsetcolorwheeltexture) | ✓ | ✓ | ✓ | ✓ |
| [SetColorWheelThumbTexture](#objsetcolorwheelthumbtexture) | ✓ | ✓ | ✓ | ✓ |

### ClearColorWheelTexture

**Versions:** all flavors `[RETM]`

```lua
obj:ClearColorWheelTexture()
```

### GetColorAlpha

**Versions:** all flavors `[RETM]`

```lua
alpha = obj:GetColorAlpha()
```

| Return | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

### GetColorAlphaTexture

**Versions:** all flavors `[RETM]`

```lua
texture = obj:GetColorAlphaTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### GetColorAlphaThumbTexture

**Versions:** all flavors `[RETM]`

```lua
texture = obj:GetColorAlphaThumbTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### GetColorHSV

**Versions:** all flavors `[RETM]`

```lua
hsvX, hsvY, hsvZ = obj:GetColorHSV()
```

| Return | Type | Notes |
|---|---|---|
| `hsvX` | `number` |  |
| `hsvY` | `number` |  |
| `hsvZ` | `number` |  |

### GetColorRGB

**Versions:** all flavors `[RETM]`

```lua
rgbR, rgbG, rgbB = obj:GetColorRGB()
```

| Return | Type | Notes |
|---|---|---|
| `rgbR` | `number` |  |
| `rgbG` | `number` |  |
| `rgbB` | `number` |  |

### GetColorValueTexture

**Versions:** all flavors `[RETM]`

```lua
texture = obj:GetColorValueTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### GetColorValueThumbTexture

**Versions:** all flavors `[RETM]`

```lua
texture = obj:GetColorValueThumbTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### GetColorWheelTexture

**Versions:** all flavors `[RETM]`

```lua
texture = obj:GetColorWheelTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### GetColorWheelThumbTexture

**Versions:** all flavors `[RETM]`

```lua
texture = obj:GetColorWheelThumbTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SetColorAlpha

**Versions:** all flavors `[RETM]`

```lua
obj:SetColorAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=NotAllowed`

### SetColorAlphaTexture

**Versions:** all flavors `[RETM]`

```lua
obj:SetColorAlphaTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetColorAlphaThumbTexture

**Versions:** all flavors `[RETM]`

```lua
obj:SetColorAlphaThumbTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetColorHSV

**Versions:** all flavors `[RETM]`

```lua
obj:SetColorHSV(hsvX, hsvY, hsvZ)
```

| Argument | Type | Notes |
|---|---|---|
| `hsvX` | `number` |  |
| `hsvY` | `number` |  |
| `hsvZ` | `number` |  |

Flags: `SecretArguments=NotAllowed`

### SetColorRGB

**Versions:** all flavors `[RETM]`

```lua
obj:SetColorRGB(rgbR, rgbG, rgbB)
```

| Argument | Type | Notes |
|---|---|---|
| `rgbR` | `number` |  |
| `rgbG` | `number` |  |
| `rgbB` | `number` |  |

Flags: `SecretArguments=NotAllowed`

### SetColorValueTexture

**Versions:** all flavors `[RETM]`

```lua
obj:SetColorValueTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetColorValueThumbTexture

**Versions:** all flavors `[RETM]`

```lua
obj:SetColorValueThumbTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetColorWheelTexture

**Versions:** all flavors `[RETM]`

```lua
obj:SetColorWheelTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetColorWheelThumbTexture

**Versions:** all flavors `[RETM]`

```lua
obj:SetColorWheelThumbTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`
