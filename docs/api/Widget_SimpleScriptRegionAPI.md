# SimpleScriptRegionAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleScriptRegionAPI
- **Source file(s):** `SimpleScriptRegionAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CanChangeProtectedState](#objcanchangeprotectedstate) | ✓ | ✓ | ✓ | ✓ |
| [CanPropagateMouseClicks](#objcanpropagatemouseclicks) | ✓ | ✓ | ✓ | ✓ |
| [CanPropagateMouseMotion](#objcanpropagatemousemotion) | ✓ | ✓ | ✓ | ✓ |
| [ClearScripts](#objclearscripts) | ✓ | ✓ | ✓ | ✓ |
| [CollapsesLayout](#objcollapseslayout) | ✓ | ✓ | ✓ | ✓ |
| [EnableMouse](#objenablemouse) | ✓ | ✓ | ✓ | ✓ |
| [EnableMouseMotion](#objenablemousemotion) | ✓ | ✓ | ✓ | ✓ |
| [EnableMouseWheel](#objenablemousewheel) | ✓ | ✓ | ✓ | ✓ |
| [GetBottom](#objgetbottom) | ✓ | ✓ | ✓ | ✓ |
| [GetCenter](#objgetcenter) | ✓ | ✓ | ✓ | ✓ |
| [GetHeight](#objgetheight) | ✓ | ✓ | ✓ | ✓ |
| [GetLeft](#objgetleft) | ✓ | ✓ | ✓ | ✓ |
| [GetRect](#objgetrect) | ✓ | ✓ | ✓ | ✓ |
| [GetRight](#objgetright) | ✓ | ✓ | ✓ | ✓ |
| [GetRoundLayoutToNearestPixel](#objgetroundlayouttonearestpixel) | ✓ | · | · | · |
| [GetScaledRect](#objgetscaledrect) | ✓ | ✓ | ✓ | ✓ |
| [GetScript](#objgetscript) | ✓ | ✓ | ✓ | ✓ |
| [GetSize](#objgetsize) | ✓ | ✓ | ✓ | ✓ |
| [GetSourceLocation](#objgetsourcelocation) | ✓ | ✓ | ✓ | ✓ |
| [GetTop](#objgettop) | ✓ | ✓ | ✓ | ✓ |
| [GetWidth](#objgetwidth) | ✓ | ✓ | ✓ | ✓ |
| [HasScript](#objhasscript) | ✓ | ✓ | ✓ | ✓ |
| [Hide](#objhide) | ✓ | ✓ | ✓ | ✓ |
| [HookScript](#objhookscript) | ✓ | ✓ | ✓ | ✓ |
| [Intersects](#objintersects) | ✓ | ✓ | ✓ | ✓ |
| [IsAnchoringRestricted](#objisanchoringrestricted) | ✓ | ✓ | ✓ | ✓ |
| [IsAnchoringSecret](#objisanchoringsecret) | ✓ | ✓ | ✓ | ✓ |
| [IsCollapsed](#objiscollapsed) | ✓ | ✓ | ✓ | ✓ |
| [IsDragging](#objisdragging) | ✓ | ✓ | ✓ | ✓ |
| [IsMouseClickEnabled](#objismouseclickenabled) | ✓ | ✓ | ✓ | ✓ |
| [IsMouseEnabled](#objismouseenabled) | ✓ | ✓ | ✓ | ✓ |
| [IsMouseMotionEnabled](#objismousemotionenabled) | ✓ | ✓ | ✓ | ✓ |
| [IsMouseMotionFocus](#objismousemotionfocus) | ✓ | ✓ | ✓ | ✓ |
| [IsMouseOver](#objismouseover) | ✓ | ✓ | ✓ | ✓ |
| [IsMouseWheelEnabled](#objismousewheelenabled) | ✓ | ✓ | ✓ | ✓ |
| [IsProtected](#objisprotected) | ✓ | ✓ | ✓ | ✓ |
| [IsRectValid](#objisrectvalid) | ✓ | ✓ | ✓ | ✓ |
| [IsShown](#objisshown) | ✓ | ✓ | ✓ | ✓ |
| [IsVisible](#objisvisible) | ✓ | ✓ | ✓ | ✓ |
| [SetCollapsesLayout](#objsetcollapseslayout) | ✓ | ✓ | ✓ | ✓ |
| [SetMouseClickEnabled](#objsetmouseclickenabled) | ✓ | ✓ | ✓ | ✓ |
| [SetMouseMotionEnabled](#objsetmousemotionenabled) | ✓ | ✓ | ✓ | ✓ |
| [SetParent](#objsetparent) | ✓ | ✓ | ✓ | ✓ |
| [SetPassThroughButtons](#objsetpassthroughbuttons) | ✓ | ✓ | ✓ | ✓ |
| [SetPropagateMouseClicks](#objsetpropagatemouseclicks) | ✓ | ✓ | ✓ | ✓ |
| [SetPropagateMouseMotion](#objsetpropagatemousemotion) | ✓ | ✓ | ✓ | ✓ |
| [SetRoundLayoutToNearestPixel](#objsetroundlayouttonearestpixel) | ✓ | · | · | · |
| [SetScript](#objsetscript) | ✓ | ✓ | ✓ | ✓ |
| [SetShown](#objsetshown) | ✓ | ✓ | ✓ | ✓ |
| [ShouldButtonPassThrough](#objshouldbuttonpassthrough) | ✓ | ✓ | ✓ | ✓ |
| [Show](#objshow) | ✓ | ✓ | ✓ | ✓ |

### CanChangeProtectedState

**Versions:** all flavors `[RETM]`

```lua
canChange = obj:CanChangeProtectedState()
```

| Return | Type | Notes |
|---|---|---|
| `canChange` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecurity']`

### CanPropagateMouseClicks

**Versions:** all flavors `[RETM]`

```lua
canPropagate = obj:CanPropagateMouseClicks()
```

| Return | Type | Notes |
|---|---|---|
| `canPropagate` | `bool` |  |

### CanPropagateMouseMotion

**Versions:** all flavors `[RETM]`

```lua
canPropagate = obj:CanPropagateMouseMotion()
```

| Return | Type | Notes |
|---|---|---|
| `canPropagate` | `bool` |  |

### ClearScripts

**Versions:** all flavors `[RETM]`

```lua
obj:ClearScripts()
```

> Remove all script handlers set through Scripts in XML or SetScript in Lua

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptBindings'}]`

### CollapsesLayout

**Versions:** all flavors `[RETM]`

```lua
collapsesLayout = obj:CollapsesLayout()
```

| Return | Type | Notes |
|---|---|---|
| `collapsesLayout` | `bool` |  |

### EnableMouse

**Versions:** all flavors `[RETM]`

```lua
obj:EnableMouse(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `False` |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### EnableMouseMotion

**Versions:** all flavors `[RETM]`

```lua
obj:EnableMouseMotion(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `False` |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### EnableMouseWheel

**Versions:** all flavors `[RETM]`

```lua
obj:EnableMouseWheel(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `False` |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### GetBottom

**Versions:** all flavors `[RETM]`

```lua
bottom = obj:GetBottom()
```

| Return | Type | Notes |
|---|---|---|
| `bottom` | `uiUnit` |  |

Flags: `MayReturnNothing`, `SecretWhenAnchoringSecret`

### GetCenter

**Versions:** all flavors `[RETM]`

```lua
x, y = obj:GetCenter()
```

| Return | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

Flags: `MayReturnNothing`, `SecretWhenAnchoringSecret`

### GetHeight

**Versions:** all flavors `[RETM]`

```lua
height = obj:GetHeight(ignoreRect)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreRect` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetLeft

**Versions:** all flavors `[RETM]`

```lua
left = obj:GetLeft()
```

| Return | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |

Flags: `MayReturnNothing`, `SecretWhenAnchoringSecret`

### GetRect

**Versions:** all flavors `[RETM]`

```lua
left, bottom, width, height = obj:GetRect()
```

| Return | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |
| `width` | `uiUnit` |  |
| `height` | `uiUnit` |  |

Flags: `MayReturnNothing`, `SecretWhenAnchoringSecret`

### GetRight

**Versions:** all flavors `[RETM]`

```lua
right = obj:GetRight()
```

| Return | Type | Notes |
|---|---|---|
| `right` | `uiUnit` |  |

Flags: `MayReturnNothing`, `SecretWhenAnchoringSecret`

### GetRoundLayoutToNearestPixel

**Versions:** Retail `[R---]`

```lua
enabled = obj:GetRoundLayoutToNearestPixel()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### GetScaledRect

**Versions:** all flavors `[RETM]`

```lua
left, bottom, width, height = obj:GetScaledRect()
```

| Return | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |
| `width` | `uiUnit` |  |
| `height` | `uiUnit` |  |

Flags: `MayReturnNothing`, `SecretWhenAnchoringSecret`

### GetScript

**Versions:** all flavors `[RETM]`

**Signature in Retail:**

```lua
script = obj:GetScript(scriptTypeName, bindingType)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `bindingType` | [`ScriptBindingType`](SimpleFrameScriptObjectConstants.md#scriptbindingtype) | default `Extrinsic` |

| Return | Type | Notes |
|---|---|---|
| `script` | `LuaFunctionReference` |  |

Flags: `RequiresSupportedScript`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptBindings'}]`

**Signature in Era, TBC, MoP:**

```lua
script = obj:GetScript(scriptTypeName, bindingType?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `cstring` |  |
| `bindingType` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `script` | `luaFunction` |  |

### GetSize

**Versions:** all flavors `[RETM]`

```lua
width, height = obj:GetSize(ignoreRect)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreRect` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |
| `height` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetSourceLocation

**Versions:** all flavors `[RETM]`

```lua
location = obj:GetSourceLocation()
```

| Return | Type | Notes |
|---|---|---|
| `location` | `string` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectDebug']`

### GetTop

**Versions:** all flavors `[RETM]`

```lua
top = obj:GetTop()
```

| Return | Type | Notes |
|---|---|---|
| `top` | `uiUnit` |  |

Flags: `MayReturnNothing`, `SecretWhenAnchoringSecret`

### GetWidth

**Versions:** all flavors `[RETM]`

```lua
width = obj:GetWidth(ignoreRect)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreRect` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### HasScript

**Versions:** all flavors `[RETM]`

```lua
hasScript = obj:HasScript(scriptName)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `hasScript` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectType']`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### Hide

**Versions:** all flavors `[RETM]`

```lua
obj:Hide()
```

### HookScript

**Versions:** all flavors `[RETM]`

**Signature in Retail:**

```lua
success = obj:HookScript(scriptTypeName, script, bindingType)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `script` | `LuaFunctionReference` |  |
| `bindingType` | [`ScriptBindingType`](SimpleFrameScriptObjectConstants.md#scriptbindingtype) | default `Extrinsic` |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresAssignableScript`, `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptBindings'}]`

**Signature in Era, TBC, MoP:**

```lua
obj:HookScript(scriptTypeName, script, bindingType?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `cstring` |  |
| `script` | `luaFunction` |  |
| `bindingType` | `number?` |  |

### Intersects

**Versions:** all flavors `[RETM]`

```lua
intersects = obj:Intersects(region)
```

| Argument | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion` |  |

| Return | Type | Notes |
|---|---|---|
| `intersects` | `bool` |  |

Flags: `SecretWhenAnchoringSecret`, `SecretArguments=AllowedWhenUntainted`

### IsAnchoringRestricted

**Versions:** all flavors `[RETM]`

```lua
isRestricted = obj:IsAnchoringRestricted()
```

| Return | Type | Notes |
|---|---|---|
| `isRestricted` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecurity']`

### IsAnchoringSecret

**Versions:** all flavors `[RETM]`

```lua
isSecret = obj:IsAnchoringSecret()
```

| Return | Type | Notes |
|---|---|---|
| `isSecret` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecrets']`

### IsCollapsed

**Versions:** all flavors `[RETM]`

```lua
isCollapsed = obj:IsCollapsed()
```

| Return | Type | Notes |
|---|---|---|
| `isCollapsed` | `bool` |  |

### IsDragging

**Versions:** all flavors `[RETM]`

```lua
isDragging = obj:IsDragging()
```

| Return | Type | Notes |
|---|---|---|
| `isDragging` | `bool` |  |

### IsMouseClickEnabled

**Versions:** all flavors `[RETM]`

```lua
enabled = obj:IsMouseClickEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### IsMouseEnabled

**Versions:** all flavors `[RETM]`

```lua
enabled = obj:IsMouseEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### IsMouseMotionEnabled

**Versions:** all flavors `[RETM]`

```lua
enabled = obj:IsMouseMotionEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### IsMouseMotionFocus

**Versions:** all flavors `[RETM]`

```lua
isMouseMotionFocus = obj:IsMouseMotionFocus()
```

| Return | Type | Notes |
|---|---|---|
| `isMouseMotionFocus` | `bool` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryFocus'}]`

### IsMouseOver

**Versions:** all flavors `[RETM]`

```lua
isMouseOver = obj:IsMouseOver(offsetTop, offsetBottom, offsetLeft, offsetRight)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetTop` | `uiUnit` | default `0` |
| `offsetBottom` | `uiUnit` | default `0` |
| `offsetLeft` | `uiUnit` | default `0` |
| `offsetRight` | `uiUnit` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `isMouseOver` | `bool` |  |

Flags: `SecretWhenAnchoringSecret`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### IsMouseWheelEnabled

**Versions:** all flavors `[RETM]`

```lua
enabled = obj:IsMouseWheelEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### IsProtected

**Versions:** all flavors `[RETM]`

```lua
isProtected, isProtectedExplicitly = obj:IsProtected()
```

| Return | Type | Notes |
|---|---|---|
| `isProtected` | `bool` |  |
| `isProtectedExplicitly` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecurity']`

### IsRectValid

**Versions:** all flavors `[RETM]`

```lua
isValid = obj:IsRectValid()
```

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

### IsShown

**Versions:** all flavors `[RETM]`

```lua
isShown = obj:IsShown()
```

| Return | Type | Notes |
|---|---|---|
| `isShown` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Shown']`

### IsVisible

**Versions:** all flavors `[RETM]`

```lua
isVisible = obj:IsVisible()
```

| Return | Type | Notes |
|---|---|---|
| `isVisible` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Shown']`

### SetCollapsesLayout

**Versions:** all flavors `[RETM]`

```lua
obj:SetCollapsesLayout(collapsesLayout)
```

| Argument | Type | Notes |
|---|---|---|
| `collapsesLayout` | `bool` |  |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### SetMouseClickEnabled

**Versions:** all flavors `[RETM]`

```lua
obj:SetMouseClickEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `False` |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### SetMouseMotionEnabled

**Versions:** all flavors `[RETM]`

```lua
obj:SetMouseMotionEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `False` |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### SetParent

**Versions:** all flavors `[RETM]`

```lua
obj:SetParent(parent?)
```

| Argument | Type | Notes |
|---|---|---|
| `parent` | `SimpleFrame?` |  |

Flags: `IsProtectedFunction`, `CheckAllowChangeParent`, `SecretArguments=NotAllowed`

### SetPassThroughButtons

**Versions:** all flavors `[RETM]`

```lua
obj:SetPassThroughButtons(buttons)
```

| Argument | Type | Notes |
|---|---|---|
| `buttons` | `MouseButton` | stride 1 |

Flags: `IsProtectedFunction`, `HasRestrictions`, `SecretArguments=NotAllowed`

### SetPropagateMouseClicks

**Versions:** all flavors `[RETM]`

```lua
obj:SetPropagateMouseClicks(propagate)
```

| Argument | Type | Notes |
|---|---|---|
| `propagate` | `bool` |  |

Flags: `IsProtectedFunction`, `HasRestrictions`, `SecretArguments=NotAllowed`

### SetPropagateMouseMotion

**Versions:** all flavors `[RETM]`

```lua
obj:SetPropagateMouseMotion(propagate)
```

| Argument | Type | Notes |
|---|---|---|
| `propagate` | `bool` |  |

Flags: `IsProtectedFunction`, `HasRestrictions`, `SecretArguments=NotAllowed`

### SetRoundLayoutToNearestPixel

**Versions:** Retail `[R---]`

```lua
obj:SetRoundLayoutToNearestPixel(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `IsProtectedFunction`, `SecretArguments=NotAllowed`

### SetScript

**Versions:** all flavors `[RETM]`

**Signature in Retail:**

```lua
obj:SetScript(scriptTypeName, script?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `script` | `LuaFunctionReference?` |  |

Flags: `RequiresAssignableScript`, `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptBindings'}]`

**Signature in Era, TBC, MoP:**

```lua
obj:SetScript(scriptTypeName, script?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `cstring` |  |
| `script` | `luaFunction?` |  |

### SetShown

**Versions:** all flavors `[RETM]`

```lua
obj:SetShown(show)
```

| Argument | Type | Notes |
|---|---|---|
| `show` | `bool` | default `False` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Shown']`, `SecretArguments=AllowedWhenUntainted`

### ShouldButtonPassThrough

**Versions:** all flavors `[RETM]`

```lua
shouldPassThrough = obj:ShouldButtonPassThrough(button)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `MouseButton` |  |

| Return | Type | Notes |
|---|---|---|
| `shouldPassThrough` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### Show

**Versions:** all flavors `[RETM]`

```lua
obj:Show()
```
