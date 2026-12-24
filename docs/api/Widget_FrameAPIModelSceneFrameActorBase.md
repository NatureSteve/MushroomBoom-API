# FrameAPIModelSceneFrameActorBase

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPIModelSceneFrameActorBase
- **Source file(s):** `FrameAPIModelSceneFrameActorBaseDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearModel](#objclearmodel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveBoundingBox](#objgetactiveboundingbox) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAlpha](#objgetalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAnimation](#objgetanimation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAnimationBlendOperation](#objgetanimationblendoperation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAnimationVariation](#objgetanimationvariation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDesaturation](#objgetdesaturation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxBoundingBox](#objgetmaxboundingbox) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetModelFileID](#objgetmodelfileid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetModelPath](#objgetmodelpath) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetModelUnitGUID](#objgetmodelunitguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetParticleOverrideScale](#objgetparticleoverridescale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPitch](#objgetpitch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPosition](#objgetposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRoll](#objgetroll) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScale](#objgetscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellVisualKit](#objgetspellvisualkit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetYaw](#objgetyaw) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Hide](#objhide) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsLoaded](#objisloaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPreferringModelCollisionBounds](#objispreferringmodelcollisionbounds) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsShowingFloatingProjectedTextures](#objisshowingfloatingprojectedtextures) | · | ✓ | · | · | · |
| [IsShown](#objisshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsUsingCenterForOrigin](#objisusingcenterfororigin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsVisible](#objisvisible) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayAnimationKit](#objplayanimationkit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAlpha](#objsetalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAnimation](#objsetanimation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAnimationBlendOperation](#objsetanimationblendoperation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDesaturation](#objsetdesaturation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetGradientMask](#objsetgradientmask) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetGradientMaskWithDyes](#objsetgradientmaskwithdyes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetModelByCreatureDisplayID](#objsetmodelbycreaturedisplayid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetModelByFileID](#objsetmodelbyfileid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetModelByPath](#objsetmodelbypath) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetModelByUnit](#objsetmodelbyunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetModelByUnitCreatureDisplayID](#objsetmodelbyunitcreaturedisplayid) | ✓ | ✓ | · | · | · |
| [SetParticleOverrideScale](#objsetparticleoverridescale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPitch](#objsetpitch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPlayerModelFromGlues](#objsetplayermodelfromglues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPosition](#objsetposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPreferModelCollisionBounds](#objsetprefermodelcollisionbounds) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRoll](#objsetroll) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetScale](#objsetscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetShowFloatingProjectedTextures](#objsetshowfloatingprojectedtextures) | · | ✓ | · | · | · |
| [SetShown](#objsetshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSpellVisualKit](#objsetspellvisualkit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUseCenterForOrigin](#objsetusecenterfororigin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetYaw](#objsetyaw) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Show](#objshow) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StopAnimationKit](#objstopanimationkit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TryOn](#objtryon) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ClearModel

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearModel()
```

### GetActiveBoundingBox

**Versions:** all flavors `[FRETM]`

```lua
boxBottom, boxTop = obj:GetActiveBoundingBox()
```

| Return | Type | Notes |
|---|---|---|
| `boxBottom` | `vector3 (Vector3DMixin)` |  |
| `boxTop` | `vector3 (Vector3DMixin)` |  |

### GetAlpha

**Versions:** all flavors `[FRETM]`

```lua
alpha = obj:GetAlpha()
```

| Return | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Alpha']`

### GetAnimation

**Versions:** all flavors `[FRETM]`

```lua
animation = obj:GetAnimation()
```

| Return | Type | Notes |
|---|---|---|
| `animation` | `AnimationDataEnum` |  |

### GetAnimationBlendOperation

**Versions:** all flavors `[FRETM]`

```lua
blendOp = obj:GetAnimationBlendOperation()
```

| Return | Type | Notes |
|---|---|---|
| `blendOp` | [`ModelBlendOperation`](ModelAnimationShared.md#modelblendoperation) |  |

### GetAnimationVariation

**Versions:** all flavors `[FRETM]`

```lua
variation = obj:GetAnimationVariation()
```

| Return | Type | Notes |
|---|---|---|
| `variation` | `number` |  |

### GetDesaturation

**Versions:** all flavors `[FRETM]`

```lua
strength = obj:GetDesaturation()
```

| Return | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

### GetMaxBoundingBox

**Versions:** all flavors `[FRETM]`

```lua
boxBottom, boxTop = obj:GetMaxBoundingBox()
```

| Return | Type | Notes |
|---|---|---|
| `boxBottom` | `vector3 (Vector3DMixin)` |  |
| `boxTop` | `vector3 (Vector3DMixin)` |  |

### GetModelFileID

**Versions:** all flavors `[FRETM]`

```lua
file = obj:GetModelFileID()
```

| Return | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

### GetModelPath

**Versions:** all flavors `[FRETM]`

```lua
path = obj:GetModelPath()
```

| Return | Type | Notes |
|---|---|---|
| `path` | `string` |  |

### GetModelUnitGUID

**Versions:** all flavors `[FRETM]`

```lua
guid = obj:GetModelUnitGUID()
```

| Return | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

### GetParticleOverrideScale

**Versions:** all flavors `[FRETM]`

```lua
scale = obj:GetParticleOverrideScale()
```

| Return | Type | Notes |
|---|---|---|
| `scale` | `number?` |  |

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

### GetScale

**Versions:** all flavors `[FRETM]`

```lua
scale = obj:GetScale()
```

| Return | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

### GetSpellVisualKit

**Versions:** all flavors `[FRETM]`

```lua
spellVisualKitID = obj:GetSpellVisualKit()
```

| Return | Type | Notes |
|---|---|---|
| `spellVisualKitID` | `number` |  |

### GetYaw

**Versions:** all flavors `[FRETM]`

```lua
yaw = obj:GetYaw()
```

| Return | Type | Notes |
|---|---|---|
| `yaw` | `number` |  |

### Hide

**Versions:** all flavors `[FRETM]`

```lua
obj:Hide()
```

### IsLoaded

**Versions:** all flavors `[FRETM]`

```lua
isLoaded = obj:IsLoaded()
```

| Return | Type | Notes |
|---|---|---|
| `isLoaded` | `bool` |  |

### IsPreferringModelCollisionBounds

**Versions:** all flavors `[FRETM]`

```lua
preferringCollisionBounds = obj:IsPreferringModelCollisionBounds()
```

| Return | Type | Notes |
|---|---|---|
| `preferringCollisionBounds` | `bool` |  |

### IsShowingFloatingProjectedTextures

**Versions:** Retail `[-R---]`

```lua
isShowing = obj:IsShowingFloatingProjectedTextures()
```

| Return | Type | Notes |
|---|---|---|
| `isShowing` | `bool` |  |

### IsShown

**Versions:** all flavors `[FRETM]`

```lua
isShown = obj:IsShown()
```

| Return | Type | Notes |
|---|---|---|
| `isShown` | `bool` |  |

### IsUsingCenterForOrigin

**Versions:** all flavors `[FRETM]`

```lua
x, y, z = obj:IsUsingCenterForOrigin()
```

| Return | Type | Notes |
|---|---|---|
| `x` | `bool` |  |
| `y` | `bool` |  |
| `z` | `bool` |  |

### IsVisible

**Versions:** all flavors `[FRETM]`

```lua
isVisible = obj:IsVisible()
```

| Return | Type | Notes |
|---|---|---|
| `isVisible` | `bool` |  |

### PlayAnimationKit

**Versions:** all flavors `[FRETM]`

```lua
obj:PlayAnimationKit(animationKit, isLooping)
```

| Argument | Type | Notes |
|---|---|---|
| `animationKit` | `number` |  |
| `isLooping` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAlpha

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Alpha']`, `SecretArguments=AllowedWhenUntainted`

### SetAnimation

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAnimation(animation, variation?, animSpeed, animOffsetSeconds)
```

| Argument | Type | Notes |
|---|---|---|
| `animation` | `AnimationDataEnum` |  |
| `variation` | `number?` |  |
| `animSpeed` | `number` | default `1` |
| `animOffsetSeconds` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAnimationBlendOperation

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAnimationBlendOperation(blendOp)
```

| Argument | Type | Notes |
|---|---|---|
| `blendOp` | [`ModelBlendOperation`](ModelAnimationShared.md#modelblendoperation) |  |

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

### SetGradientMask

**Versions:** all flavors `[FRETM]`

```lua
obj:SetGradientMask(gradientIndex0, gradientIndex1, gradientIndex2, gradientIndex3)
```

| Argument | Type | Notes |
|---|---|---|
| `gradientIndex0` | `number` |  |
| `gradientIndex1` | `number` |  |
| `gradientIndex2` | `number` |  |
| `gradientIndex3` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetGradientMaskWithDyes

**Versions:** all flavors `[FRETM]`

```lua
obj:SetGradientMaskWithDyes(grad0DyeColorID?, grad1DyeColorID?, grad2DyeColorID?)
```

| Argument | Type | Notes |
|---|---|---|
| `grad0DyeColorID` | `number?` |  |
| `grad1DyeColorID` | `number?` |  |
| `grad2DyeColorID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetModelByCreatureDisplayID

**Versions:** all flavors `[FRETM]`

```lua
success = obj:SetModelByCreatureDisplayID(creatureDisplayID, useActivePlayerCustomizations)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureDisplayID` | `number` |  |
| `useActivePlayerCustomizations` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetModelByFileID

**Versions:** all flavors `[FRETM]`

```lua
success = obj:SetModelByFileID(asset, useMips)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |
| `useMips` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetModelByPath

**Versions:** all flavors `[FRETM]`

```lua
success = obj:SetModelByPath(asset, useMips)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |
| `useMips` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetModelByUnit

**Versions:** all flavors `[FRETM]`

```lua
success = obj:SetModelByUnit(unit, sheatheWeapons, autoDress, hideWeapons, usePlayerNativeForm, holdBowString, customRaceID?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `sheatheWeapons` | `bool` | default `False` |
| `autoDress` | `bool` | default `True` |
| `hideWeapons` | `bool` | default `False` |
| `usePlayerNativeForm` | `bool` | default `True` |
| `holdBowString` | `bool` | default `False` |
| `customRaceID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresDeclassifiedUnitIdentity`, `SecretArguments=AllowedWhenUntainted`

### SetModelByUnitCreatureDisplayID

**Versions:** Forever, Retail `[FR---]`

```lua
success = obj:SetModelByUnitCreatureDisplayID(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetParticleOverrideScale

**Versions:** all flavors `[FRETM]`

```lua
obj:SetParticleOverrideScale(scale?)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number?` |  |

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

### SetPlayerModelFromGlues

**Versions:** all flavors `[FRETM]`

```lua
success = obj:SetPlayerModelFromGlues(characterIndex?, sheatheWeapons, autoDress, hideWeapons, usePlayerNativeForm, customRaceID?)
```

| Argument | Type | Notes |
|---|---|---|
| `characterIndex` | `number?` |  |
| `sheatheWeapons` | `bool` | default `False` |
| `autoDress` | `bool` | default `True` |
| `hideWeapons` | `bool` | default `False` |
| `usePlayerNativeForm` | `bool` | default `True` |
| `customRaceID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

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

### SetPreferModelCollisionBounds

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPreferModelCollisionBounds(preferCollisionBounds)
```

> If true, will try to use the collision bounds of models for sizing and centering. Will fall back to default model bounds if set to False, or if collision bounds are unavailable.

| Argument | Type | Notes |
|---|---|---|
| `preferCollisionBounds` | `bool` |  |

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

### SetScale

**Versions:** all flavors `[FRETM]`

```lua
obj:SetScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetShowFloatingProjectedTextures

**Versions:** Retail `[-R---]`

```lua
obj:SetShowFloatingProjectedTextures(show)
```

| Argument | Type | Notes |
|---|---|---|
| `show` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetShown

**Versions:** all flavors `[FRETM]`

```lua
obj:SetShown(show)
```

| Argument | Type | Notes |
|---|---|---|
| `show` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSpellVisualKit

**Versions:** all flavors `[FRETM]`

```lua
obj:SetSpellVisualKit(spellVisualKitID, oneShot)
```

| Argument | Type | Notes |
|---|---|---|
| `spellVisualKitID` | `number` | default `0` |
| `oneShot` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUseCenterForOrigin

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUseCenterForOrigin(x, y, z)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `bool` | default `False` |
| `y` | `bool` | default `False` |
| `z` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetYaw

**Versions:** all flavors `[FRETM]`

```lua
obj:SetYaw(yaw)
```

| Argument | Type | Notes |
|---|---|---|
| `yaw` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### Show

**Versions:** all flavors `[FRETM]`

```lua
obj:Show()
```

### StopAnimationKit

**Versions:** all flavors `[FRETM]`

```lua
obj:StopAnimationKit()
```

### TryOn

**Versions:** all flavors `[FRETM]`

```lua
reason = obj:TryOn(itemLinkOrItemModifiedAppearanceID, handSlotName?, spellEnchantmentID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLinkOrItemModifiedAppearanceID` | `cstring` |  |
| `handSlotName` | `cstring?` |  |
| `spellEnchantmentID` | `number` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `reason` | [`ItemTryOnReason?`](UIModelInfoShared.md#itemtryonreason) |  |

Flags: `SecretArguments=AllowedWhenUntainted`
