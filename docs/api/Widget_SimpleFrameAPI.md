# SimpleFrameAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleFrameAPI
- **Source file(s):** `SimpleFrameAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AbortDrag](#objabortdrag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AddRoleset](#objaddroleset) | ✓ | ✓ | · | · | · |
| [CanChangeAttribute](#objcanchangeattribute) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearAlphaGradient](#objclearalphagradient) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearAttribute](#objclearattribute) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearAttributes](#objclearattributes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateFontString](#objcreatefontstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateLine](#objcreateline) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateMaskTexture](#objcreatemasktexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateTexture](#objcreatetexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateVectorGraphics](#objcreatevectorgraphics) | ✓ | ✓ | · | · | · |
| [DesaturateHierarchy](#objdesaturatehierarchy) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DisableDrawLayer](#objdisabledrawlayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesClipChildren](#objdoesclipchildren) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesHyperlinkPropagateToParent](#objdoeshyperlinkpropagatetoparent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EnableDrawLayer](#objenabledrawlayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EnableGamePadButton](#objenablegamepadbutton) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EnableGamePadStick](#objenablegamepadstick) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EnableKeyboard](#objenablekeyboard) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ExecuteAttribute](#objexecuteattribute) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAlpha](#objgetalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAttribute](#objgetattribute) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBoundsRect](#objgetboundsrect) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChildren](#objgetchildren) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClampRectInsets](#objgetclamprectinsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDontSavePosition](#objgetdontsaveposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEffectiveAlpha](#objgeteffectivealpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEffectiveScale](#objgeteffectivescale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEffectivelyFlattensRenderLayers](#objgeteffectivelyflattensrenderlayers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFlattensRenderLayers](#objgetflattensrenderlayers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFrameLevel](#objgetframelevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFrameStrata](#objgetframestrata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHighestFrameLevel](#objgethighestframelevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHitRectInsets](#objgethitrectinsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHyperlinksEnabled](#objgethyperlinksenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetID](#objgetid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumChildren](#objgetnumchildren) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumRegions](#objgetnumregions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOnUpdateMode](#objgetonupdatemode) | ✓ | ✓ | · | · | · |
| [GetPropagateKeyboardInput](#objgetpropagatekeyboardinput) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRaisedFrameLevel](#objgetraisedframelevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRegions](#objgetregions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetResizeBounds](#objgetresizebounds) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRolesetNames](#objgetrolesetnames) | ✓ | ✓ | · | · | · |
| [GetScale](#objgetscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetWindow](#objgetwindow) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasAlphaGradient](#objhasalphagradient) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasFixedFrameLevel](#objhasfixedframelevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasFixedFrameStrata](#objhasfixedframestrata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Hide](#objhide) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InterceptStartDrag](#objinterceptstartdrag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsClampedToScreen](#objisclampedtoscreen) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDrawLayerEnabled](#objisdrawlayerenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEventRegistered](#objiseventregistered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsFrameBuffer](#objisframebuffer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGamePadButtonEnabled](#objisgamepadbuttonenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGamePadStickEnabled](#objisgamepadstickenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHighlightLocked](#objishighlightlocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsIgnoringChildrenForBounds](#objisignoringchildrenforbounds) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsIgnoringParentAlpha](#objisignoringparentalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsIgnoringParentScale](#objisignoringparentscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsKeyboardEnabled](#objiskeyboardenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsMovable](#objismovable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsObjectLoaded](#objisobjectloaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsResizable](#objisresizable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRolesetFiltered](#objisrolesetfiltered) | ✓ | ✓ | · | · | · |
| [IsShown](#objisshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsToplevel](#objistoplevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsUserPlaced](#objisuserplaced) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsUsingParentLevel](#objisusingparentlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsVisible](#objisvisible) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LockHighlight](#objlockhighlight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Lower](#objlower) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Raise](#objraise) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RegisterAllEvents](#objregisterallevents) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RegisterEvent](#objregisterevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RegisterEventCallback](#objregistereventcallback) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RegisterForDrag](#objregisterfordrag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RegisterUnitEvent](#objregisterunitevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RegisterUnitEventCallback](#objregisteruniteventcallback) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveRoleset](#objremoveroleset) | ✓ | ✓ | · | · | · |
| [ResizeToBoundsRect](#objresizetoboundsrect) | ✓ | ✓ | · | · | · |
| [RotateTextures](#objrotatetextures) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAlpha](#objsetalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAlphaFromBoolean](#objsetalphafromboolean) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAlphaGradient](#objsetalphagradient) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAttribute](#objsetattribute) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAttributeNoHandler](#objsetattributenohandler) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetClampRectInsets](#objsetclamprectinsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetClampedToScreen](#objsetclampedtoscreen) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetClipsChildren](#objsetclipschildren) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDontSavePosition](#objsetdontsaveposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDrawLayerEnabled](#objsetdrawlayerenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFixedFrameLevel](#objsetfixedframelevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFixedFrameStrata](#objsetfixedframestrata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFlattensRenderLayers](#objsetflattensrenderlayers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFrameLevel](#objsetframelevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFrameStrata](#objsetframestrata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHighlightLocked](#objsethighlightlocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHitRectInsets](#objsethitrectinsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHyperlinkPropagateToParent](#objsethyperlinkpropagatetoparent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHyperlinksEnabled](#objsethyperlinksenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetID](#objsetid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIgnoreParentAlpha](#objsetignoreparentalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIgnoreParentScale](#objsetignoreparentscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIgnoringChildrenForBounds](#objsetignoringchildrenforbounds) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIsFrameBuffer](#objsetisframebuffer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMovable](#objsetmovable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOnUpdateMode](#objsetonupdatemode) | ✓ | ✓ | · | · | · |
| [SetPropagateKeyboardInput](#objsetpropagatekeyboardinput) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetResizable](#objsetresizable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetResizeBounds](#objsetresizebounds) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRolesets](#objsetrolesets) | ✓ | ✓ | · | · | · |
| [SetScale](#objsetscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetShown](#objsetshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetToplevel](#objsettoplevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUserPlaced](#objsetuserplaced) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUsingParentLevel](#objsetusingparentlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetWindow](#objsetwindow) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Show](#objshow) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StartMoving](#objstartmoving) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StartSizing](#objstartsizing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StopMovingOrSizing](#objstopmovingorsizing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnlockHighlight](#objunlockhighlight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnregisterAllEvents](#objunregisterallevents) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnregisterEvent](#objunregisterevent) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AbortDrag

**Versions:** all flavors `[FRETM]`

```lua
obj:AbortDrag()
```

### AddRoleset

**Versions:** Forever, Retail `[FR---]`

```lua
obj:AddRoleset(roleset)
```

> Adds a roleset tag to this frame without removing existing ones.

| Argument | Type | Notes |
|---|---|---|
| `roleset` | `string` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### CanChangeAttribute

**Versions:** all flavors `[FRETM]`

```lua
canChangeAttributes = obj:CanChangeAttribute()
```

| Return | Type | Notes |
|---|---|---|
| `canChangeAttributes` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecurity']`

### ClearAlphaGradient

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearAlphaGradient()
```

### ClearAttribute

**Versions:** all flavors `[FRETM]`

```lua
cleared = obj:ClearAttribute(attributeName)
```

| Argument | Type | Notes |
|---|---|---|
| `attributeName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `cleared` | `bool` |  |

Flags: `IsProtectedFunction`, `SecretReturnsForAspect=['Enum.SecretAspect.Attributes']`, `SecretArguments=NotAllowed`

### ClearAttributes

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearAttributes()
```

Flags: `IsProtectedFunction`

### CreateFontString

**Versions:** all flavors `[FRETM]`

```lua
line = obj:CreateFontString(name?, drawLayer?, templateName?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |
| `drawLayer` | `DrawLayer?` |  |
| `templateName` | `cstring?` |  |

| Return | Type | Notes |
|---|---|---|
| `line` | `SimpleFontString` |  |

Flags: `SecretArguments=NotAllowed`

### CreateLine

**Versions:** all flavors `[FRETM]`

```lua
line = obj:CreateLine(name?, drawLayer?, templateName?, subLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |
| `drawLayer` | `DrawLayer?` |  |
| `templateName` | `cstring?` |  |
| `subLevel` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `line` | `SimpleLine` |  |

Flags: `SecretArguments=NotAllowed`

### CreateMaskTexture

**Versions:** all flavors `[FRETM]`

```lua
maskTexture = obj:CreateMaskTexture(name?, drawLayer?, templateName?, subLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |
| `drawLayer` | `DrawLayer?` |  |
| `templateName` | `cstring?` |  |
| `subLevel` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `maskTexture` | `SimpleMaskTexture` |  |

Flags: `SecretArguments=NotAllowed`

### CreateTexture

**Versions:** all flavors `[FRETM]`

```lua
texture = obj:CreateTexture(name?, drawLayer?, templateName?, subLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |
| `drawLayer` | `DrawLayer?` |  |
| `templateName` | `cstring?` |  |
| `subLevel` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `SecretArguments=NotAllowed`

### CreateVectorGraphics

**Versions:** Forever, Retail `[FR---]`

```lua
vectorGraphics = obj:CreateVectorGraphics(name?, drawLayer?, templateName?, subLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |
| `drawLayer` | `DrawLayer?` |  |
| `templateName` | `cstring?` |  |
| `subLevel` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `vectorGraphics` | `SimpleVectorGraphics` |  |

Flags: `SecretArguments=NotAllowed`

### DesaturateHierarchy

**Versions:** all flavors `[FRETM]`

```lua
obj:DesaturateHierarchy(desaturation, excludeRoot)
```

| Argument | Type | Notes |
|---|---|---|
| `desaturation` | `number` |  |
| `excludeRoot` | `bool` | default `False` |

Flags: `SecretArguments=NotAllowed`

### DisableDrawLayer

**Versions:** all flavors `[FRETM]`

```lua
obj:DisableDrawLayer(layer)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### DoesClipChildren

**Versions:** all flavors `[FRETM]`

```lua
clipsChildren = obj:DoesClipChildren()
```

| Return | Type | Notes |
|---|---|---|
| `clipsChildren` | `bool` |  |

### DoesHyperlinkPropagateToParent

**Versions:** all flavors `[FRETM]`

```lua
canPropagate = obj:DoesHyperlinkPropagateToParent()
```

> Returns whether hyperlink events (ex. OnHyperlinkEnter, OnHyperlinkLeave, OnHyperlinkClick) are propagated to this frame's parent.

| Return | Type | Notes |
|---|---|---|
| `canPropagate` | `bool` |  |

### EnableDrawLayer

**Versions:** all flavors `[FRETM]`

```lua
obj:EnableDrawLayer(layer)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### EnableGamePadButton

**Versions:** all flavors `[FRETM]`

```lua
obj:EnableGamePadButton(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `False` |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### EnableGamePadStick

**Versions:** all flavors `[FRETM]`

```lua
obj:EnableGamePadStick(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `False` |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### EnableKeyboard

**Versions:** all flavors `[FRETM]`

```lua
obj:EnableKeyboard(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `False` |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### ExecuteAttribute

**Versions:** all flavors `[FRETM]`

```lua
success, returns, ... = obj:ExecuteAttribute(attributeName, arguments?)
```

| Argument | Type | Notes |
|---|---|---|
| `attributeName` | `cstring` |  |
| `arguments` | `cstring?` | stride 1 |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `returns` | `cstring?` | stride 1 |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Attributes']`, `SecretArguments=AllowedWhenUntainted`

### GetAlpha

**Versions:** all flavors `[FRETM]`

```lua
alpha = obj:GetAlpha()
```

| Return | Type | Notes |
|---|---|---|
| `alpha` | `SingleColorValue` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Alpha']`

### GetAttribute

**Versions:** all flavors `[FRETM]`

```lua
value = obj:GetAttribute(attributeName)
```

| Argument | Type | Notes |
|---|---|---|
| `attributeName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `value` | `cstring` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Attributes']`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetBoundsRect

**Versions:** all flavors `[FRETM]`

```lua
left, bottom, width, height = obj:GetBoundsRect()
```

| Return | Type | Notes |
|---|---|---|
| `left` | `uiUnit` | ConditionalSecret |
| `bottom` | `uiUnit` | ConditionalSecret |
| `width` | `uiUnit` | ConditionalSecret |
| `height` | `uiUnit` | ConditionalSecret |

### GetChildren

**Versions:** all flavors `[FRETM]`

```lua
children, ... = obj:GetChildren()
```

| Return | Type | Notes |
|---|---|---|
| `children` | `SimpleFrame` | stride 1 |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Hierarchy']`

### GetClampRectInsets

**Versions:** all flavors `[FRETM]`

```lua
left, right, top, bottom = obj:GetClampRectInsets()
```

| Return | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

### GetDontSavePosition

**Versions:** all flavors `[FRETM]`

```lua
dontSave = obj:GetDontSavePosition()
```

| Return | Type | Notes |
|---|---|---|
| `dontSave` | `bool` |  |

### GetEffectiveAlpha

**Versions:** all flavors `[FRETM]`

```lua
effectiveAlpha = obj:GetEffectiveAlpha()
```

| Return | Type | Notes |
|---|---|---|
| `effectiveAlpha` | `SingleColorValue` |  |

Flags: `RequiresScriptObjectAlphaAccess`, `SecretReturnsForAspect=['Enum.SecretAspect.Alpha']`

### GetEffectiveScale

**Versions:** all flavors `[FRETM]`

```lua
effectiveScale = obj:GetEffectiveScale()
```

| Return | Type | Notes |
|---|---|---|
| `effectiveScale` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Scale']`

### GetEffectivelyFlattensRenderLayers

**Versions:** all flavors `[FRETM]`

```lua
flatten = obj:GetEffectivelyFlattensRenderLayers()
```

| Return | Type | Notes |
|---|---|---|
| `flatten` | `bool` |  |

### GetFlattensRenderLayers

**Versions:** all flavors `[FRETM]`

```lua
flatten = obj:GetFlattensRenderLayers()
```

| Return | Type | Notes |
|---|---|---|
| `flatten` | `bool` |  |

### GetFrameLevel

**Versions:** all flavors `[FRETM]`

```lua
frameLevel = obj:GetFrameLevel()
```

| Return | Type | Notes |
|---|---|---|
| `frameLevel` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.FrameLevel']`

### GetFrameStrata

**Versions:** all flavors `[FRETM]`

```lua
strata = obj:GetFrameStrata()
```

| Return | Type | Notes |
|---|---|---|
| `strata` | `FrameStrata` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.FrameStrata']`

### GetHighestFrameLevel

**Versions:** all flavors `[FRETM]`

```lua
frameLevel = obj:GetHighestFrameLevel(iterateAllChildren)
```

> Returns the highest framelevel of the frame and its first order children, or all children if iterateAllChildren is true.

| Argument | Type | Notes |
|---|---|---|
| `iterateAllChildren` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `frameLevel` | `number` | ConditionalSecret |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetHitRectInsets

**Versions:** all flavors `[FRETM]`

```lua
left, right, top, bottom = obj:GetHitRectInsets()
```

| Return | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

### GetHyperlinksEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = obj:GetHyperlinksEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### GetID

**Versions:** all flavors `[FRETM]`

```lua
id = obj:GetID()
```

| Return | Type | Notes |
|---|---|---|
| `id` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ID']`

### GetNumChildren

**Versions:** all flavors `[FRETM]`

```lua
numChildren = obj:GetNumChildren()
```

| Return | Type | Notes |
|---|---|---|
| `numChildren` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Hierarchy']`

### GetNumRegions

**Versions:** all flavors `[FRETM]`

```lua
numRegions = obj:GetNumRegions()
```

| Return | Type | Notes |
|---|---|---|
| `numRegions` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Hierarchy']`

### GetOnUpdateMode

**Versions:** Forever, Retail `[FR---]`

```lua
onUpdateMode = obj:GetOnUpdateMode()
```

> Returns the currently configured OnUpdate script execution mode.

| Return | Type | Notes |
|---|---|---|
| `onUpdateMode` | [`OnUpdateMode`](SimpleFrameScriptObjectConstants.md#onupdatemode) |  |

### GetPropagateKeyboardInput

**Versions:** all flavors `[FRETM]`

```lua
propagate = obj:GetPropagateKeyboardInput()
```

| Return | Type | Notes |
|---|---|---|
| `propagate` | `bool` |  |

### GetRaisedFrameLevel

**Versions:** all flavors `[FRETM]`

```lua
frameLevel = obj:GetRaisedFrameLevel()
```

| Return | Type | Notes |
|---|---|---|
| `frameLevel` | `number` |  |

### GetRegions

**Versions:** all flavors `[FRETM]`

```lua
regions, ... = obj:GetRegions()
```

| Return | Type | Notes |
|---|---|---|
| `regions` | `SimpleRegion` | stride 1 |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Hierarchy']`

### GetResizeBounds

**Versions:** all flavors `[FRETM]`

```lua
minWidth, minHeight, maxWidth, maxHeight = obj:GetResizeBounds()
```

| Return | Type | Notes |
|---|---|---|
| `minWidth` | `uiUnit` |  |
| `minHeight` | `uiUnit` |  |
| `maxWidth` | `uiUnit` |  |
| `maxHeight` | `uiUnit` |  |

### GetRolesetNames

**Versions:** Forever, Retail `[FR---]`

```lua
rolesets = obj:GetRolesetNames()
```

> Returns the roleset tags assigned to this frame. Returns a list containing 'roleless' if none are assigned.

| Return | Type | Notes |
|---|---|---|
| `rolesets` | `string[]` |  |

### GetScale

**Versions:** all flavors `[FRETM]`

```lua
frameScale = obj:GetScale()
```

| Return | Type | Notes |
|---|---|---|
| `frameScale` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Scale']`

### GetWindow

**Versions:** all flavors `[FRETM]`

```lua
window = obj:GetWindow()
```

| Return | Type | Notes |
|---|---|---|
| `window` | `SimpleWindow` |  |

### HasAlphaGradient

**Versions:** all flavors `[FRETM]`

```lua
hasAlphaGradient = obj:HasAlphaGradient()
```

| Return | Type | Notes |
|---|---|---|
| `hasAlphaGradient` | `bool` |  |

### HasFixedFrameLevel

**Versions:** all flavors `[FRETM]`

```lua
isFixed = obj:HasFixedFrameLevel()
```

| Return | Type | Notes |
|---|---|---|
| `isFixed` | `bool` |  |

### HasFixedFrameStrata

**Versions:** all flavors `[FRETM]`

```lua
isFixed = obj:HasFixedFrameStrata()
```

| Return | Type | Notes |
|---|---|---|
| `isFixed` | `bool` |  |

### Hide

**Versions:** all flavors `[FRETM]`

```lua
obj:Hide()
```

Flags: `IsProtectedFunction`

### InterceptStartDrag

**Versions:** all flavors `[FRETM]`

```lua
success = obj:InterceptStartDrag(delegate)
```

| Argument | Type | Notes |
|---|---|---|
| `delegate` | `SimpleFrame` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsClampedToScreen

**Versions:** all flavors `[FRETM]`

```lua
clampedToScreen = obj:IsClampedToScreen()
```

| Return | Type | Notes |
|---|---|---|
| `clampedToScreen` | `bool` |  |

### IsDrawLayerEnabled

**Versions:** all flavors `[FRETM]`

```lua
isEnabled = obj:IsDrawLayerEnabled(layer)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### IsEventRegistered

**Versions:** all flavors `[FRETM]`

```lua
isRegistered, units, ... = obj:IsEventRegistered(eventName)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isRegistered` | `bool` |  |
| `units` | [`UnitTokenType?`](UnitShared.md#unittokentype) | stride 1 |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`

### IsFrameBuffer

**Versions:** all flavors `[FRETM]`

```lua
isFrameBuffer = obj:IsFrameBuffer()
```

| Return | Type | Notes |
|---|---|---|
| `isFrameBuffer` | `bool` |  |

### IsGamePadButtonEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = obj:IsGamePadButtonEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### IsGamePadStickEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = obj:IsGamePadStickEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### IsHighlightLocked

**Versions:** all flavors `[FRETM]`

```lua
locked = obj:IsHighlightLocked()
```

| Return | Type | Notes |
|---|---|---|
| `locked` | `bool` |  |

### IsIgnoringChildrenForBounds

**Versions:** all flavors `[FRETM]`

```lua
ignore = obj:IsIgnoringChildrenForBounds()
```

| Return | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

### IsIgnoringParentAlpha

**Versions:** all flavors `[FRETM]`

```lua
ignore = obj:IsIgnoringParentAlpha()
```

| Return | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

### IsIgnoringParentScale

**Versions:** all flavors `[FRETM]`

```lua
ignore = obj:IsIgnoringParentScale()
```

| Return | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

### IsKeyboardEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = obj:IsKeyboardEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### IsMovable

**Versions:** all flavors `[FRETM]`

```lua
isMovable = obj:IsMovable()
```

| Return | Type | Notes |
|---|---|---|
| `isMovable` | `bool` |  |

### IsObjectLoaded

**Versions:** all flavors `[FRETM]`

```lua
isLoaded = obj:IsObjectLoaded()
```

| Return | Type | Notes |
|---|---|---|
| `isLoaded` | `bool` |  |

### IsResizable

**Versions:** all flavors `[FRETM]`

```lua
resizable = obj:IsResizable()
```

| Return | Type | Notes |
|---|---|---|
| `resizable` | `bool` |  |

### IsRolesetFiltered

**Versions:** Forever, Retail `[FR---]`

```lua
isRolesetFiltered = obj:IsRolesetFiltered()
```

> Returns whether this frame is hidden because of its rolesets being filtered.

| Return | Type | Notes |
|---|---|---|
| `isRolesetFiltered` | `bool` |  |

### IsShown

**Versions:** all flavors `[FRETM]`

```lua
isShown = obj:IsShown()
```

| Return | Type | Notes |
|---|---|---|
| `isShown` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Shown']`

### IsToplevel

**Versions:** all flavors `[FRETM]`

```lua
isTopLevel = obj:IsToplevel()
```

| Return | Type | Notes |
|---|---|---|
| `isTopLevel` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Toplevel']`

### IsUserPlaced

**Versions:** all flavors `[FRETM]`

```lua
isUserPlaced = obj:IsUserPlaced()
```

| Return | Type | Notes |
|---|---|---|
| `isUserPlaced` | `bool` |  |

### IsUsingParentLevel

**Versions:** all flavors `[FRETM]`

```lua
usingParentLevel = obj:IsUsingParentLevel()
```

| Return | Type | Notes |
|---|---|---|
| `usingParentLevel` | `bool` |  |

### IsVisible

**Versions:** all flavors `[FRETM]`

```lua
isVisible = obj:IsVisible()
```

| Return | Type | Notes |
|---|---|---|
| `isVisible` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Shown']`

### LockHighlight

**Versions:** all flavors `[FRETM]`

```lua
obj:LockHighlight()
```

### Lower

**Versions:** all flavors `[FRETM]`

```lua
obj:Lower()
```

Flags: `IsProtectedFunction`

### Raise

**Versions:** all flavors `[FRETM]`

```lua
obj:Raise()
```

Flags: `IsProtectedFunction`

### RegisterAllEvents

**Versions:** all flavors `[FRETM]`

```lua
obj:RegisterAllEvents()
```

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`, `AddsForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`

### RegisterEvent

**Versions:** all flavors `[FRETM]`

```lua
registered = obj:RegisterEvent(eventName)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `registered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`, `AddsForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`

### RegisterEventCallback

**Versions:** all flavors `[FRETM]`

```lua
registered = obj:RegisterEventCallback(eventName, cb)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `cb` | [`FrameEventCallbackType`](#frameeventcallbacktype) |  |

| Return | Type | Notes |
|---|---|---|
| `registered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`, `AddsForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`

### RegisterForDrag

**Versions:** all flavors `[FRETM]`

```lua
obj:RegisterForDrag(buttons)
```

| Argument | Type | Notes |
|---|---|---|
| `buttons` | `MouseButton` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

### RegisterUnitEvent

**Versions:** all flavors `[FRETM]`

```lua
registered = obj:RegisterUnitEvent(eventName, units)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `units` | [`UnitTokenType`](UnitShared.md#unittokentype) | stride 1 |

| Return | Type | Notes |
|---|---|---|
| `registered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`, `AddsForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`

### RegisterUnitEventCallback

**Versions:** all flavors `[FRETM]`

```lua
registered = obj:RegisterUnitEventCallback(eventName, cb, units)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `cb` | [`FrameEventCallbackType`](#frameeventcallbacktype) |  |
| `units` | [`UnitTokenType`](UnitShared.md#unittokentype) | stride 1 |

| Return | Type | Notes |
|---|---|---|
| `registered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`, `AddsForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`

### RemoveRoleset

**Versions:** Forever, Retail `[FR---]`

```lua
obj:RemoveRoleset(roleset)
```

> Removes a roleset tag from this frame.

| Argument | Type | Notes |
|---|---|---|
| `roleset` | `string` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### ResizeToBoundsRect

**Versions:** Forever, Retail `[FR---]`

```lua
obj:ResizeToBoundsRect()
```

Flags: `IsProtectedFunction`

### RotateTextures

**Versions:** all flavors `[FRETM]`

```lua
obj:RotateTextures(radians, x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `radians` | `number` |  |
| `x` | `number` | default `0.5` |
| `y` | `number` | default `0.5` |

Flags: `SecretArguments=AllowedWhenUntainted`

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

### SetAlphaGradient

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAlphaGradient(index, gradient)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |
| `gradient` | `vector2 (Vector2DMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAttribute

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAttribute(attributeName, value)
```

| Argument | Type | Notes |
|---|---|---|
| `attributeName` | `cstring` |  |
| `value` | `cstring` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Attributes']`, `SecretArguments=AllowedWhenUntainted`

### SetAttributeNoHandler

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAttributeNoHandler(attributeName, value)
```

| Argument | Type | Notes |
|---|---|---|
| `attributeName` | `cstring` |  |
| `value` | `cstring` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Attributes']`, `SecretArguments=AllowedWhenUntainted`

### SetClampRectInsets

**Versions:** all flavors `[FRETM]`

```lua
obj:SetClampRectInsets(left, right, top, bottom)
```

| Argument | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### SetClampedToScreen

**Versions:** all flavors `[FRETM]`

```lua
obj:SetClampedToScreen(clampedToScreen)
```

| Argument | Type | Notes |
|---|---|---|
| `clampedToScreen` | `bool` |  |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### SetClipsChildren

**Versions:** all flavors `[FRETM]`

```lua
obj:SetClipsChildren(clipsChildren)
```

| Argument | Type | Notes |
|---|---|---|
| `clipsChildren` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetDontSavePosition

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDontSavePosition(dontSave)
```

| Argument | Type | Notes |
|---|---|---|
| `dontSave` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetDrawLayerEnabled

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDrawLayerEnabled(layer, isEnabled)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |
| `isEnabled` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFixedFrameLevel

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFixedFrameLevel(isFixed)
```

| Argument | Type | Notes |
|---|---|---|
| `isFixed` | `bool` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### SetFixedFrameStrata

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFixedFrameStrata(isFixed)
```

| Argument | Type | Notes |
|---|---|---|
| `isFixed` | `bool` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### SetFlattensRenderLayers

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFlattensRenderLayers(flatten)
```

| Argument | Type | Notes |
|---|---|---|
| `flatten` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFrameLevel

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFrameLevel(frameLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `frameLevel` | `number` |  |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.FrameLevel']`, `SecretArguments=AllowedWhenUntainted`

### SetFrameStrata

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFrameStrata(strata)
```

| Argument | Type | Notes |
|---|---|---|
| `strata` | `FrameStrata` |  |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.FrameStrata']`, `SecretArguments=AllowedWhenUntainted`

### SetHighlightLocked

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHighlightLocked(locked)
```

| Argument | Type | Notes |
|---|---|---|
| `locked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetHitRectInsets

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHitRectInsets(left, right, top, bottom)
```

| Argument | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### SetHyperlinkPropagateToParent

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHyperlinkPropagateToParent(canPropagate)
```

> Enables or disables propagating hyperlink events (ex. OnHyperlinkEnter, OnHyperlinkLeave, OnHyperlinkClick) to this frame's parent.

| Argument | Type | Notes |
|---|---|---|
| `canPropagate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.UntrustedScriptExecution'}]`

### SetHyperlinksEnabled

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHyperlinksEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `False` |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### SetID

**Versions:** all flavors `[FRETM]`

```lua
obj:SetID(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.ID']`, `SecretArguments=AllowedWhenTainted`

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

### SetIgnoringChildrenForBounds

**Versions:** all flavors `[FRETM]`

```lua
obj:SetIgnoringChildrenForBounds(ignore)
```

| Argument | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetIsFrameBuffer

**Versions:** all flavors `[FRETM]`

```lua
obj:SetIsFrameBuffer(isFrameBuffer)
```

| Argument | Type | Notes |
|---|---|---|
| `isFrameBuffer` | `bool` |  |

Flags: `SecretArguments=NotAllowed`

### SetMovable

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMovable(movable)
```

| Argument | Type | Notes |
|---|---|---|
| `movable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetOnUpdateMode

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetOnUpdateMode(onUpdateMode)
```

> Changes when OnUpdate scripts are executed for this object.

| Argument | Type | Notes |
|---|---|---|
| `onUpdateMode` | [`OnUpdateMode`](SimpleFrameScriptObjectConstants.md#onupdatemode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPropagateKeyboardInput

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPropagateKeyboardInput(propagate)
```

| Argument | Type | Notes |
|---|---|---|
| `propagate` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### SetResizable

**Versions:** all flavors `[FRETM]`

```lua
obj:SetResizable(resizable)
```

| Argument | Type | Notes |
|---|---|---|
| `resizable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetResizeBounds

**Versions:** all flavors `[FRETM]`

```lua
obj:SetResizeBounds(minWidth, minHeight, maxWidth?, maxHeight?)
```

| Argument | Type | Notes |
|---|---|---|
| `minWidth` | `uiUnit` |  |
| `minHeight` | `uiUnit` |  |
| `maxWidth` | `uiUnit?` |  |
| `maxHeight` | `uiUnit?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRolesets

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetRolesets(rolesetsString?)
```

> Sets the roleset tags for this frame, used by the UI mode system to gate visibility. Supports comma-separated names to assign multiple rolesets. Pass nil to clear.

| Argument | Type | Notes |
|---|---|---|
| `rolesetsString` | `cstring?` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### SetScale

**Versions:** all flavors `[FRETM]`

```lua
obj:SetScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.Scale']`, `SecretArguments=AllowedWhenUntainted`

### SetShown

**Versions:** all flavors `[FRETM]`

```lua
obj:SetShown(shown)
```

| Argument | Type | Notes |
|---|---|---|
| `shown` | `bool` | default `False` |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.Shown']`, `SecretArguments=AllowedWhenUntainted`

### SetToplevel

**Versions:** all flavors `[FRETM]`

```lua
obj:SetToplevel(topLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `topLevel` | `bool` |  |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.Toplevel']`, `SecretArguments=AllowedWhenUntainted`

### SetUserPlaced

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUserPlaced(userPlaced)
```

| Argument | Type | Notes |
|---|---|---|
| `userPlaced` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUsingParentLevel

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUsingParentLevel(usingParentLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `usingParentLevel` | `bool` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### SetWindow

**Versions:** all flavors `[FRETM]`

```lua
obj:SetWindow(window?)
```

| Argument | Type | Notes |
|---|---|---|
| `window` | `SimpleWindow?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### Show

**Versions:** all flavors `[FRETM]`

```lua
obj:Show()
```

Flags: `IsProtectedFunction`

### StartMoving

**Versions:** all flavors `[FRETM]`

```lua
obj:StartMoving(alwaysStartFromMouse)
```

| Argument | Type | Notes |
|---|---|---|
| `alwaysStartFromMouse` | `bool` | default `False` |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### StartSizing

**Versions:** all flavors `[FRETM]`

```lua
obj:StartSizing(resizePoint?, alwaysStartFromMouse)
```

| Argument | Type | Notes |
|---|---|---|
| `resizePoint` | `FramePoint?` |  |
| `alwaysStartFromMouse` | `bool` | default `False` |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### StopMovingOrSizing

**Versions:** all flavors `[FRETM]`

```lua
obj:StopMovingOrSizing()
```

Flags: `IsProtectedFunction`

### UnlockHighlight

**Versions:** all flavors `[FRETM]`

```lua
obj:UnlockHighlight()
```

### UnregisterAllEvents

**Versions:** all flavors `[FRETM]`

```lua
obj:UnregisterAllEvents()
```

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`, `AddsForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`

### UnregisterEvent

**Versions:** all flavors `[FRETM]`

```lua
registered = obj:UnregisterEvent(eventName)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `registered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`, `AddsForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.EventRegistrations'}]`

## Types (enums, structures, constants)

### CreateRegionParams

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |
| `drawLayer` | `DrawLayer?` |  |
| `templateName` | `cstring?` |  |
| `subLevel` | `number?` |  |

### FrameEventCallbackType

*CallbackType* · **Versions:** all flavors `[FRETM]`

```lua
function()
```
