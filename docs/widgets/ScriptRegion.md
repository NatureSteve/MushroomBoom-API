# ScriptRegion

- **Present in:** all flavors
- **Inherits:** [Object](Object.md), [ScriptObject](ScriptObject.md)

| Method | Forever | Retail | Era | TBC | MoP | Signature |
|---|---|---|---|---|---|---|
| `AdjustPointsOffset` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:AdjustPointsOffset(x, y)`](../api/Widget_SimpleScriptRegionResizingAPI.md#adjustpointsoffset) |
| `CanChangeProtectedState` | ✓ | ✓ | ✓ | ✓ | ✓ | [`canChange = ScriptRegion:CanChangeProtectedState()`](../api/Widget_SimpleScriptRegionAPI.md#canchangeprotectedstate) |
| `CanPropagateMouseClicks` | ✓ | ✓ | ✓ | ✓ | ✓ | [`canPropagate = ScriptRegion:CanPropagateMouseClicks()`](../api/Widget_SimpleScriptRegionAPI.md#canpropagatemouseclicks) |
| `CanPropagateMouseMotion` | ✓ | ✓ | ✓ | ✓ | ✓ | [`canPropagate = ScriptRegion:CanPropagateMouseMotion()`](../api/Widget_SimpleScriptRegionAPI.md#canpropagatemousemotion) |
| `ClearAllPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:ClearAllPoints()`](../api/Widget_SimpleLineAPI.md#clearallpoints) |
| `ClearPoint` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:ClearPoint(point)`](../api/Widget_SimpleScriptRegionResizingAPI.md#clearpoint) |
| `ClearPointsOffset` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:ClearPointsOffset()`](../api/Widget_SimpleScriptRegionResizingAPI.md#clearpointsoffset) |
| `ClearScripts` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:ClearScripts()`](../api/Widget_SimpleScriptRegionAPI.md#clearscripts) |
| `CollapsesLayout` | ✓ | ✓ | ✓ | ✓ | ✓ | [`collapsesLayout = ScriptRegion:CollapsesLayout()`](../api/Widget_SimpleScriptRegionAPI.md#collapseslayout) |
| `CreateAnimationGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | [`group = ScriptRegion:CreateAnimationGroup(name?, templateName?)`](../api/Widget_SimpleAnimatableObjectAPI.md#createanimationgroup) |
| `EnableMouse` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:EnableMouse(enable)`](../api/Widget_SimpleScriptRegionAPI.md#enablemouse) |
| `EnableMouseMotion` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:EnableMouseMotion(enable)`](../api/Widget_SimpleScriptRegionAPI.md#enablemousemotion) |
| `EnableMouseWheel` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:EnableMouseWheel(enable)`](../api/Widget_SimpleScriptRegionAPI.md#enablemousewheel) |
| `FocusEnter` | ✓ | ✓ | · | · | · | [`ScriptRegion:FocusEnter(fromMouseMotion)`](../api/Widget_SimpleScriptRegionAPI.md#focusenter) |
| `FocusExit` | ✓ | ✓ | · | · | · | [`ScriptRegion:FocusExit(fromMouseMotion)`](../api/Widget_SimpleScriptRegionAPI.md#focusexit) |
| `GetAlpha` | ✓ | ✓ | ✓ | ✓ | ✓ | [`alpha = ScriptRegion:GetAlpha()`](../api/Widget_FrameAPIModelSceneFrameActorBase.md#getalpha) |
| `GetAnimationGroups` | ✓ | ✓ | ✓ | ✓ | ✓ | [`groups, ... = ScriptRegion:GetAnimationGroups()`](../api/Widget_SimpleAnimatableObjectAPI.md#getanimationgroups) |
| `GetBottom` | ✓ | ✓ | ✓ | ✓ | ✓ | [`bottom = ScriptRegion:GetBottom()`](../api/Widget_SimpleScriptRegionAPI.md#getbottom) |
| `GetCenter` | ✓ | ✓ | ✓ | ✓ | ✓ | [`x, y = ScriptRegion:GetCenter()`](../api/Widget_SimpleScriptRegionAPI.md#getcenter) |
| `GetEffectiveScale` | ✓ | ✓ | ✓ | ✓ | ✓ | [`effectiveScale = ScriptRegion:GetEffectiveScale()`](../api/Widget_SimpleFrameAPI.md#geteffectivescale) |
| `GetHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | [`height = ScriptRegion:GetHeight(ignoreRect)`](../api/Widget_SimpleScriptRegionAPI.md#getheight) |
| `GetLeft` | ✓ | ✓ | ✓ | ✓ | ✓ | [`left = ScriptRegion:GetLeft()`](../api/Widget_SimpleScriptRegionAPI.md#getleft) |
| `GetNumPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | [`numPoints = ScriptRegion:GetNumPoints()`](../api/Widget_SimpleScriptRegionResizingAPI.md#getnumpoints) |
| `GetPoint` | ✓ | ✓ | ✓ | ✓ | ✓ | [`point = ScriptRegion:GetPoint(index)`](../api/Widget_LuaColorCurveObjectAPI.md#getpoint) |
| `GetPointByName` | ✓ | ✓ | ✓ | ✓ | ✓ | [`point, relativeTo, relativePoint, offsetX, offsetY = ScriptRegion:GetPointByName(point, resolveCollapsed)`](../api/Widget_SimpleScriptRegionResizingAPI.md#getpointbyname) |
| `GetRect` | ✓ | ✓ | ✓ | ✓ | ✓ | [`left, bottom, width, height = ScriptRegion:GetRect()`](../api/Widget_SimpleScriptRegionAPI.md#getrect) |
| `GetRight` | ✓ | ✓ | ✓ | ✓ | ✓ | [`right = ScriptRegion:GetRight()`](../api/Widget_SimpleScriptRegionAPI.md#getright) |
| `GetRoundLayoutToNearestPixel` | ✓ | ✓ | · | · | · | [`enabled = ScriptRegion:GetRoundLayoutToNearestPixel()`](../api/Widget_SimpleScriptRegionAPI.md#getroundlayouttonearestpixel) |
| `GetScale` | ✓ | ✓ | ✓ | ✓ | ✓ | [`scale = ScriptRegion:GetScale()`](../api/Widget_FrameAPIModelSceneFrameActorBase.md#getscale) |
| `GetScaledRect` | ✓ | ✓ | ✓ | ✓ | ✓ | [`left, bottom, width, height = ScriptRegion:GetScaledRect()`](../api/Widget_SimpleScriptRegionAPI.md#getscaledrect) |
| `GetSize` | ✓ | ✓ | ✓ | ✓ | ✓ | [`width, height = ScriptRegion:GetSize(ignoreRect)`](../api/Widget_SimpleScriptRegionAPI.md#getsize) |
| `GetSourceLocation` | ✓ | ✓ | ✓ | ✓ | ✓ | [`location = ScriptRegion:GetSourceLocation()`](../api/Widget_SimpleScriptRegionAPI.md#getsourcelocation) |
| `GetTop` | ✓ | ✓ | ✓ | ✓ | ✓ | [`top = ScriptRegion:GetTop()`](../api/Widget_SimpleScriptRegionAPI.md#gettop) |
| `GetWidth` | ✓ | ✓ | ✓ | ✓ | ✓ | [`width = ScriptRegion:GetWidth(ignoreRect)`](../api/Widget_SimpleScriptRegionAPI.md#getwidth) |
| `Hide` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:Hide()`](../api/Widget_FrameAPIModelSceneFrameActorBase.md#hide) |
| `Intersects` | ✓ | ✓ | ✓ | ✓ | ✓ | [`intersects = ScriptRegion:Intersects(region)`](../api/Widget_SimpleScriptRegionAPI.md#intersects) |
| `IsAnchoringRestricted` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isRestricted = ScriptRegion:IsAnchoringRestricted()`](../api/Widget_SimpleScriptRegionAPI.md#isanchoringrestricted) |
| `IsAnchoringSecret` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isSecret = ScriptRegion:IsAnchoringSecret()`](../api/Widget_SimpleScriptRegionAPI.md#isanchoringsecret) |
| `IsCollapsed` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isCollapsed = ScriptRegion:IsCollapsed()`](../api/Widget_SimpleScriptRegionAPI.md#iscollapsed) |
| `IsDragging` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isDragging = ScriptRegion:IsDragging()`](../api/Widget_SimpleScriptRegionAPI.md#isdragging) |
| `IsIgnoringParentAlpha` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ignore = ScriptRegion:IsIgnoringParentAlpha()`](../api/Widget_SimpleFrameAPI.md#isignoringparentalpha) |
| `IsIgnoringParentScale` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ignore = ScriptRegion:IsIgnoringParentScale()`](../api/Widget_SimpleFrameAPI.md#isignoringparentscale) |
| `IsMouseClickEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | [`enabled = ScriptRegion:IsMouseClickEnabled()`](../api/Widget_SimpleScriptRegionAPI.md#ismouseclickenabled) |
| `IsMouseEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | [`enabled = ScriptRegion:IsMouseEnabled()`](../api/Widget_SimpleScriptRegionAPI.md#ismouseenabled) |
| `IsMouseMotionEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | [`enabled = ScriptRegion:IsMouseMotionEnabled()`](../api/Widget_SimpleScriptRegionAPI.md#ismousemotionenabled) |
| `IsMouseMotionFocus` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isMouseMotionFocus = ScriptRegion:IsMouseMotionFocus()`](../api/Widget_SimpleScriptRegionAPI.md#ismousemotionfocus) |
| `IsMouseOver` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isMouseOver = ScriptRegion:IsMouseOver(offsetTop, offsetBottom, offsetLeft, offsetRight)`](../api/Widget_SimpleScriptRegionAPI.md#ismouseover) |
| `IsMouseWheelEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | [`enabled = ScriptRegion:IsMouseWheelEnabled()`](../api/Widget_SimpleScriptRegionAPI.md#ismousewheelenabled) |
| `IsObjectLoaded` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isLoaded = ScriptRegion:IsObjectLoaded()`](../api/Widget_SimpleFrameAPI.md#isobjectloaded) |
| `IsProtected` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isProtected, isProtectedExplicitly = ScriptRegion:IsProtected()`](../api/Widget_SimpleScriptRegionAPI.md#isprotected) |
| `IsRectValid` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isValid = ScriptRegion:IsRectValid()`](../api/Widget_SimpleScriptRegionAPI.md#isrectvalid) |
| `IsShown` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isShown = ScriptRegion:IsShown()`](../api/Widget_FrameAPIModelSceneFrameActorBase.md#isshown) |
| `IsVisible` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isVisible = ScriptRegion:IsVisible()`](../api/Widget_FrameAPIModelSceneFrameActorBase.md#isvisible) |
| `MouseDown` | ✓ | ✓ | · | · | · | [`ScriptRegion:MouseDown(button)`](../api/Widget_SimpleScriptRegionAPI.md#mousedown) |
| `MouseUp` | ✓ | ✓ | · | · | · | [`ScriptRegion:MouseUp(button)`](../api/Widget_SimpleScriptRegionAPI.md#mouseup) |
| `SetAllPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetAllPoints(relativeTo, doResize)`](../api/Widget_SimpleScriptRegionResizingAPI.md#setallpoints) |
| `SetAlpha` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetAlpha(alpha)`](../api/Widget_FrameAPIModelSceneFrameActorBase.md#setalpha) |
| `SetAlphaFromBoolean` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetAlphaFromBoolean(value, alphaIfTrue, alphaIfFalse)`](../api/Widget_SimpleFrameAPI.md#setalphafromboolean) |
| `SetCollapsesLayout` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetCollapsesLayout(collapsesLayout)`](../api/Widget_SimpleScriptRegionAPI.md#setcollapseslayout) |
| `SetHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetHeight(height)`](../api/Widget_SimpleScriptRegionResizingAPI.md#setheight) |
| `SetIgnoreParentAlpha` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetIgnoreParentAlpha(ignore)`](../api/Widget_SimpleFrameAPI.md#setignoreparentalpha) |
| `SetIgnoreParentScale` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetIgnoreParentScale(ignore)`](../api/Widget_SimpleFrameAPI.md#setignoreparentscale) |
| `SetMouseClickEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetMouseClickEnabled(enabled)`](../api/Widget_SimpleScriptRegionAPI.md#setmouseclickenabled) |
| `SetMouseMotionEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetMouseMotionEnabled(enabled)`](../api/Widget_SimpleScriptRegionAPI.md#setmousemotionenabled) |
| `SetParent` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetParent(parent, order?)`](../api/Widget_SimpleAnimAPI.md#setparent) |
| `SetPassThroughButtons` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetPassThroughButtons(buttons)`](../api/Widget_SimpleScriptRegionAPI.md#setpassthroughbuttons) |
| `SetPoint` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetPoint(point, relativeTo, relativePoint, offsetX, offsetY)`](../api/Widget_SimpleScriptRegionResizingAPI.md#setpoint) |
| `SetPointsOffset` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetPointsOffset(x, y)`](../api/Widget_SimpleScriptRegionResizingAPI.md#setpointsoffset) |
| `SetPropagateMouseClicks` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetPropagateMouseClicks(propagate)`](../api/Widget_SimpleScriptRegionAPI.md#setpropagatemouseclicks) |
| `SetPropagateMouseMotion` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetPropagateMouseMotion(propagate)`](../api/Widget_SimpleScriptRegionAPI.md#setpropagatemousemotion) |
| `SetRoundLayoutToNearestPixel` | ✓ | ✓ | · | · | · | [`ScriptRegion:SetRoundLayoutToNearestPixel(enabled)`](../api/Widget_SimpleScriptRegionAPI.md#setroundlayouttonearestpixel) |
| `SetScale` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetScale(scale)`](../api/Widget_FrameAPIModelSceneFrameActorBase.md#setscale) |
| `SetShown` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetShown(show)`](../api/Widget_FrameAPIModelSceneFrameActorBase.md#setshown) |
| `SetSize` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetSize(x, y)`](../api/Widget_SimpleScriptRegionResizingAPI.md#setsize) |
| `SetWidth` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:SetWidth(width)`](../api/Widget_SimpleScriptRegionResizingAPI.md#setwidth) |
| `ShouldButtonPassThrough` | ✓ | ✓ | ✓ | ✓ | ✓ | [`shouldPassThrough = ScriptRegion:ShouldButtonPassThrough(button)`](../api/Widget_SimpleScriptRegionAPI.md#shouldbuttonpassthrough) |
| `Show` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:Show()`](../api/Widget_FrameAPIModelSceneFrameActorBase.md#show) |
| `StopAnimating` | ✓ | ✓ | ✓ | ✓ | ✓ | [`ScriptRegion:StopAnimating()`](../api/Widget_SimpleAnimatableObjectAPI.md#stopanimating) |
