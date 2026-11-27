# FrameAPICharacterModelBase

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPICharacterModelBase
- **Source file(s):** `FrameAPICharacterModelBaseDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ApplySpellVisualKit](#objapplyspellvisualkit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanSetUnit](#objcansetunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FreezeAnimation](#objfreezeanimation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDisplayInfo](#objgetdisplayinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDoBlend](#objgetdoblend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetKeepModelOnHide](#objgetkeepmodelonhide) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasAnimation](#objhasanimation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayAnimKit](#objplayanimkit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RefreshCamera](#objrefreshcamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RefreshUnit](#objrefreshunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAnimation](#objsetanimation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetBarberShopAlternateForm](#objsetbarbershopalternateform) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCamDistanceScale](#objsetcamdistancescale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCreature](#objsetcreature) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDisplayInfo](#objsetdisplayinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDoBlend](#objsetdoblend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetItem](#objsetitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetItemAppearance](#objsetitemappearance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetKeepModelOnHide](#objsetkeepmodelonhide) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPortraitZoom](#objsetportraitzoom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRotation](#objsetrotation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUnit](#objsetunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StopAnimKit](#objstopanimkit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ZeroCachedCenterXY](#objzerocachedcenterxy) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ApplySpellVisualKit

**Versions:** all flavors `[FRETM]`

```lua
obj:ApplySpellVisualKit(spellVisualKitID, oneShot)
```

| Argument | Type | Notes |
|---|---|---|
| `spellVisualKitID` | `number` |  |
| `oneShot` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### CanSetUnit

**Versions:** all flavors `[FRETM]`

```lua
obj:CanSetUnit(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FreezeAnimation

**Versions:** all flavors `[FRETM]`

```lua
obj:FreezeAnimation(anim, variation, frame)
```

| Argument | Type | Notes |
|---|---|---|
| `anim` | `AnimationDataEnum` |  |
| `variation` | `number` |  |
| `frame` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetDisplayInfo

**Versions:** all flavors `[FRETM]`

```lua
displayID = obj:GetDisplayInfo()
```

| Return | Type | Notes |
|---|---|---|
| `displayID` | `number` |  |

### GetDoBlend

**Versions:** all flavors `[FRETM]`

```lua
doBlend = obj:GetDoBlend()
```

| Return | Type | Notes |
|---|---|---|
| `doBlend` | `bool` |  |

### GetKeepModelOnHide

**Versions:** all flavors `[FRETM]`

```lua
keepModelOnHide = obj:GetKeepModelOnHide()
```

| Return | Type | Notes |
|---|---|---|
| `keepModelOnHide` | `bool` |  |

### HasAnimation

**Versions:** all flavors `[FRETM]`

```lua
hasAnimation = obj:HasAnimation(anim)
```

| Argument | Type | Notes |
|---|---|---|
| `anim` | `AnimationDataEnum` |  |

| Return | Type | Notes |
|---|---|---|
| `hasAnimation` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### PlayAnimKit

**Versions:** all flavors `[FRETM]`

```lua
obj:PlayAnimKit(animKit, loop)
```

| Argument | Type | Notes |
|---|---|---|
| `animKit` | `number` |  |
| `loop` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### RefreshCamera

**Versions:** all flavors `[FRETM]`

```lua
obj:RefreshCamera()
```

### RefreshUnit

**Versions:** all flavors `[FRETM]`

```lua
obj:RefreshUnit()
```

### SetAnimation

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAnimation(anim, variation?)
```

| Argument | Type | Notes |
|---|---|---|
| `anim` | `AnimationDataEnum` |  |
| `variation` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetBarberShopAlternateForm

**Versions:** all flavors `[FRETM]`

```lua
obj:SetBarberShopAlternateForm()
```

### SetCamDistanceScale

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCamDistanceScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCreature

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCreature(creatureID, displayID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |
| `displayID` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetDisplayInfo

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDisplayInfo(displayID, mountDisplayID?)
```

| Argument | Type | Notes |
|---|---|---|
| `displayID` | `number` |  |
| `mountDisplayID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetDoBlend

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDoBlend(doBlend)
```

| Argument | Type | Notes |
|---|---|---|
| `doBlend` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetItem

**Versions:** all flavors `[FRETM]`

```lua
obj:SetItem(itemID, appearanceModID?, itemVisualID?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `appearanceModID` | `number?` |  |
| `itemVisualID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetItemAppearance

**Versions:** all flavors `[FRETM]`

```lua
obj:SetItemAppearance(itemAppearanceID, itemVisualID?, itemSubclass?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |
| `itemVisualID` | `number?` |  |
| `itemSubclass` | [`ItemWeaponSubclass?`](ItemConstants.md#itemweaponsubclass) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetKeepModelOnHide

**Versions:** all flavors `[FRETM]`

```lua
obj:SetKeepModelOnHide(keepModelOnHide)
```

| Argument | Type | Notes |
|---|---|---|
| `keepModelOnHide` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPortraitZoom

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPortraitZoom(zoom)
```

| Argument | Type | Notes |
|---|---|---|
| `zoom` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRotation

**Versions:** all flavors `[FRETM]`

```lua
obj:SetRotation(radians, animate)
```

| Argument | Type | Notes |
|---|---|---|
| `radians` | `number` |  |
| `animate` | `bool` | default `True` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUnit

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
success = obj:SetUnit(unit, blend, useNativeForm?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `blend` | `bool` | default `True` |
| `useNativeForm` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresDeclassifiedUnitIdentity`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
success = obj:SetUnit(unit, blend)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `blend` | `bool` | default `True` |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

### StopAnimKit

**Versions:** all flavors `[FRETM]`

```lua
obj:StopAnimKit()
```

### ZeroCachedCenterXY

**Versions:** all flavors `[FRETM]`

```lua
obj:ZeroCachedCenterXY()
```
