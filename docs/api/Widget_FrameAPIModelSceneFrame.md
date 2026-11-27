# FrameAPIModelSceneFrame

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPIModelSceneFrame
- **Source file(s):** `FrameAPIModelSceneFrameDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ClearFog](#objclearfog) | ✓ | ✓ | ✓ | ✓ |
| [CreateActor](#objcreateactor) | ✓ | ✓ | ✓ | ✓ |
| [GetActorAtIndex](#objgetactoratindex) | ✓ | ✓ | ✓ | ✓ |
| [GetAllowOverlappedModels](#objgetallowoverlappedmodels) | ✓ | ✓ | ✓ | ✓ |
| [GetCameraFarClip](#objgetcamerafarclip) | ✓ | ✓ | ✓ | ✓ |
| [GetCameraFieldOfView](#objgetcamerafieldofview) | ✓ | ✓ | ✓ | ✓ |
| [GetCameraForward](#objgetcameraforward) | ✓ | ✓ | ✓ | ✓ |
| [GetCameraNearClip](#objgetcameranearclip) | ✓ | ✓ | ✓ | ✓ |
| [GetCameraPosition](#objgetcameraposition) | ✓ | ✓ | ✓ | ✓ |
| [GetCameraRight](#objgetcameraright) | ✓ | ✓ | ✓ | ✓ |
| [GetCameraUp](#objgetcameraup) | ✓ | ✓ | ✓ | ✓ |
| [GetDrawLayer](#objgetdrawlayer) | ✓ | ✓ | ✓ | ✓ |
| [GetFogColor](#objgetfogcolor) | ✓ | ✓ | ✓ | ✓ |
| [GetFogFar](#objgetfogfar) | ✓ | ✓ | ✓ | ✓ |
| [GetFogNear](#objgetfognear) | ✓ | ✓ | ✓ | ✓ |
| [GetLightAmbientColor](#objgetlightambientcolor) | ✓ | ✓ | ✓ | ✓ |
| [GetLightDiffuseColor](#objgetlightdiffusecolor) | ✓ | ✓ | ✓ | ✓ |
| [GetLightDirection](#objgetlightdirection) | ✓ | ✓ | ✓ | ✓ |
| [GetLightPosition](#objgetlightposition) | ✓ | ✓ | ✓ | ✓ |
| [GetLightType](#objgetlighttype) | ✓ | ✓ | ✓ | ✓ |
| [GetNumActors](#objgetnumactors) | ✓ | ✓ | ✓ | ✓ |
| [GetViewInsets](#objgetviewinsets) | ✓ | ✓ | ✓ | ✓ |
| [GetViewTranslation](#objgetviewtranslation) | ✓ | ✓ | ✓ | ✓ |
| [IsLightVisible](#objislightvisible) | ✓ | ✓ | ✓ | ✓ |
| [Project3DPointTo2D](#objproject3dpointto2d) | ✓ | ✓ | ✓ | ✓ |
| [SetAllowOverlappedModels](#objsetallowoverlappedmodels) | ✓ | ✓ | ✓ | ✓ |
| [SetCameraFarClip](#objsetcamerafarclip) | ✓ | ✓ | ✓ | ✓ |
| [SetCameraFieldOfView](#objsetcamerafieldofview) | ✓ | ✓ | ✓ | ✓ |
| [SetCameraNearClip](#objsetcameranearclip) | ✓ | ✓ | ✓ | ✓ |
| [SetCameraOrientationByAxisVectors](#objsetcameraorientationbyaxisvectors) | ✓ | ✓ | ✓ | ✓ |
| [SetCameraOrientationByYawPitchRoll](#objsetcameraorientationbyyawpitchroll) | ✓ | ✓ | ✓ | ✓ |
| [SetCameraPosition](#objsetcameraposition) | ✓ | ✓ | ✓ | ✓ |
| [SetDesaturation](#objsetdesaturation) | ✓ | ✓ | ✓ | ✓ |
| [SetDrawLayer](#objsetdrawlayer) | ✓ | ✓ | ✓ | ✓ |
| [SetFogColor](#objsetfogcolor) | ✓ | ✓ | ✓ | ✓ |
| [SetFogFar](#objsetfogfar) | ✓ | ✓ | ✓ | ✓ |
| [SetFogNear](#objsetfognear) | ✓ | ✓ | ✓ | ✓ |
| [SetLightAmbientColor](#objsetlightambientcolor) | ✓ | ✓ | ✓ | ✓ |
| [SetLightDiffuseColor](#objsetlightdiffusecolor) | ✓ | ✓ | ✓ | ✓ |
| [SetLightDirection](#objsetlightdirection) | ✓ | ✓ | ✓ | ✓ |
| [SetLightPosition](#objsetlightposition) | ✓ | ✓ | ✓ | ✓ |
| [SetLightType](#objsetlighttype) | ✓ | ✓ | ✓ | ✓ |
| [SetLightVisible](#objsetlightvisible) | ✓ | ✓ | ✓ | ✓ |
| [SetPaused](#objsetpaused) | ✓ | ✓ | ✓ | ✓ |
| [SetViewInsets](#objsetviewinsets) | ✓ | ✓ | ✓ | ✓ |
| [SetViewTranslation](#objsetviewtranslation) | ✓ | ✓ | ✓ | ✓ |
| [TakeActor](#objtakeactor) | ✓ | ✓ | ✓ | ✓ |

### ClearFog

**Versions:** all flavors `[RETM]`

```lua
obj:ClearFog()
```

### CreateActor

**Versions:** all flavors `[RETM]`

```lua
obj:CreateActor(name, template)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `template` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetActorAtIndex

**Versions:** all flavors `[RETM]`

```lua
obj:GetActorAtIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetAllowOverlappedModels

**Versions:** all flavors `[RETM]`

```lua
allowOverlappedModels = obj:GetAllowOverlappedModels()
```

| Return | Type | Notes |
|---|---|---|
| `allowOverlappedModels` | `bool` |  |

### GetCameraFarClip

**Versions:** all flavors `[RETM]`

```lua
farClip = obj:GetCameraFarClip()
```

| Return | Type | Notes |
|---|---|---|
| `farClip` | `number` |  |

### GetCameraFieldOfView

**Versions:** all flavors `[RETM]`

```lua
fov = obj:GetCameraFieldOfView()
```

> Field of view in radians

| Return | Type | Notes |
|---|---|---|
| `fov` | `number` |  |

### GetCameraForward

**Versions:** all flavors `[RETM]`

```lua
forwardX, forwardY, forwardZ = obj:GetCameraForward()
```

| Return | Type | Notes |
|---|---|---|
| `forwardX` | `number` |  |
| `forwardY` | `number` |  |
| `forwardZ` | `number` |  |

### GetCameraNearClip

**Versions:** all flavors `[RETM]`

```lua
nearClip = obj:GetCameraNearClip()
```

| Return | Type | Notes |
|---|---|---|
| `nearClip` | `number` |  |

### GetCameraPosition

**Versions:** all flavors `[RETM]`

```lua
positionX, positionY, positionZ = obj:GetCameraPosition()
```

| Return | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

### GetCameraRight

**Versions:** all flavors `[RETM]`

```lua
rightX, rightY, rightZ = obj:GetCameraRight()
```

| Return | Type | Notes |
|---|---|---|
| `rightX` | `number` |  |
| `rightY` | `number` |  |
| `rightZ` | `number` |  |

### GetCameraUp

**Versions:** all flavors `[RETM]`

```lua
upX, upY, upZ = obj:GetCameraUp()
```

| Return | Type | Notes |
|---|---|---|
| `upX` | `number` |  |
| `upY` | `number` |  |
| `upZ` | `number` |  |

### GetDrawLayer

**Versions:** all flavors `[RETM]`

```lua
layer, sublevel = obj:GetDrawLayer()
```

| Return | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |
| `sublevel` | `number` |  |

### GetFogColor

**Versions:** all flavors `[RETM]`

```lua
colorR, colorG, colorB = obj:GetFogColor()
```

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

### GetFogFar

**Versions:** all flavors `[RETM]`

```lua
far = obj:GetFogFar()
```

| Return | Type | Notes |
|---|---|---|
| `far` | `number` |  |

### GetFogNear

**Versions:** all flavors `[RETM]`

```lua
near = obj:GetFogNear()
```

| Return | Type | Notes |
|---|---|---|
| `near` | `number` |  |

### GetLightAmbientColor

**Versions:** all flavors `[RETM]`

```lua
colorR, colorG, colorB = obj:GetLightAmbientColor()
```

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

### GetLightDiffuseColor

**Versions:** all flavors `[RETM]`

```lua
colorR, colorG, colorB = obj:GetLightDiffuseColor()
```

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

### GetLightDirection

**Versions:** all flavors `[RETM]`

```lua
directionX, directionY, directionZ = obj:GetLightDirection()
```

| Return | Type | Notes |
|---|---|---|
| `directionX` | `number` |  |
| `directionY` | `number` |  |
| `directionZ` | `number` |  |

### GetLightPosition

**Versions:** all flavors `[RETM]`

```lua
positionX, positionY, positionZ = obj:GetLightPosition()
```

| Return | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

### GetLightType

**Versions:** all flavors `[RETM]`

```lua
lightType = obj:GetLightType()
```

| Return | Type | Notes |
|---|---|---|
| `lightType` | [`ModelLightType?`](FrameAPIModelSceneFrameShared.md#modellighttype) |  |

### GetNumActors

**Versions:** all flavors `[RETM]`

```lua
numActors = obj:GetNumActors()
```

| Return | Type | Notes |
|---|---|---|
| `numActors` | `number` |  |

### GetViewInsets

**Versions:** all flavors `[RETM]`

```lua
insets = obj:GetViewInsets()
```

| Return | Type | Notes |
|---|---|---|
| `insets` | `uiRect` |  |

### GetViewTranslation

**Versions:** all flavors `[RETM]`

```lua
translationX, translationY = obj:GetViewTranslation()
```

| Return | Type | Notes |
|---|---|---|
| `translationX` | `number` |  |
| `translationY` | `number` |  |

### IsLightVisible

**Versions:** all flavors `[RETM]`

```lua
isVisible = obj:IsLightVisible()
```

| Return | Type | Notes |
|---|---|---|
| `isVisible` | `bool` |  |

### Project3DPointTo2D

**Versions:** all flavors `[RETM]`

```lua
point2DX, point2DY, depth = obj:Project3DPointTo2D(pointX, pointY, pointZ)
```

| Argument | Type | Notes |
|---|---|---|
| `pointX` | `number` |  |
| `pointY` | `number` |  |
| `pointZ` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `point2DX` | `number` |  |
| `point2DY` | `number` |  |
| `depth` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### SetAllowOverlappedModels

**Versions:** all flavors `[RETM]`

```lua
obj:SetAllowOverlappedModels(allowOverlappedModels)
```

| Argument | Type | Notes |
|---|---|---|
| `allowOverlappedModels` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCameraFarClip

**Versions:** all flavors `[RETM]`

```lua
obj:SetCameraFarClip(farClip)
```

| Argument | Type | Notes |
|---|---|---|
| `farClip` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCameraFieldOfView

**Versions:** all flavors `[RETM]`

```lua
obj:SetCameraFieldOfView(fov)
```

> Field of view in radians

| Argument | Type | Notes |
|---|---|---|
| `fov` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCameraNearClip

**Versions:** all flavors `[RETM]`

```lua
obj:SetCameraNearClip(nearClip)
```

| Argument | Type | Notes |
|---|---|---|
| `nearClip` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCameraOrientationByAxisVectors

**Versions:** all flavors `[RETM]`

```lua
obj:SetCameraOrientationByAxisVectors(forwardX, forwardY, forwardZ, rightX, rightY, rightZ, upX, upY, upZ)
```

| Argument | Type | Notes |
|---|---|---|
| `forwardX` | `number` |  |
| `forwardY` | `number` |  |
| `forwardZ` | `number` |  |
| `rightX` | `number` |  |
| `rightY` | `number` |  |
| `rightZ` | `number` |  |
| `upX` | `number` |  |
| `upY` | `number` |  |
| `upZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCameraOrientationByYawPitchRoll

**Versions:** all flavors `[RETM]`

```lua
obj:SetCameraOrientationByYawPitchRoll(yaw, pitch, roll)
```

| Argument | Type | Notes |
|---|---|---|
| `yaw` | `number` |  |
| `pitch` | `number` |  |
| `roll` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCameraPosition

**Versions:** all flavors `[RETM]`

```lua
obj:SetCameraPosition(positionX, positionY, positionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetDesaturation

**Versions:** all flavors `[RETM]`

```lua
obj:SetDesaturation(strength)
```

| Argument | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetDrawLayer

**Versions:** all flavors `[RETM]`

```lua
obj:SetDrawLayer(layer)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFogColor

**Versions:** all flavors `[RETM]`

```lua
obj:SetFogColor(colorR, colorG, colorB)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFogFar

**Versions:** all flavors `[RETM]`

```lua
obj:SetFogFar(far)
```

| Argument | Type | Notes |
|---|---|---|
| `far` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFogNear

**Versions:** all flavors `[RETM]`

```lua
obj:SetFogNear(near)
```

| Argument | Type | Notes |
|---|---|---|
| `near` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetLightAmbientColor

**Versions:** all flavors `[RETM]`

```lua
obj:SetLightAmbientColor(colorR, colorG, colorB)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetLightDiffuseColor

**Versions:** all flavors `[RETM]`

```lua
obj:SetLightDiffuseColor(colorR, colorG, colorB)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetLightDirection

**Versions:** all flavors `[RETM]`

```lua
obj:SetLightDirection(directionX, directionY, directionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `directionX` | `number` |  |
| `directionY` | `number` |  |
| `directionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetLightPosition

**Versions:** all flavors `[RETM]`

```lua
obj:SetLightPosition(positionX, positionY, positionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetLightType

**Versions:** all flavors `[RETM]`

```lua
obj:SetLightType(lightType)
```

| Argument | Type | Notes |
|---|---|---|
| `lightType` | [`ModelLightType`](FrameAPIModelSceneFrameShared.md#modellighttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetLightVisible

**Versions:** all flavors `[RETM]`

```lua
obj:SetLightVisible(visible)
```

| Argument | Type | Notes |
|---|---|---|
| `visible` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPaused

**Versions:** all flavors `[RETM]`

```lua
obj:SetPaused(paused, affectsGlobalPause)
```

| Argument | Type | Notes |
|---|---|---|
| `paused` | `bool` |  |
| `affectsGlobalPause` | `bool` | default `True` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetViewInsets

**Versions:** all flavors `[RETM]`

```lua
obj:SetViewInsets(insets)
```

| Argument | Type | Notes |
|---|---|---|
| `insets` | `uiRect` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetViewTranslation

**Versions:** all flavors `[RETM]`

```lua
obj:SetViewTranslation(translationX, translationY)
```

| Argument | Type | Notes |
|---|---|---|
| `translationX` | `number` |  |
| `translationY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### TakeActor

**Versions:** all flavors `[RETM]`

```lua
obj:TakeActor()
```
