# SimpleMessageFrameAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleMessageFrameAPI
- **Source file(s):** `SimpleMessageFrameAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AddMessage](#objaddmessage) | ✓ | ✓ | ✓ | ✓ |
| [Clear](#objclear) | ✓ | ✓ | ✓ | ✓ |
| [GetFadeDuration](#objgetfadeduration) | ✓ | ✓ | ✓ | ✓ |
| [GetFadePower](#objgetfadepower) | ✓ | ✓ | ✓ | ✓ |
| [GetFading](#objgetfading) | ✓ | ✓ | ✓ | ✓ |
| [GetFont](#objgetfont) | ✓ | ✓ | ✓ | ✓ |
| [GetFontObject](#objgetfontobject) | ✓ | ✓ | ✓ | ✓ |
| [GetFontStringByID](#objgetfontstringbyid) | ✓ | ✓ | ✓ | ✓ |
| [GetIndentedWordWrap](#objgetindentedwordwrap) | ✓ | ✓ | ✓ | ✓ |
| [GetInsertMode](#objgetinsertmode) | ✓ | ✓ | ✓ | ✓ |
| [GetJustifyH](#objgetjustifyh) | ✓ | ✓ | ✓ | ✓ |
| [GetJustifyV](#objgetjustifyv) | ✓ | ✓ | ✓ | ✓ |
| [GetShadowColor](#objgetshadowcolor) | ✓ | ✓ | ✓ | ✓ |
| [GetShadowOffset](#objgetshadowoffset) | ✓ | ✓ | ✓ | ✓ |
| [GetSpacing](#objgetspacing) | ✓ | ✓ | ✓ | ✓ |
| [GetTextColor](#objgettextcolor) | ✓ | ✓ | ✓ | ✓ |
| [GetTimeVisible](#objgettimevisible) | ✓ | ✓ | ✓ | ✓ |
| [HasMessageByID](#objhasmessagebyid) | ✓ | ✓ | ✓ | ✓ |
| [ResetMessageFadeByID](#objresetmessagefadebyid) | ✓ | ✓ | ✓ | ✓ |
| [SetFadeDuration](#objsetfadeduration) | ✓ | ✓ | ✓ | ✓ |
| [SetFadePower](#objsetfadepower) | ✓ | ✓ | ✓ | ✓ |
| [SetFading](#objsetfading) | ✓ | ✓ | ✓ | ✓ |
| [SetFont](#objsetfont) | ✓ | ✓ | ✓ | ✓ |
| [SetFontObject](#objsetfontobject) | ✓ | ✓ | ✓ | ✓ |
| [SetIndentedWordWrap](#objsetindentedwordwrap) | ✓ | ✓ | ✓ | ✓ |
| [SetInsertMode](#objsetinsertmode) | ✓ | ✓ | ✓ | ✓ |
| [SetJustifyH](#objsetjustifyh) | ✓ | ✓ | ✓ | ✓ |
| [SetJustifyV](#objsetjustifyv) | ✓ | ✓ | ✓ | ✓ |
| [SetShadowColor](#objsetshadowcolor) | ✓ | ✓ | ✓ | ✓ |
| [SetShadowOffset](#objsetshadowoffset) | ✓ | ✓ | ✓ | ✓ |
| [SetSpacing](#objsetspacing) | ✓ | ✓ | ✓ | ✓ |
| [SetTextColor](#objsettextcolor) | ✓ | ✓ | ✓ | ✓ |
| [SetTimeVisible](#objsettimevisible) | ✓ | ✓ | ✓ | ✓ |

### AddMessage

**Versions:** all flavors `[RETM]`

```lua
obj:AddMessage(text, colorR, colorG, colorB, a?, messageID?)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |
| `messageID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### Clear

**Versions:** all flavors `[RETM]`

```lua
obj:Clear()
```

### GetFadeDuration

**Versions:** all flavors `[RETM]`

```lua
fadeDurationSeconds = obj:GetFadeDuration()
```

| Return | Type | Notes |
|---|---|---|
| `fadeDurationSeconds` | `number` |  |

### GetFadePower

**Versions:** all flavors `[RETM]`

```lua
fadePower = obj:GetFadePower()
```

| Return | Type | Notes |
|---|---|---|
| `fadePower` | `number` |  |

### GetFading

**Versions:** all flavors `[RETM]`

```lua
isFading = obj:GetFading()
```

| Return | Type | Notes |
|---|---|---|
| `isFading` | `bool` |  |

### GetFont

**Versions:** all flavors `[RETM]`

```lua
fontFile, height, flags = obj:GetFont()
```

| Return | Type | Notes |
|---|---|---|
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

### GetFontObject

**Versions:** all flavors `[RETM]`

```lua
font = obj:GetFontObject()
```

| Return | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### GetFontStringByID

**Versions:** all flavors `[RETM]`

```lua
fontString = obj:GetFontStringByID(messageID)
```

| Argument | Type | Notes |
|---|---|---|
| `messageID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `fontString` | `SimpleFontString` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetIndentedWordWrap

**Versions:** all flavors `[RETM]`

```lua
wordWrap = obj:GetIndentedWordWrap()
```

| Return | Type | Notes |
|---|---|---|
| `wordWrap` | `bool` |  |

### GetInsertMode

**Versions:** all flavors `[RETM]`

```lua
mode = obj:GetInsertMode()
```

| Return | Type | Notes |
|---|---|---|
| `mode` | `InsertMode` |  |

### GetJustifyH

**Versions:** all flavors `[RETM]`

```lua
justifyH = obj:GetJustifyH()
```

| Return | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

### GetJustifyV

**Versions:** all flavors `[RETM]`

```lua
justifyV = obj:GetJustifyV()
```

| Return | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

### GetShadowColor

**Versions:** all flavors `[RETM]`

```lua
colorR, colorG, colorB, colorA = obj:GetShadowColor()
```

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### GetShadowOffset

**Versions:** all flavors `[RETM]`

```lua
offsetX, offsetY = obj:GetShadowOffset()
```

| Return | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

### GetSpacing

**Versions:** all flavors `[RETM]`

```lua
spacing = obj:GetSpacing()
```

| Return | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

### GetTextColor

**Versions:** all flavors `[RETM]`

```lua
colorR, colorG, colorB, colorA = obj:GetTextColor()
```

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### GetTimeVisible

**Versions:** all flavors `[RETM]`

```lua
timeVisibleSeconds = obj:GetTimeVisible()
```

| Return | Type | Notes |
|---|---|---|
| `timeVisibleSeconds` | `number` |  |

### HasMessageByID

**Versions:** all flavors `[RETM]`

```lua
hasMessage = obj:HasMessageByID(messageID)
```

| Argument | Type | Notes |
|---|---|---|
| `messageID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasMessage` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ResetMessageFadeByID

**Versions:** all flavors `[RETM]`

```lua
obj:ResetMessageFadeByID(messageID)
```

| Argument | Type | Notes |
|---|---|---|
| `messageID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFadeDuration

**Versions:** all flavors `[RETM]`

```lua
obj:SetFadeDuration(fadeDurationSeconds)
```

| Argument | Type | Notes |
|---|---|---|
| `fadeDurationSeconds` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFadePower

**Versions:** all flavors `[RETM]`

```lua
obj:SetFadePower(fadePower)
```

| Argument | Type | Notes |
|---|---|---|
| `fadePower` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFading

**Versions:** all flavors `[RETM]`

```lua
obj:SetFading(fading)
```

| Argument | Type | Notes |
|---|---|---|
| `fading` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFont

**Versions:** all flavors `[RETM]`

```lua
obj:SetFont(fontFile, height, flags)
```

| Argument | Type | Notes |
|---|---|---|
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

Flags: `RequiresValidFontAsset`, `RequiresValidFontHeight`, `SecretArguments=AllowedWhenUntainted`

### SetFontObject

**Versions:** all flavors `[RETM]`

```lua
obj:SetFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetIndentedWordWrap

**Versions:** all flavors `[RETM]`

```lua
obj:SetIndentedWordWrap(wordWrap)
```

| Argument | Type | Notes |
|---|---|---|
| `wordWrap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetInsertMode

**Versions:** all flavors `[RETM]`

```lua
obj:SetInsertMode(mode)
```

| Argument | Type | Notes |
|---|---|---|
| `mode` | `InsertMode` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetJustifyH

**Versions:** all flavors `[RETM]`

```lua
obj:SetJustifyH(justifyH)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetJustifyV

**Versions:** all flavors `[RETM]`

```lua
obj:SetJustifyV(justifyV)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetShadowColor

**Versions:** all flavors `[RETM]`

```lua
obj:SetShadowColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetShadowOffset

**Versions:** all flavors `[RETM]`

```lua
obj:SetShadowOffset(offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSpacing

**Versions:** all flavors `[RETM]`

```lua
obj:SetSpacing(spacing)
```

| Argument | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTextColor

**Versions:** all flavors `[RETM]`

```lua
obj:SetTextColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTimeVisible

**Versions:** all flavors `[RETM]`

```lua
obj:SetTimeVisible(timeVisibleSeconds)
```

| Argument | Type | Notes |
|---|---|---|
| `timeVisibleSeconds` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
