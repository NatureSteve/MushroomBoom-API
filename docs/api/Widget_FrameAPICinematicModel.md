# FrameAPICinematicModel

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPICinematicModel
- **Source file(s):** `FrameAPICinematicModelDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [EquipItem](#objequipitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InitializeCamera](#objinitializecamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InitializePanCamera](#objinitializepancamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RefreshCamera](#objrefreshcamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAnimOffset](#objsetanimoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCameraPosition](#objsetcameraposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCameraTarget](#objsetcameratarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCreatureData](#objsetcreaturedata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFacingLeft](#objsetfacingleft) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFadeTimes](#objsetfadetimes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHeightFactor](#objsetheightfactor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetJumpInfo](#objsetjumpinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPanDistance](#objsetpandistance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSpellVisualKit](#objsetspellvisualkit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTargetDistance](#objsettargetdistance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StartPan](#objstartpan) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StopPan](#objstoppan) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnequipItems](#objunequipitems) | ✓ | ✓ | ✓ | ✓ | ✓ |

### EquipItem

**Versions:** all flavors `[FRETM]`

```lua
obj:EquipItem(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### InitializeCamera

**Versions:** all flavors `[FRETM]`

```lua
obj:InitializeCamera(scaleFactor)
```

| Argument | Type | Notes |
|---|---|---|
| `scaleFactor` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### InitializePanCamera

**Versions:** all flavors `[FRETM]`

```lua
obj:InitializePanCamera(scaleFactor)
```

| Argument | Type | Notes |
|---|---|---|
| `scaleFactor` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### RefreshCamera

**Versions:** all flavors `[FRETM]`

```lua
obj:RefreshCamera()
```

### SetAnimOffset

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAnimOffset(offset)
```

| Argument | Type | Notes |
|---|---|---|
| `offset` | `number` |  |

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

### SetCameraTarget

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCameraTarget(positionX, positionY, positionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCreatureData

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCreatureData(creatureID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFacingLeft

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFacingLeft(isFacingLeft)
```

| Argument | Type | Notes |
|---|---|---|
| `isFacingLeft` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFadeTimes

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFadeTimes(fadeInSeconds, fadeOutSeconds)
```

| Argument | Type | Notes |
|---|---|---|
| `fadeInSeconds` | `number` |  |
| `fadeOutSeconds` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetHeightFactor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHeightFactor(factor)
```

| Argument | Type | Notes |
|---|---|---|
| `factor` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetJumpInfo

**Versions:** all flavors `[FRETM]`

```lua
obj:SetJumpInfo(jumpLength, jumpHeight)
```

| Argument | Type | Notes |
|---|---|---|
| `jumpLength` | `number` |  |
| `jumpHeight` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPanDistance

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPanDistance(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSpellVisualKit

**Versions:** all flavors `[FRETM]`

```lua
obj:SetSpellVisualKit(visualKitID)
```

| Argument | Type | Notes |
|---|---|---|
| `visualKitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTargetDistance

**Versions:** all flavors `[FRETM]`

```lua
obj:SetTargetDistance(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### StartPan

**Versions:** all flavors `[FRETM]`

```lua
obj:StartPan(panType, durationSeconds, doFade, visKitID, startPositionScale, speedMultiplier)
```

| Argument | Type | Notes |
|---|---|---|
| `panType` | `luaIndex` |  |
| `durationSeconds` | `number` |  |
| `doFade` | `bool` | default `False` |
| `visKitID` | `number` | default `0` |
| `startPositionScale` | `number` | default `0` |
| `speedMultiplier` | `number` | default `1` |

Flags: `SecretArguments=AllowedWhenUntainted`

### StopPan

**Versions:** all flavors `[FRETM]`

```lua
obj:StopPan()
```

### UnequipItems

**Versions:** all flavors `[FRETM]`

```lua
obj:UnequipItems()
```
