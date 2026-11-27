# FrameAPIModelSceneFrameActorBase

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPIModelSceneFrameActorBase
- **Source file(s):** `FrameAPIModelSceneFrameActorBaseDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ClearModel](#objclearmodel) | ✓ | ✓ | ✓ | ✓ |
| [GetActiveBoundingBox](#objgetactiveboundingbox) | ✓ | ✓ | ✓ | ✓ |
| [GetAlpha](#objgetalpha) | ✓ | ✓ | ✓ | ✓ |
| [GetAnimation](#objgetanimation) | ✓ | ✓ | ✓ | ✓ |
| [GetAnimationBlendOperation](#objgetanimationblendoperation) | ✓ | ✓ | ✓ | ✓ |
| [GetAnimationVariation](#objgetanimationvariation) | ✓ | ✓ | ✓ | ✓ |
| [GetDesaturation](#objgetdesaturation) | ✓ | ✓ | ✓ | ✓ |
| [GetMaxBoundingBox](#objgetmaxboundingbox) | ✓ | ✓ | ✓ | ✓ |
| [GetModelFileID](#objgetmodelfileid) | ✓ | ✓ | ✓ | ✓ |
| [GetModelPath](#objgetmodelpath) | ✓ | ✓ | ✓ | ✓ |
| [GetModelUnitGUID](#objgetmodelunitguid) | ✓ | ✓ | ✓ | ✓ |
| [GetParticleOverrideScale](#objgetparticleoverridescale) | ✓ | ✓ | ✓ | ✓ |
| [GetPitch](#objgetpitch) | ✓ | ✓ | ✓ | ✓ |
| [GetPosition](#objgetposition) | ✓ | ✓ | ✓ | ✓ |
| [GetRoll](#objgetroll) | ✓ | ✓ | ✓ | ✓ |
| [GetScale](#objgetscale) | ✓ | ✓ | ✓ | ✓ |
| [GetSpellVisualKit](#objgetspellvisualkit) | ✓ | ✓ | ✓ | ✓ |
| [GetYaw](#objgetyaw) | ✓ | ✓ | ✓ | ✓ |
| [Hide](#objhide) | ✓ | ✓ | ✓ | ✓ |
| [IsLoaded](#objisloaded) | ✓ | ✓ | ✓ | ✓ |
| [IsPreferringModelCollisionBounds](#objispreferringmodelcollisionbounds) | ✓ | ✓ | ✓ | ✓ |
| [IsShown](#objisshown) | ✓ | ✓ | ✓ | ✓ |
| [IsUsingCenterForOrigin](#objisusingcenterfororigin) | ✓ | ✓ | ✓ | ✓ |
| [IsVisible](#objisvisible) | ✓ | ✓ | ✓ | ✓ |
| [PlayAnimationKit](#objplayanimationkit) | ✓ | ✓ | ✓ | ✓ |
| [SetAlpha](#objsetalpha) | ✓ | ✓ | ✓ | ✓ |
| [SetAnimation](#objsetanimation) | ✓ | ✓ | ✓ | ✓ |
| [SetAnimationBlendOperation](#objsetanimationblendoperation) | ✓ | ✓ | ✓ | ✓ |
| [SetDesaturation](#objsetdesaturation) | ✓ | ✓ | ✓ | ✓ |
| [SetGradientMask](#objsetgradientmask) | ✓ | ✓ | ✓ | ✓ |
| [SetGradientMaskWithDyes](#objsetgradientmaskwithdyes) | ✓ | ✓ | ✓ | ✓ |
| [SetModelByCreatureDisplayID](#objsetmodelbycreaturedisplayid) | ✓ | ✓ | ✓ | ✓ |
| [SetModelByFileID](#objsetmodelbyfileid) | ✓ | ✓ | ✓ | ✓ |
| [SetModelByPath](#objsetmodelbypath) | ✓ | ✓ | ✓ | ✓ |
| [SetModelByUnit](#objsetmodelbyunit) | ✓ | ✓ | ✓ | ✓ |
| [SetParticleOverrideScale](#objsetparticleoverridescale) | ✓ | ✓ | ✓ | ✓ |
| [SetPitch](#objsetpitch) | ✓ | ✓ | ✓ | ✓ |
| [SetPlayerModelFromGlues](#objsetplayermodelfromglues) | ✓ | ✓ | ✓ | ✓ |
| [SetPosition](#objsetposition) | ✓ | ✓ | ✓ | ✓ |
| [SetPreferModelCollisionBounds](#objsetprefermodelcollisionbounds) | ✓ | ✓ | ✓ | ✓ |
| [SetRoll](#objsetroll) | ✓ | ✓ | ✓ | ✓ |
| [SetScale](#objsetscale) | ✓ | ✓ | ✓ | ✓ |
| [SetShown](#objsetshown) | ✓ | ✓ | ✓ | ✓ |
| [SetSpellVisualKit](#objsetspellvisualkit) | ✓ | ✓ | ✓ | ✓ |
| [SetUseCenterForOrigin](#objsetusecenterfororigin) | ✓ | ✓ | ✓ | ✓ |
| [SetYaw](#objsetyaw) | ✓ | ✓ | ✓ | ✓ |
| [Show](#objshow) | ✓ | ✓ | ✓ | ✓ |
| [StopAnimationKit](#objstopanimationkit) | ✓ | ✓ | ✓ | ✓ |
| [TryOn](#objtryon) | ✓ | ✓ | ✓ | ✓ |

### ClearModel

**Versions:** all flavors `[RETM]`

```lua
obj:ClearModel()
```

### GetActiveBoundingBox

**Versions:** all flavors `[RETM]`

```lua
boxBottom, boxTop = obj:GetActiveBoundingBox()
```

| Return | Type | Notes |
|---|---|---|
| `boxBottom` | `vector3 (Vector3DMixin)` |  |
| `boxTop` | `vector3 (Vector3DMixin)` |  |

### GetAlpha

**Versions:** all flavors `[RETM]`

```lua
alpha = obj:GetAlpha()
```

| Return | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Alpha']`

### GetAnimation

**Versions:** all flavors `[RETM]`

```lua
animation = obj:GetAnimation()
```

| Return | Type | Notes |
|---|---|---|
| `animation` | `AnimationDataEnum` |  |

### GetAnimationBlendOperation

**Versions:** all flavors `[RETM]`

```lua
blendOp = obj:GetAnimationBlendOperation()
```

| Return | Type | Notes |
|---|---|---|
| `blendOp` | [`ModelBlendOperation`](ModelAnimationShared.md#modelblendoperation) |  |

### GetAnimationVariation

**Versions:** all flavors `[RETM]`

```lua
variation = obj:GetAnimationVariation()
```

| Return | Type | Notes |
|---|---|---|
| `variation` | `number` |  |

### GetDesaturation

**Versions:** all flavors `[RETM]`

```lua
strength = obj:GetDesaturation()
```

| Return | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

### GetMaxBoundingBox

**Versions:** all flavors `[RETM]`

```lua
boxBottom, boxTop = obj:GetMaxBoundingBox()
```

| Return | Type | Notes |
|---|---|---|
| `boxBottom` | `vector3 (Vector3DMixin)` |  |
| `boxTop` | `vector3 (Vector3DMixin)` |  |

### GetModelFileID

**Versions:** all flavors `[RETM]`

```lua
file = obj:GetModelFileID()
```

| Return | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

### GetModelPath

**Versions:** all flavors `[RETM]`

```lua
path = obj:GetModelPath()
```

| Return | Type | Notes |
|---|---|---|
| `path` | `string` |  |

### GetModelUnitGUID

**Versions:** all flavors `[RETM]`

```lua
guid = obj:GetModelUnitGUID()
```

| Return | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

### GetParticleOverrideScale

**Versions:** all flavors `[RETM]`

```lua
scale = obj:GetParticleOverrideScale()
```

| Return | Type | Notes |
|---|---|---|
| `scale` | `number?` |  |

### GetPitch

**Versions:** all flavors `[RETM]`

```lua
pitch = obj:GetPitch()
```

| Return | Type | Notes |
|---|---|---|
| `pitch` | `number` |  |

### GetPosition

**Versions:** all flavors `[RETM]`

```lua
positionX, positionY, positionZ = obj:GetPosition()
```

| Return | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

### GetRoll

**Versions:** all flavors `[RETM]`

```lua
roll = obj:GetRoll()
```

| Return | Type | Notes |
|---|---|---|
| `roll` | `number` |  |

### GetScale

**Versions:** all flavors `[RETM]`

```lua
scale = obj:GetScale()
```

| Return | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

### GetSpellVisualKit

**Versions:** all flavors `[RETM]`

```lua
spellVisualKitID = obj:GetSpellVisualKit()
```

| Return | Type | Notes |
|---|---|---|
| `spellVisualKitID` | `number` |  |

### GetYaw

**Versions:** all flavors `[RETM]`

```lua
yaw = obj:GetYaw()
```

| Return | Type | Notes |
|---|---|---|
| `yaw` | `number` |  |

### Hide

**Versions:** all flavors `[RETM]`

```lua
obj:Hide()
```

### IsLoaded

**Versions:** all flavors `[RETM]`

```lua
isLoaded = obj:IsLoaded()
```

| Return | Type | Notes |
|---|---|---|
| `isLoaded` | `bool` |  |

### IsPreferringModelCollisionBounds

**Versions:** all flavors `[RETM]`

```lua
preferringCollisionBounds = obj:IsPreferringModelCollisionBounds()
```

| Return | Type | Notes |
|---|---|---|
| `preferringCollisionBounds` | `bool` |  |

### IsShown

**Versions:** all flavors `[RETM]`

```lua
isShown = obj:IsShown()
```

| Return | Type | Notes |
|---|---|---|
| `isShown` | `bool` |  |

### IsUsingCenterForOrigin

**Versions:** all flavors `[RETM]`

```lua
x, y, z = obj:IsUsingCenterForOrigin()
```

| Return | Type | Notes |
|---|---|---|
| `x` | `bool` |  |
| `y` | `bool` |  |
| `z` | `bool` |  |

### IsVisible

**Versions:** all flavors `[RETM]`

```lua
isVisible = obj:IsVisible()
```

| Return | Type | Notes |
|---|---|---|
| `isVisible` | `bool` |  |

### PlayAnimationKit

**Versions:** all flavors `[RETM]`

```lua
obj:PlayAnimationKit(animationKit, isLooping)
```

| Argument | Type | Notes |
|---|---|---|
| `animationKit` | `number` |  |
| `isLooping` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAlpha

**Versions:** all flavors `[RETM]`

```lua
obj:SetAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Alpha']`, `SecretArguments=AllowedWhenUntainted`

### SetAnimation

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
obj:SetAnimationBlendOperation(blendOp)
```

| Argument | Type | Notes |
|---|---|---|
| `blendOp` | [`ModelBlendOperation`](ModelAnimationShared.md#modelblendoperation) |  |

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

### SetGradientMask

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

### SetParticleOverrideScale

**Versions:** all flavors `[RETM]`

```lua
obj:SetParticleOverrideScale(scale?)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPitch

**Versions:** all flavors `[RETM]`

```lua
obj:SetPitch(pitch)
```

| Argument | Type | Notes |
|---|---|---|
| `pitch` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPlayerModelFromGlues

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
obj:SetPreferModelCollisionBounds(preferCollisionBounds)
```

> If true, will try to use the collision bounds of models for sizing and centering. Will fall back to default model bounds if set to False, or if collision bounds are unavailable.

| Argument | Type | Notes |
|---|---|---|
| `preferCollisionBounds` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRoll

**Versions:** all flavors `[RETM]`

```lua
obj:SetRoll(roll)
```

| Argument | Type | Notes |
|---|---|---|
| `roll` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetScale

**Versions:** all flavors `[RETM]`

```lua
obj:SetScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetShown

**Versions:** all flavors `[RETM]`

```lua
obj:SetShown(show)
```

| Argument | Type | Notes |
|---|---|---|
| `show` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSpellVisualKit

**Versions:** all flavors `[RETM]`

```lua
obj:SetSpellVisualKit(spellVisualKitID, oneShot)
```

| Argument | Type | Notes |
|---|---|---|
| `spellVisualKitID` | `number` | default `0` |
| `oneShot` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUseCenterForOrigin

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
obj:SetYaw(yaw)
```

| Argument | Type | Notes |
|---|---|---|
| `yaw` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### Show

**Versions:** all flavors `[RETM]`

```lua
obj:Show()
```

### StopAnimationKit

**Versions:** all flavors `[RETM]`

```lua
obj:StopAnimationKit()
```

### TryOn

**Versions:** all flavors `[RETM]`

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
