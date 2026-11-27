# SimpleModelAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleModelAPI
- **Source file(s):** `SimpleModelAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AdvanceTime](#objadvancetime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearFog](#objclearfog) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearModel](#objclearmodel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearTransform](#objcleartransform) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCameraDistance](#objgetcameradistance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCameraFacing](#objgetcamerafacing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCameraPosition](#objgetcameraposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCameraRoll](#objgetcameraroll) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCameraTarget](#objgetcameratarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDesaturation](#objgetdesaturation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFacing](#objgetfacing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFogColor](#objgetfogcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFogFar](#objgetfogfar) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFogNear](#objgetfognear) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLight](#objgetlight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetModelAlpha](#objgetmodelalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetModelDrawLayer](#objgetmodeldrawlayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetModelFileID](#objgetmodelfileid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetModelScale](#objgetmodelscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPaused](#objgetpaused) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPitch](#objgetpitch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPosition](#objgetposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRoll](#objgetroll) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetShadowEffect](#objgetshadoweffect) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetViewInsets](#objgetviewinsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetViewTranslation](#objgetviewtranslation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetWorldScale](#objgetworldscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasAttachmentPoints](#objhasattachmentpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasCustomCamera](#objhascustomcamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsUsingModelCenterToTransform](#objisusingmodelcentertotransform) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MakeCurrentCameraCustom](#objmakecurrentcameracustom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReplaceIconTexture](#objreplaceicontexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCamera](#objsetcamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCameraDistance](#objsetcameradistance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCameraFacing](#objsetcamerafacing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCameraPosition](#objsetcameraposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCameraRoll](#objsetcameraroll) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCameraTarget](#objsetcameratarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCustomCamera](#objsetcustomcamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDesaturation](#objsetdesaturation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFacing](#objsetfacing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFogColor](#objsetfogcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFogFar](#objsetfogfar) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFogNear](#objsetfognear) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetGlow](#objsetglow) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetGradientMask](#objsetgradientmask) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetLight](#objsetlight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetModel](#objsetmodel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetModelAlpha](#objsetmodelalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetModelDrawLayer](#objsetmodeldrawlayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetModelScale](#objsetmodelscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetParticlesEnabled](#objsetparticlesenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPaused](#objsetpaused) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPitch](#objsetpitch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPosition](#objsetposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRoll](#objsetroll) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSequence](#objsetsequence) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSequenceTime](#objsetsequencetime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetShadowEffect](#objsetshadoweffect) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTransform](#objsettransform) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUseGBuffer](#objsetusegbuffer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetViewInsets](#objsetviewinsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetViewTranslation](#objsetviewtranslation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TransformCameraSpaceToModelSpace](#objtransformcameraspacetomodelspace) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UseModelCenterToTransform](#objusemodelcentertotransform) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AdvanceTime

**Versions:** all flavors `[FRETM]`

```lua
obj:AdvanceTime()
```

### ClearFog

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearFog()
```

### ClearModel

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearModel()
```

### ClearTransform

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearTransform()
```

### GetCameraDistance

**Versions:** all flavors `[FRETM]`

```lua
distance = obj:GetCameraDistance()
```

| Return | Type | Notes |
|---|---|---|
| `distance` | `number` |  |

### GetCameraFacing

**Versions:** all flavors `[FRETM]`

```lua
radians = obj:GetCameraFacing()
```

| Return | Type | Notes |
|---|---|---|
| `radians` | `number` |  |

### GetCameraPosition

**Versions:** all flavors `[FRETM]`

```lua
positionX, positionY, positionZ = obj:GetCameraPosition()
```

| Return | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

### GetCameraRoll

**Versions:** all flavors `[FRETM]`

```lua
radians = obj:GetCameraRoll()
```

| Return | Type | Notes |
|---|---|---|
| `radians` | `number` |  |

### GetCameraTarget

**Versions:** all flavors `[FRETM]`

```lua
targetX, targetY, targetZ = obj:GetCameraTarget()
```

| Return | Type | Notes |
|---|---|---|
| `targetX` | `number` |  |
| `targetY` | `number` |  |
| `targetZ` | `number` |  |

### GetDesaturation

**Versions:** all flavors `[FRETM]`

```lua
strength = obj:GetDesaturation()
```

| Return | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

### GetFacing

**Versions:** all flavors `[FRETM]`

```lua
facing = obj:GetFacing()
```

| Return | Type | Notes |
|---|---|---|
| `facing` | `number` |  |

### GetFogColor

**Versions:** all flavors `[FRETM]`

```lua
colorR, colorG, colorB, colorA = obj:GetFogColor()
```

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### GetFogFar

**Versions:** all flavors `[FRETM]`

```lua
fogFar = obj:GetFogFar()
```

| Return | Type | Notes |
|---|---|---|
| `fogFar` | `number` |  |

### GetFogNear

**Versions:** all flavors `[FRETM]`

```lua
fogNear = obj:GetFogNear()
```

| Return | Type | Notes |
|---|---|---|
| `fogNear` | `number` |  |

### GetLight

**Versions:** all flavors `[FRETM]`

```lua
enabled, light = obj:GetLight()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |
| `light` | [`ModelLight`](SharedScriptObjectModelLight.md#modellight) |  |

### GetModelAlpha

**Versions:** all flavors `[FRETM]`

```lua
alpha = obj:GetModelAlpha()
```

| Return | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

### GetModelDrawLayer

**Versions:** all flavors `[FRETM]`

```lua
layer, sublayer = obj:GetModelDrawLayer()
```

| Return | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |
| `sublayer` | `number` |  |

### GetModelFileID

**Versions:** all flavors `[FRETM]`

```lua
modelFileID = obj:GetModelFileID()
```

| Return | Type | Notes |
|---|---|---|
| `modelFileID` | `fileID` |  |

### GetModelScale

**Versions:** all flavors `[FRETM]`

```lua
scale = obj:GetModelScale()
```

| Return | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

### GetPaused

**Versions:** all flavors `[FRETM]`

```lua
paused = obj:GetPaused()
```

| Return | Type | Notes |
|---|---|---|
| `paused` | `bool` |  |

### GetPitch

**Versions:** all flavors `[FRETM]`

```lua
pitch = obj:GetPitch()
```

| Return | Type | Notes |
|---|---|---|
| `pitch` | `number` |  |

### GetPosition

**Versions:** all flavors `[FRETM]`

```lua
positionX, positionY, positionZ = obj:GetPosition()
```

| Return | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

### GetRoll

**Versions:** all flavors `[FRETM]`

```lua
roll = obj:GetRoll()
```

| Return | Type | Notes |
|---|---|---|
| `roll` | `number` |  |

### GetShadowEffect

**Versions:** all flavors `[FRETM]`

```lua
strength = obj:GetShadowEffect()
```

| Return | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

### GetViewInsets

**Versions:** all flavors `[FRETM]`

```lua
left, right, top, bottom = obj:GetViewInsets()
```

| Return | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

### GetViewTranslation

**Versions:** all flavors `[FRETM]`

```lua
x, y = obj:GetViewTranslation()
```

| Return | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

### GetWorldScale

**Versions:** all flavors `[FRETM]`

```lua
worldScale = obj:GetWorldScale()
```

| Return | Type | Notes |
|---|---|---|
| `worldScale` | `number` |  |

### HasAttachmentPoints

**Versions:** all flavors `[FRETM]`

```lua
hasAttachmentPoints = obj:HasAttachmentPoints()
```

| Return | Type | Notes |
|---|---|---|
| `hasAttachmentPoints` | `bool` |  |

### HasCustomCamera

**Versions:** all flavors `[FRETM]`

```lua
hasCustomCamera = obj:HasCustomCamera()
```

| Return | Type | Notes |
|---|---|---|
| `hasCustomCamera` | `bool` |  |

### IsUsingModelCenterToTransform

**Versions:** all flavors `[FRETM]`

```lua
useCenter = obj:IsUsingModelCenterToTransform()
```

| Return | Type | Notes |
|---|---|---|
| `useCenter` | `bool` |  |

### MakeCurrentCameraCustom

**Versions:** all flavors `[FRETM]`

```lua
obj:MakeCurrentCameraCustom()
```

### ReplaceIconTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:ReplaceIconTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCamera

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCamera(cameraIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `cameraIndex` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCameraDistance

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCameraDistance(distance)
```

| Argument | Type | Notes |
|---|---|---|
| `distance` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCameraFacing

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCameraFacing(radians)
```

| Argument | Type | Notes |
|---|---|---|
| `radians` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCameraPosition

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCameraPosition(positionX, positionY, positionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCameraRoll

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCameraRoll(radians)
```

| Argument | Type | Notes |
|---|---|---|
| `radians` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCameraTarget

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCameraTarget(targetX, targetY, targetZ)
```

| Argument | Type | Notes |
|---|---|---|
| `targetX` | `number` |  |
| `targetY` | `number` |  |
| `targetZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCustomCamera

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCustomCamera(cameraIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `cameraIndex` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetDesaturation

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDesaturation(strength)
```

| Argument | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFacing

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFacing(facing)
```

| Argument | Type | Notes |
|---|---|---|
| `facing` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFogColor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFogColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFogFar

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFogFar(fogFar)
```

| Argument | Type | Notes |
|---|---|---|
| `fogFar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFogNear

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFogNear(fogNear)
```

| Argument | Type | Notes |
|---|---|---|
| `fogNear` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetGlow

**Versions:** all flavors `[FRETM]`

```lua
obj:SetGlow(glow)
```

| Argument | Type | Notes |
|---|---|---|
| `glow` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetGradientMask

**Versions:** all flavors `[FRETM]`

```lua
obj:SetGradientMask(grad0, grad1, grad2, grad3)
```

| Argument | Type | Notes |
|---|---|---|
| `grad0` | `number` |  |
| `grad1` | `number` |  |
| `grad2` | `number` |  |
| `grad3` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetLight

**Versions:** all flavors `[FRETM]`

```lua
obj:SetLight(enabled, light)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |
| `light` | [`ModelLight`](SharedScriptObjectModelLight.md#modellight) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetModel

**Versions:** all flavors `[FRETM]`

```lua
obj:SetModel(asset, noMip)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `ModelAsset` |  |
| `noMip` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetModelAlpha

**Versions:** all flavors `[FRETM]`

```lua
obj:SetModelAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetModelDrawLayer

**Versions:** all flavors `[FRETM]`

```lua
obj:SetModelDrawLayer(layer)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetModelScale

**Versions:** all flavors `[FRETM]`

```lua
obj:SetModelScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetParticlesEnabled

**Versions:** all flavors `[FRETM]`

```lua
obj:SetParticlesEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPaused

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPaused(paused)
```

| Argument | Type | Notes |
|---|---|---|
| `paused` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPitch

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPitch(pitch)
```

| Argument | Type | Notes |
|---|---|---|
| `pitch` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPosition

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPosition(positionX, positionY, positionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRoll

**Versions:** all flavors `[FRETM]`

```lua
obj:SetRoll(roll)
```

| Argument | Type | Notes |
|---|---|---|
| `roll` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSequence

**Versions:** all flavors `[FRETM]`

```lua
obj:SetSequence(sequence)
```

| Argument | Type | Notes |
|---|---|---|
| `sequence` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSequenceTime

**Versions:** all flavors `[FRETM]`

```lua
obj:SetSequenceTime(sequence, timeOffset)
```

| Argument | Type | Notes |
|---|---|---|
| `sequence` | `number` |  |
| `timeOffset` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetShadowEffect

**Versions:** all flavors `[FRETM]`

```lua
obj:SetShadowEffect(strength)
```

| Argument | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTransform

**Versions:** all flavors `[FRETM]`

```lua
obj:SetTransform(translation?, rotation?, scale?)
```

| Argument | Type | Notes |
|---|---|---|
| `translation` | `vector3 (Vector3DMixin)?` |  |
| `rotation` | `vector3 (Vector3DMixin)?` |  |
| `scale` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUseGBuffer

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUseGBuffer(useGBuffer)
```

| Argument | Type | Notes |
|---|---|---|
| `useGBuffer` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### SetViewInsets

**Versions:** all flavors `[FRETM]`

```lua
obj:SetViewInsets(left, right, top, bottom)
```

| Argument | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetViewTranslation

**Versions:** all flavors `[FRETM]`

```lua
obj:SetViewTranslation(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### TransformCameraSpaceToModelSpace

**Versions:** all flavors `[FRETM]`

```lua
modelPosition = obj:TransformCameraSpaceToModelSpace(cameraPosition)
```

| Argument | Type | Notes |
|---|---|---|
| `cameraPosition` | `vector3 (Vector3DMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `modelPosition` | `vector3 (Vector3DMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UseModelCenterToTransform

**Versions:** all flavors `[FRETM]`

```lua
obj:UseModelCenterToTransform(useCenter)
```

| Argument | Type | Notes |
|---|---|---|
| `useCenter` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
