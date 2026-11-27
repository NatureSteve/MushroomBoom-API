# C_NamePlateManager

- **Present in:** all flavors
- **Namespace:** `C_NamePlateManager` (functions are called as `C_NamePlateManager.Name(...)`)
- **Blizzard system name(s):** NamePlateManager
- **Source file(s):** `NamePlateManagerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetNamePlateHitTestInsets](#c_nameplatemanagergetnameplatehittestinsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsNamePlateUnitBehindCamera](#c_nameplatemanagerisnameplateunitbehindcamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetNamePlateHitTestInsets](#c_nameplatemanagersetnameplatehittestinsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetNamePlateSimplified](#c_nameplatemanagersetnameplatesimplified) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_NamePlateManager.GetNamePlateHitTestInsets

**Versions:** all flavors `[FRETM]`

```lua
left, right, top, bottom = C_NamePlateManager.GetNamePlateHitTestInsets(type)
```

> Returns the values used to adjust the hit testing area for nameplates.

| Argument | Type | Notes |
|---|---|---|
| `type` | [`NamePlateType`](NamePlateConstants.md#nameplatetype) |  |

| Return | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NamePlateManager.IsNamePlateUnitBehindCamera

**Versions:** all flavors `[FRETM]`

```lua
isBehindCamera = C_NamePlateManager.IsNamePlateUnitBehindCamera(unitToken)
```

> Returns whether the unit to which the nameplate is attached is behind the player's camera.

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenNamePlate` |  |

| Return | Type | Notes |
|---|---|---|
| `isBehindCamera` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NamePlateManager.SetNamePlateHitTestInsets

**Versions:** all flavors `[FRETM]`

```lua
C_NamePlateManager.SetNamePlateHitTestInsets(type, left, right, top, bottom)
```

> Provide values to adjust the hit testing area for nameplates. Positive values will decrease the hit test area, negative values will increase it. Note that all hit testing is clamped to the bounds of the nameplate and can not be moved outside it.

| Argument | Type | Notes |
|---|---|---|
| `type` | [`NamePlateType`](NamePlateConstants.md#nameplatetype) |  |
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `HasRestrictions`, `SecretArguments=NotAllowed`

### C_NamePlateManager.SetNamePlateSimplified

**Versions:** all flavors `[FRETM]`

```lua
C_NamePlateManager.SetNamePlateSimplified(unitToken, isSimplified)
```

> Set whether the nameplate attached to a unit is considered simplified, which can change the way it's displayed.

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenNamePlate` |  |
| `isSimplified` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [FORBIDDEN_NAME_PLATE_CREATED](#forbidden_name_plate_created) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FORBIDDEN_NAME_PLATE_UNIT_ADDED](#forbidden_name_plate_unit_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FORBIDDEN_NAME_PLATE_UNIT_REMOVED](#forbidden_name_plate_unit_removed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NAME_PLATE_CREATED](#name_plate_created) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NAME_PLATE_UNIT_ADDED](#name_plate_unit_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NAME_PLATE_UNIT_BEHIND_CAMERA_CHANGED](#name_plate_unit_behind_camera_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NAME_PLATE_UNIT_REMOVED](#name_plate_unit_removed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### FORBIDDEN_NAME_PLATE_CREATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `namePlateFrame` | `NamePlateFrame` |  |

Flags: `SynchronousEvent`

### FORBIDDEN_NAME_PLATE_UNIT_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitToken` | [`UnitTokenType`](UnitShared.md#unittokentype) |  |

Flags: `SynchronousEvent`

### FORBIDDEN_NAME_PLATE_UNIT_REMOVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitToken` | [`UnitTokenType`](UnitShared.md#unittokentype) |  |

Flags: `SynchronousEvent`

### NAME_PLATE_CREATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `namePlateFrame` | `NamePlateFrame` |  |

Flags: `SynchronousEvent`

### NAME_PLATE_UNIT_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitToken` | [`UnitTokenType`](UnitShared.md#unittokentype) |  |

Flags: `SynchronousEvent`

### NAME_PLATE_UNIT_BEHIND_CAMERA_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `isBehindCamera` | `bool` |  |

Flags: `SynchronousEvent`

### NAME_PLATE_UNIT_REMOVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitToken` | [`UnitTokenType`](UnitShared.md#unittokentype) |  |

Flags: `SynchronousEvent`
