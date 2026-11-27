# SimpleButtonAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleButtonAPI
- **Source file(s):** `SimpleButtonAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearDisabledTexture](#objcleardisabledtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearHighlightTexture](#objclearhighlighttexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearNormalTexture](#objclearnormaltexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearPushedTexture](#objclearpushedtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Click](#objclick) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Disable](#objdisable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Enable](#objenable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetButtonState](#objgetbuttonstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDisabledFontObject](#objgetdisabledfontobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDisabledTexture](#objgetdisabledtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFontString](#objgetfontstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHighlightFontObject](#objgethighlightfontobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHighlightTexture](#objgethighlighttexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMotionScriptsWhileDisabled](#objgetmotionscriptswhiledisabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNormalFontObject](#objgetnormalfontobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNormalTexture](#objgetnormaltexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPushedTextOffset](#objgetpushedtextoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPushedTexture](#objgetpushedtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetText](#objgettext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTextHeight](#objgettextheight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTextWidth](#objgettextwidth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEnabled](#objisenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RegisterForClicks](#objregisterforclicks) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RegisterForMouse](#objregisterformouse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetButtonState](#objsetbuttonstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDisabledAtlas](#objsetdisabledatlas) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDisabledFontObject](#objsetdisabledfontobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDisabledTexture](#objsetdisabledtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetEnabled](#objsetenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFontString](#objsetfontstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFormattedText](#objsetformattedtext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHighlightAtlas](#objsethighlightatlas) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHighlightFontObject](#objsethighlightfontobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHighlightTexture](#objsethighlighttexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMotionScriptsWhileDisabled](#objsetmotionscriptswhiledisabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetNormalAtlas](#objsetnormalatlas) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetNormalFontObject](#objsetnormalfontobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetNormalTexture](#objsetnormaltexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPushedAtlas](#objsetpushedatlas) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPushedTextOffset](#objsetpushedtextoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPushedTexture](#objsetpushedtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetText](#objsettext) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ClearDisabledTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearDisabledTexture()
```

### ClearHighlightTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearHighlightTexture()
```

### ClearNormalTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearNormalTexture()
```

### ClearPushedTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearPushedTexture()
```

### Click

**Versions:** all flavors `[FRETM]`

```lua
obj:Click(button, isDown)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `cstring` | default `LeftButton` |
| `isDown` | `bool` | default `False` |

Flags: `SecretArguments=NotAllowed`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptedInput'}]`

### Disable

**Versions:** all flavors `[FRETM]`

```lua
obj:Disable()
```

Flags: `IsProtectedFunction`

### Enable

**Versions:** all flavors `[FRETM]`

```lua
obj:Enable()
```

Flags: `IsProtectedFunction`

### GetButtonState

**Versions:** all flavors `[FRETM]`

```lua
buttonState = obj:GetButtonState()
```

| Return | Type | Notes |
|---|---|---|
| `buttonState` | `SimpleButtonStateToken` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ButtonState']`

### GetDisabledFontObject

**Versions:** all flavors `[FRETM]`

```lua
font = obj:GetDisabledFontObject()
```

| Return | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### GetDisabledTexture

**Versions:** all flavors `[FRETM]`

```lua
texture = obj:GetDisabledTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### GetFontString

**Versions:** all flavors `[FRETM]`

```lua
fontString = obj:GetFontString()
```

| Return | Type | Notes |
|---|---|---|
| `fontString` | `SimpleFontString` |  |

### GetHighlightFontObject

**Versions:** all flavors `[FRETM]`

```lua
font = obj:GetHighlightFontObject()
```

| Return | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### GetHighlightTexture

**Versions:** all flavors `[FRETM]`

```lua
texture = obj:GetHighlightTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### GetMotionScriptsWhileDisabled

**Versions:** all flavors `[FRETM]`

```lua
motionScriptsWhileDisabled = obj:GetMotionScriptsWhileDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `motionScriptsWhileDisabled` | `bool` |  |

### GetNormalFontObject

**Versions:** all flavors `[FRETM]`

```lua
font = obj:GetNormalFontObject()
```

| Return | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### GetNormalTexture

**Versions:** all flavors `[FRETM]`

```lua
texture = obj:GetNormalTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### GetPushedTextOffset

**Versions:** all flavors `[FRETM]`

```lua
offsetX, offsetY = obj:GetPushedTextOffset()
```

| Return | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

### GetPushedTexture

**Versions:** all flavors `[FRETM]`

```lua
texture = obj:GetPushedTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### GetText

**Versions:** all flavors `[FRETM]`

```lua
text = obj:GetText()
```

| Return | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Text']`

### GetTextHeight

**Versions:** all flavors `[FRETM]`

```lua
height = obj:GetTextHeight()
```

| Return | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

### GetTextWidth

**Versions:** all flavors `[FRETM]`

```lua
width = obj:GetTextWidth()
```

| Return | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

### IsEnabled

**Versions:** all flavors `[FRETM]`

```lua
isEnabled = obj:IsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ButtonState']`

### RegisterForClicks

**Versions:** all flavors `[FRETM]`

```lua
obj:RegisterForClicks(buttons)
```

| Argument | Type | Notes |
|---|---|---|
| `buttons` | `ClickButton` | stride 1 |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### RegisterForMouse

**Versions:** all flavors `[FRETM]`

```lua
obj:RegisterForMouse(buttons)
```

| Argument | Type | Notes |
|---|---|---|
| `buttons` | `ClickButton` | stride 1 |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### SetButtonState

**Versions:** all flavors `[FRETM]`

```lua
obj:SetButtonState(buttonState, lock)
```

| Argument | Type | Notes |
|---|---|---|
| `buttonState` | `SimpleButtonStateToken` |  |
| `lock` | `bool` | default `False` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.ButtonState']`, `SecretArguments=AllowedWhenUntainted`

### SetDisabledAtlas

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDisabledAtlas(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetDisabledFontObject

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDisabledFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetDisabledTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDisabledTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetEnabled

**Versions:** all flavors `[FRETM]`

```lua
obj:SetEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `False` |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.ButtonState']`, `SecretArguments=AllowedWhenUntainted`

### SetFontString

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFontString(fontString)
```

| Argument | Type | Notes |
|---|---|---|
| `fontString` | `SimpleFontString` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetFormattedText

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFormattedText(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Text']`, `SecretArguments=AllowedWhenUntainted`

### SetHighlightAtlas

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHighlightAtlas(atlas, blendMode?)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |
| `blendMode` | `BlendMode?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetHighlightFontObject

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHighlightFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetHighlightTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHighlightTexture(asset, blendMode?)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |
| `blendMode` | `BlendMode?` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetMotionScriptsWhileDisabled

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMotionScriptsWhileDisabled(motionScriptsWhileDisabled)
```

| Argument | Type | Notes |
|---|---|---|
| `motionScriptsWhileDisabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetNormalAtlas

**Versions:** all flavors `[FRETM]`

```lua
obj:SetNormalAtlas(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetNormalFontObject

**Versions:** all flavors `[FRETM]`

```lua
obj:SetNormalFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetNormalTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetNormalTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetPushedAtlas

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPushedAtlas(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPushedTextOffset

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPushedTextOffset(offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPushedTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPushedTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetText

**Versions:** all flavors `[FRETM]`

```lua
obj:SetText(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | default `` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Text']`, `SecretArguments=AllowedWhenUntainted`
