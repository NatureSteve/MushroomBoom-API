# FrameAPITooltip

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPITooltip
- **Source file(s):** `FrameAPITooltipDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddFontStrings](#objaddfontstrings) | ✓ | ✓ | · | · | · |
| [ClearPadding](#objclearpadding) | ✓ | ✓ | · | · | · |
| [GetLeftLine](#objgetleftline) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMinimumWidth](#objgetminimumwidth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPadding](#objgetpadding) | ✓ | ✓ | · | · | · |
| [GetRightLine](#objgetrightline) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMinimumWidth](#objsetminimumwidth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPadding](#objsetpadding) | ✓ | ✓ | · | · | · |
| [SetText](#objsettext) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AddFontStrings

**Versions:** Forever, Retail `[FR---]`

```lua
obj:AddFontStrings(leftFontString, rightFontString)
```

| Argument | Type | Notes |
|---|---|---|
| `leftFontString` | `SimpleFontString` |  |
| `rightFontString` | `SimpleFontString` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'leftFontString', 'Aspect': 'Enum.ForbiddenAspect.RemoveSecretAspects'}, {'Argument': 'rightFontString', 'Aspect': 'Enum.ForbiddenAspect.RemoveSecretAspects'}]`

### ClearPadding

**Versions:** Forever, Retail `[FR---]`

```lua
obj:ClearPadding()
```

> Set all padding values to 0.0 and remove the Padding SecretAspect.

### GetLeftLine

**Versions:** all flavors `[FRETM]`

```lua
leftFontString = obj:GetLeftLine(line)
```

| Argument | Type | Notes |
|---|---|---|
| `line` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `leftFontString` | `SimpleFontString` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetMinimumWidth

**Versions:** all flavors `[FRETM]`

```lua
width, forced = obj:GetMinimumWidth()
```

| Return | Type | Notes |
|---|---|---|
| `width` | `number` |  |
| `forced` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.MinimumWidth']`

### GetPadding

**Versions:** Forever, Retail `[FR---]`

```lua
right, bottom, left, top = obj:GetPadding()
```

| Return | Type | Notes |
|---|---|---|
| `right` | `number` |  |
| `bottom` | `number` |  |
| `left` | `number` |  |
| `top` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Padding']`

### GetRightLine

**Versions:** all flavors `[FRETM]`

```lua
rightFontString = obj:GetRightLine(line)
```

| Argument | Type | Notes |
|---|---|---|
| `line` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `rightFontString` | `SimpleFontString` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMinimumWidth

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMinimumWidth(width, force)
```

| Argument | Type | Notes |
|---|---|---|
| `width` | `number` |  |
| `force` | `bool` | default `False` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.MinimumWidth']`, `SecretArguments=AllowedWhenUntainted`

### SetPadding

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetPadding(right, bottom, left?, top?)
```

| Argument | Type | Notes |
|---|---|---|
| `right` | `number` |  |
| `bottom` | `number` |  |
| `left` | `number?` |  |
| `top` | `number?` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Padding']`, `SecretArguments=AllowedWhenUntainted`

### SetText

**Versions:** all flavors `[FRETM]`

```lua
obj:SetText(text, colorR, colorG, colorB, alpha, wrap)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | ConditionalSecret |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `alpha` | `number` | default `1`; ConditionalSecret |
| `wrap` | `bool` | default `False`; ConditionalSecret |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Text']`, `SecretArguments=AllowedWhenTainted`
