# Frame

- **Present in:** all flavors
- **Inherits:** [ScriptRegion](ScriptRegion.md)

| Method | Forever | Retail | Era | TBC | MoP | Signature |
|---|---|---|---|---|---|---|
| `AbortDrag` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:AbortDrag()`](../api/Widget_SimpleFrameAPI.md#abortdrag) |
| `AddRoleset` | ✓ | ✓ | · | · | · | [`Frame:AddRoleset(roleset)`](../api/Widget_SimpleFrameAPI.md#addroleset) |
| `CanChangeAttribute` | ✓ | ✓ | ✓ | ✓ | ✓ | [`canChangeAttributes = Frame:CanChangeAttribute()`](../api/Widget_SimpleFrameAPI.md#canchangeattribute) |
| `ClearAlphaGradient` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:ClearAlphaGradient()`](../api/Widget_SimpleFontStringAPI.md#clearalphagradient) |
| `ClearAttribute` | ✓ | ✓ | ✓ | ✓ | ✓ | [`cleared = Frame:ClearAttribute(attributeName)`](../api/Widget_SimpleFrameAPI.md#clearattribute) |
| `ClearAttributes` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:ClearAttributes()`](../api/Widget_SimpleFrameAPI.md#clearattributes) |
| `CreateFontString` | ✓ | ✓ | ✓ | ✓ | ✓ | [`line = Frame:CreateFontString(name?, drawLayer?, templateName?)`](../api/Widget_SimpleFrameAPI.md#createfontstring) |
| `CreateLine` | ✓ | ✓ | ✓ | ✓ | ✓ | [`line = Frame:CreateLine(name?, drawLayer?, templateName?, subLevel?)`](../api/Widget_SimpleFrameAPI.md#createline) |
| `CreateMaskTexture` | ✓ | ✓ | ✓ | ✓ | ✓ | [`maskTexture = Frame:CreateMaskTexture(name?, drawLayer?, templateName?, subLevel?)`](../api/Widget_SimpleFrameAPI.md#createmasktexture) |
| `CreateTexture` | ✓ | ✓ | ✓ | ✓ | ✓ | [`texture = Frame:CreateTexture(name?, drawLayer?, templateName?, subLevel?)`](../api/Widget_SimpleFrameAPI.md#createtexture) |
| `CreateVectorGraphics` | ✓ | ✓ | · | · | · | [`vectorGraphics = Frame:CreateVectorGraphics(name?, drawLayer?, templateName?, subLevel?)`](../api/Widget_SimpleFrameAPI.md#createvectorgraphics) |
| `DesaturateHierarchy` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:DesaturateHierarchy(desaturation, excludeRoot)`](../api/Widget_SimpleFrameAPI.md#desaturatehierarchy) |
| `DisableDrawLayer` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:DisableDrawLayer(layer)`](../api/Widget_SimpleFrameAPI.md#disabledrawlayer) |
| `DoesClipChildren` | ✓ | ✓ | ✓ | ✓ | ✓ | [`clipsChildren = Frame:DoesClipChildren()`](../api/Widget_SimpleFrameAPI.md#doesclipchildren) |
| `DoesHyperlinkPropagateToParent` | ✓ | ✓ | ✓ | ✓ | ✓ | [`canPropagate = Frame:DoesHyperlinkPropagateToParent()`](../api/Widget_SimpleFrameAPI.md#doeshyperlinkpropagatetoparent) |
| `EnableDrawLayer` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:EnableDrawLayer(layer)`](../api/Widget_SimpleFrameAPI.md#enabledrawlayer) |
| `EnableGamePadButton` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:EnableGamePadButton(enable)`](../api/Widget_SimpleFrameAPI.md#enablegamepadbutton) |
| `EnableGamePadStick` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:EnableGamePadStick(enable)`](../api/Widget_SimpleFrameAPI.md#enablegamepadstick) |
| `EnableKeyboard` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:EnableKeyboard(enable)`](../api/Widget_SimpleFrameAPI.md#enablekeyboard) |
| `ExecuteAttribute` | ✓ | ✓ | ✓ | ✓ | ✓ | [`success, returns, ... = Frame:ExecuteAttribute(attributeName, arguments?)`](../api/Widget_SimpleFrameAPI.md#executeattribute) |
| `GetAttribute` | ✓ | ✓ | ✓ | ✓ | ✓ | [`value = Frame:GetAttribute(attributeName)`](../api/Widget_SimpleFrameAPI.md#getattribute) |
| `GetBoundsRect` | ✓ | ✓ | ✓ | ✓ | ✓ | [`left, bottom, width, height = Frame:GetBoundsRect()`](../api/Widget_SimpleFrameAPI.md#getboundsrect) |
| `GetChildren` | ✓ | ✓ | ✓ | ✓ | ✓ | [`children, ... = Frame:GetChildren()`](../api/Widget_SimpleFrameAPI.md#getchildren) |
| `GetClampRectInsets` | ✓ | ✓ | ✓ | ✓ | ✓ | [`left, right, top, bottom = Frame:GetClampRectInsets()`](../api/Widget_SimpleFrameAPI.md#getclamprectinsets) |
| `GetDontSavePosition` | ✓ | ✓ | ✓ | ✓ | ✓ | [`dontSave = Frame:GetDontSavePosition()`](../api/Widget_SimpleFrameAPI.md#getdontsaveposition) |
| `GetEffectiveAlpha` | ✓ | ✓ | ✓ | ✓ | ✓ | [`effectiveAlpha = Frame:GetEffectiveAlpha()`](../api/Widget_SimpleFrameAPI.md#geteffectivealpha) |
| `GetEffectivelyFlattensRenderLayers` | ✓ | ✓ | ✓ | ✓ | ✓ | [`flatten = Frame:GetEffectivelyFlattensRenderLayers()`](../api/Widget_SimpleFrameAPI.md#geteffectivelyflattensrenderlayers) |
| `GetFlattensRenderLayers` | ✓ | ✓ | ✓ | ✓ | ✓ | [`flatten = Frame:GetFlattensRenderLayers()`](../api/Widget_SimpleFrameAPI.md#getflattensrenderlayers) |
| `GetFrameLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | [`frameLevel = Frame:GetFrameLevel()`](../api/Widget_SimpleFrameAPI.md#getframelevel) |
| `GetFrameStrata` | ✓ | ✓ | ✓ | ✓ | ✓ | [`strata = Frame:GetFrameStrata()`](../api/Widget_SimpleFrameAPI.md#getframestrata) |
| `GetHighestFrameLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | [`frameLevel = Frame:GetHighestFrameLevel(iterateAllChildren)`](../api/Widget_SimpleFrameAPI.md#gethighestframelevel) |
| `GetHitRectInsets` | ✓ | ✓ | ✓ | ✓ | ✓ | [`left, right, top, bottom = Frame:GetHitRectInsets()`](../api/Widget_SimpleFrameAPI.md#gethitrectinsets) |
| `GetHyperlinksEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | [`enabled = Frame:GetHyperlinksEnabled()`](../api/Widget_SimpleFrameAPI.md#gethyperlinksenabled) |
| `GetID` | ✓ | ✓ | ✓ | ✓ | ✓ | [`id = Frame:GetID()`](../api/Widget_SimpleFrameAPI.md#getid) |
| `GetNumChildren` | ✓ | ✓ | ✓ | ✓ | ✓ | [`numChildren = Frame:GetNumChildren()`](../api/Widget_SimpleFrameAPI.md#getnumchildren) |
| `GetNumRegions` | ✓ | ✓ | ✓ | ✓ | ✓ | [`numRegions = Frame:GetNumRegions()`](../api/Widget_SimpleFrameAPI.md#getnumregions) |
| `GetOnUpdateMode` | ✓ | ✓ | · | · | · | [`onUpdateMode = Frame:GetOnUpdateMode()`](../api/Widget_SimpleFrameAPI.md#getonupdatemode) |
| `GetPropagateKeyboardInput` | ✓ | ✓ | ✓ | ✓ | ✓ | [`propagate = Frame:GetPropagateKeyboardInput()`](../api/Widget_SimpleFrameAPI.md#getpropagatekeyboardinput) |
| `GetRaisedFrameLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | [`frameLevel = Frame:GetRaisedFrameLevel()`](../api/Widget_SimpleFrameAPI.md#getraisedframelevel) |
| `GetRegions` | ✓ | ✓ | ✓ | ✓ | ✓ | [`regions, ... = Frame:GetRegions()`](../api/Widget_SimpleFrameAPI.md#getregions) |
| `GetResizeBounds` | ✓ | ✓ | ✓ | ✓ | ✓ | [`minWidth, minHeight, maxWidth, maxHeight = Frame:GetResizeBounds()`](../api/Widget_SimpleFrameAPI.md#getresizebounds) |
| `GetRolesetNames` | ✓ | ✓ | · | · | · | [`rolesets = Frame:GetRolesetNames()`](../api/Widget_SimpleFrameAPI.md#getrolesetnames) |
| `GetWindow` | ✓ | ✓ | ✓ | ✓ | ✓ | [`window = Frame:GetWindow()`](../api/Widget_SimpleFrameAPI.md#getwindow) |
| `HasAlphaGradient` | ✓ | ✓ | ✓ | ✓ | ✓ | [`hasAlphaGradient = Frame:HasAlphaGradient()`](../api/Widget_SimpleFrameAPI.md#hasalphagradient) |
| `HasFixedFrameLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isFixed = Frame:HasFixedFrameLevel()`](../api/Widget_SimpleFrameAPI.md#hasfixedframelevel) |
| `HasFixedFrameStrata` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isFixed = Frame:HasFixedFrameStrata()`](../api/Widget_SimpleFrameAPI.md#hasfixedframestrata) |
| `InterceptStartDrag` | ✓ | ✓ | ✓ | ✓ | ✓ | [`success = Frame:InterceptStartDrag(delegate)`](../api/Widget_SimpleFrameAPI.md#interceptstartdrag) |
| `IsClampedToScreen` | ✓ | ✓ | ✓ | ✓ | ✓ | [`clampedToScreen = Frame:IsClampedToScreen()`](../api/Widget_SimpleFrameAPI.md#isclampedtoscreen) |
| `IsDrawLayerEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isEnabled = Frame:IsDrawLayerEnabled(layer)`](../api/Widget_SimpleFrameAPI.md#isdrawlayerenabled) |
| `IsEventRegistered` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isRegistered, units, ... = Frame:IsEventRegistered(eventName)`](../api/Widget_SimpleFrameAPI.md#iseventregistered) |
| `IsFrameBuffer` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isFrameBuffer = Frame:IsFrameBuffer()`](../api/Widget_SimpleFrameAPI.md#isframebuffer) |
| `IsGamePadButtonEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | [`enabled = Frame:IsGamePadButtonEnabled()`](../api/Widget_SimpleFrameAPI.md#isgamepadbuttonenabled) |
| `IsGamePadStickEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | [`enabled = Frame:IsGamePadStickEnabled()`](../api/Widget_SimpleFrameAPI.md#isgamepadstickenabled) |
| `IsHighlightLocked` | ✓ | ✓ | ✓ | ✓ | ✓ | [`locked = Frame:IsHighlightLocked()`](../api/Widget_SimpleFrameAPI.md#ishighlightlocked) |
| `IsIgnoringChildrenForBounds` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ignore = Frame:IsIgnoringChildrenForBounds()`](../api/Widget_SimpleFrameAPI.md#isignoringchildrenforbounds) |
| `IsKeyboardEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | [`enabled = Frame:IsKeyboardEnabled()`](../api/Widget_SimpleFrameAPI.md#iskeyboardenabled) |
| `IsMovable` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isMovable = Frame:IsMovable()`](../api/Widget_SimpleFrameAPI.md#ismovable) |
| `IsResizable` | ✓ | ✓ | ✓ | ✓ | ✓ | [`resizable = Frame:IsResizable()`](../api/Widget_SimpleFrameAPI.md#isresizable) |
| `IsRolesetFiltered` | ✓ | ✓ | · | · | · | [`isRolesetFiltered = Frame:IsRolesetFiltered()`](../api/Widget_SimpleFrameAPI.md#isrolesetfiltered) |
| `IsToplevel` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isTopLevel = Frame:IsToplevel()`](../api/Widget_SimpleFrameAPI.md#istoplevel) |
| `IsUserPlaced` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isUserPlaced = Frame:IsUserPlaced()`](../api/Widget_SimpleFrameAPI.md#isuserplaced) |
| `IsUsingParentLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | [`usingParentLevel = Frame:IsUsingParentLevel()`](../api/Widget_SimpleFrameAPI.md#isusingparentlevel) |
| `LockHighlight` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:LockHighlight()`](../api/Widget_SimpleFrameAPI.md#lockhighlight) |
| `Lower` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:Lower()`](../api/Widget_SimpleFrameAPI.md#lower) |
| `Raise` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:Raise()`](../api/Widget_SimpleFrameAPI.md#raise) |
| `RegisterAllEvents` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:RegisterAllEvents()`](../api/Widget_SimpleFrameAPI.md#registerallevents) |
| `RegisterEvent` | ✓ | ✓ | ✓ | ✓ | ✓ | [`registered = Frame:RegisterEvent(eventName)`](../api/Widget_SimpleFrameAPI.md#registerevent) |
| `RegisterEventCallback` | ✓ | ✓ | ✓ | ✓ | ✓ | [`registered = Frame:RegisterEventCallback(eventName, cb)`](../api/Widget_SimpleFrameAPI.md#registereventcallback) |
| `RegisterForDrag` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:RegisterForDrag(buttons)`](../api/Widget_SimpleFrameAPI.md#registerfordrag) |
| `RegisterUnitEvent` | ✓ | ✓ | ✓ | ✓ | ✓ | [`registered = Frame:RegisterUnitEvent(eventName, units)`](../api/Widget_SimpleFrameAPI.md#registerunitevent) |
| `RegisterUnitEventCallback` | ✓ | ✓ | ✓ | ✓ | ✓ | [`registered = Frame:RegisterUnitEventCallback(eventName, cb, units)`](../api/Widget_SimpleFrameAPI.md#registeruniteventcallback) |
| `RemoveRoleset` | ✓ | ✓ | · | · | · | [`Frame:RemoveRoleset(roleset)`](../api/Widget_SimpleFrameAPI.md#removeroleset) |
| `ResizeToBoundsRect` | ✓ | ✓ | · | · | · | [`Frame:ResizeToBoundsRect()`](../api/Widget_SimpleFrameAPI.md#resizetoboundsrect) |
| `RotateTextures` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:RotateTextures(radians, x, y)`](../api/Widget_SimpleFrameAPI.md#rotatetextures) |
| `SetAlphaGradient` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isWithinText = Frame:SetAlphaGradient(start, length)`](../api/Widget_SimpleFontStringAPI.md#setalphagradient) |
| `SetAttribute` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetAttribute(attributeName, value)`](../api/Widget_SimpleFrameAPI.md#setattribute) |
| `SetAttributeNoHandler` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetAttributeNoHandler(attributeName, value)`](../api/Widget_SimpleFrameAPI.md#setattributenohandler) |
| `SetClampRectInsets` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetClampRectInsets(left, right, top, bottom)`](../api/Widget_SimpleFrameAPI.md#setclamprectinsets) |
| `SetClampedToScreen` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetClampedToScreen(clampedToScreen)`](../api/Widget_SimpleFrameAPI.md#setclampedtoscreen) |
| `SetClipsChildren` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetClipsChildren(clipsChildren)`](../api/Widget_SimpleFrameAPI.md#setclipschildren) |
| `SetDontSavePosition` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetDontSavePosition(dontSave)`](../api/Widget_SimpleFrameAPI.md#setdontsaveposition) |
| `SetDrawLayerEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetDrawLayerEnabled(layer, isEnabled)`](../api/Widget_SimpleFrameAPI.md#setdrawlayerenabled) |
| `SetFixedFrameLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetFixedFrameLevel(isFixed)`](../api/Widget_SimpleFrameAPI.md#setfixedframelevel) |
| `SetFixedFrameStrata` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetFixedFrameStrata(isFixed)`](../api/Widget_SimpleFrameAPI.md#setfixedframestrata) |
| `SetFlattensRenderLayers` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetFlattensRenderLayers(flatten)`](../api/Widget_SimpleFrameAPI.md#setflattensrenderlayers) |
| `SetFrameLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetFrameLevel(frameLevel)`](../api/Widget_SimpleFrameAPI.md#setframelevel) |
| `SetFrameStrata` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetFrameStrata(strata)`](../api/Widget_SimpleFrameAPI.md#setframestrata) |
| `SetHighlightLocked` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetHighlightLocked(locked)`](../api/Widget_SimpleFrameAPI.md#sethighlightlocked) |
| `SetHitRectInsets` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetHitRectInsets(left, right, top, bottom)`](../api/Widget_SimpleFrameAPI.md#sethitrectinsets) |
| `SetHyperlinkPropagateToParent` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetHyperlinkPropagateToParent(canPropagate)`](../api/Widget_SimpleFrameAPI.md#sethyperlinkpropagatetoparent) |
| `SetHyperlinksEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetHyperlinksEnabled(enabled)`](../api/Widget_SimpleFrameAPI.md#sethyperlinksenabled) |
| `SetID` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetID(id)`](../api/Widget_SimpleFrameAPI.md#setid) |
| `SetIgnoringChildrenForBounds` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetIgnoringChildrenForBounds(ignore)`](../api/Widget_SimpleFrameAPI.md#setignoringchildrenforbounds) |
| `SetIsFrameBuffer` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetIsFrameBuffer(isFrameBuffer)`](../api/Widget_SimpleFrameAPI.md#setisframebuffer) |
| `SetMovable` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetMovable(movable)`](../api/Widget_SimpleFrameAPI.md#setmovable) |
| `SetOnUpdateMode` | ✓ | ✓ | · | · | · | [`Frame:SetOnUpdateMode(onUpdateMode)`](../api/Widget_SimpleFrameAPI.md#setonupdatemode) |
| `SetPropagateKeyboardInput` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetPropagateKeyboardInput(propagate)`](../api/Widget_SimpleFrameAPI.md#setpropagatekeyboardinput) |
| `SetResizable` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetResizable(resizable)`](../api/Widget_SimpleFrameAPI.md#setresizable) |
| `SetResizeBounds` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetResizeBounds(minWidth, minHeight, maxWidth?, maxHeight?)`](../api/Widget_SimpleFrameAPI.md#setresizebounds) |
| `SetRolesets` | ✓ | ✓ | · | · | · | [`Frame:SetRolesets(rolesetsString?)`](../api/Widget_SimpleFrameAPI.md#setrolesets) |
| `SetToplevel` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetToplevel(topLevel)`](../api/Widget_SimpleFrameAPI.md#settoplevel) |
| `SetUserPlaced` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetUserPlaced(userPlaced)`](../api/Widget_SimpleFrameAPI.md#setuserplaced) |
| `SetUsingParentLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetUsingParentLevel(usingParentLevel)`](../api/Widget_SimpleFrameAPI.md#setusingparentlevel) |
| `SetWindow` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:SetWindow(window?)`](../api/Widget_SimpleFrameAPI.md#setwindow) |
| `StartMoving` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:StartMoving(alwaysStartFromMouse)`](../api/Widget_SimpleFrameAPI.md#startmoving) |
| `StartSizing` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:StartSizing(resizePoint?, alwaysStartFromMouse)`](../api/Widget_SimpleFrameAPI.md#startsizing) |
| `StopMovingOrSizing` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:StopMovingOrSizing()`](../api/Widget_SimpleFrameAPI.md#stopmovingorsizing) |
| `UnlockHighlight` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:UnlockHighlight()`](../api/Widget_SimpleFrameAPI.md#unlockhighlight) |
| `UnregisterAllEvents` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Frame:UnregisterAllEvents()`](../api/Widget_SimpleFrameAPI.md#unregisterallevents) |
| `UnregisterEvent` | ✓ | ✓ | ✓ | ✓ | ✓ | [`registered = Frame:UnregisterEvent(eventName)`](../api/Widget_SimpleFrameAPI.md#unregisterevent) |
