# C_PetInfo

- **Present in:** all flavors
- **Namespace:** `C_PetInfo` (functions are called as `C_PetInfo.Name(...)`)
- **Blizzard system name(s):** PetInfo
- **Source file(s):** `PetInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanPetEatItem](#c_petinfocanpeteatitem) | ✓ | ✓ | · | · | · |
| [GetPetFoodTypes](#c_petinfogetpetfoodtypes) | ✓ | ✓ | · | · | · |
| [GetPetHappiness](#c_petinfogetpethappiness) | ✓ | ✓ | · | · | · |
| [GetPetLoyalty](#c_petinfogetpetloyalty) | ✓ | ✓ | · | · | · |
| [GetPetTalentTree](#c_petinfogetpettalenttree) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPetTamersForMap](#c_petinfogetpettamersformap) | ✓ | ✓ | · | · | · |
| [GetPetTrainingPoints](#c_petinfogetpettrainingpoints) | ✓ | ✓ | · | · | · |
| [GetPetUIModelSceneID](#c_petinfogetpetuimodelsceneid) | ✓ | ✓ | · | · | · |
| [GetSpellForPetAction](#c_petinfogetspellforpetaction) | ✓ | ✓ | · | · | · |
| [IsPetActionPassive](#c_petinfoispetactionpassive) | ✓ | ✓ | · | · | · |
| [IsPetOrderMoveToPending](#c_petinfoispetordermovetopending) | ✓ | ✓ | · | · | · |
| [PetAbandon](#c_petinfopetabandon) | ✓ | ✓ | · | · | · |
| [PetAssistMode](#c_petinfopetassistmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PetRename](#c_petinfopetrename) | ✓ | ✓ | · | · | · |

### C_PetInfo.CanPetEatItem

**Versions:** Forever, Retail `[FR---]`

```lua
canEat = C_PetInfo.CanPetEatItem(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canEat` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetInfo.GetPetFoodTypes

**Versions:** Forever, Retail `[FR---]`

```lua
foodTypes = C_PetInfo.GetPetFoodTypes()
```

| Return | Type | Notes |
|---|---|---|
| `foodTypes` | `string[]` |  |

### C_PetInfo.GetPetHappiness

**Versions:** Forever, Retail `[FR---]`

```lua
happiness, damagePercentage, loyaltyRate = C_PetInfo.GetPetHappiness()
```

| Return | Type | Notes |
|---|---|---|
| `happiness` | `number` |  |
| `damagePercentage` | `number` |  |
| `loyaltyRate` | `number` |  |

Flags: `MayReturnNothing`

### C_PetInfo.GetPetLoyalty

**Versions:** Forever, Retail `[FR---]`

```lua
loyaltyName = C_PetInfo.GetPetLoyalty()
```

| Return | Type | Notes |
|---|---|---|
| `loyaltyName` | `string` |  |

Flags: `MayReturnNothing`

### C_PetInfo.GetPetTalentTree

**Versions:** all flavors `[FRETM]`

```lua
talentTreeName = C_PetInfo.GetPetTalentTree()
```

| Return | Type | Notes |
|---|---|---|
| `talentTreeName` | `stringView` |  |

Flags: `MayReturnNothing`

### C_PetInfo.GetPetTamersForMap

**Versions:** Forever, Retail `[FR---]`

```lua
petTamers = C_PetInfo.GetPetTamersForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `petTamers` | [`PetTamerMapInfo[]`](#pettamermapinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetInfo.GetPetTrainingPoints

**Versions:** Forever, Retail `[FR---]`

```lua
totalPoints, usedPoints = C_PetInfo.GetPetTrainingPoints()
```

| Return | Type | Notes |
|---|---|---|
| `totalPoints` | `number` |  |
| `usedPoints` | `number` |  |

### C_PetInfo.GetPetUIModelSceneID

**Versions:** Forever, Retail `[FR---]`

```lua
modelSceneID = C_PetInfo.GetPetUIModelSceneID()
```

| Return | Type | Notes |
|---|---|---|
| `modelSceneID` | `number` |  |

### C_PetInfo.GetSpellForPetAction

**Versions:** Forever, Retail `[FR---]`

```lua
spellID = C_PetInfo.GetSpellForPetAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetInfo.IsPetActionPassive

**Versions:** Forever, Retail `[FR---]`

```lua
isPassive = C_PetInfo.IsPetActionPassive(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isPassive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetInfo.IsPetOrderMoveToPending

**Versions:** Forever, Retail `[FR---]`

```lua
isPetOrderMoveToPending = C_PetInfo.IsPetOrderMoveToPending()
```

| Return | Type | Notes |
|---|---|---|
| `isPetOrderMoveToPending` | `bool` |  |

### C_PetInfo.PetAbandon

**Versions:** Forever, Retail `[FR---]`

```lua
C_PetInfo.PetAbandon(petNumber?)
```

| Argument | Type | Notes |
|---|---|---|
| `petNumber` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetInfo.PetAssistMode

**Versions:** all flavors `[FRETM]`

```lua
C_PetInfo.PetAssistMode()
```

### C_PetInfo.PetRename

**Versions:** Forever, Retail `[FR---]`

```lua
C_PetInfo.PetRename(name, petNumber?, declensions?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `petNumber` | `number?` |  |
| `declensions` | `cstring[]?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [PET_ATTACK_START](#pet_attack_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_ATTACK_STOP](#pet_attack_stop) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BAR_HIDEGRID](#pet_bar_hidegrid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BAR_SHOWGRID](#pet_bar_showgrid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BAR_UPDATE_COOLDOWN](#pet_bar_update_cooldown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_DISMISS_START](#pet_dismiss_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_FORCE_NAME_DECLENSION](#pet_force_name_declension) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_ORDER_MOVE_TO_PENDING_CHANGED](#pet_order_move_to_pending_changed) | ✓ | ✓ | · | · | · |
| [PET_UI_CLOSE](#pet_ui_close) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RAISED_AS_GHOUL](#raised_as_ghoul) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_POSSESS_BAR](#update_possess_bar) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_VEHICLE_ACTIONBAR](#update_vehicle_actionbar) | ✓ | ✓ | ✓ | ✓ | ✓ |

### PET_ATTACK_START

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_ATTACK_STOP

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BAR_HIDEGRID

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BAR_SHOWGRID

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BAR_UPDATE_COOLDOWN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_DISMISS_START

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `delay` | `number` |  |

Flags: `SynchronousEvent`

### PET_FORCE_NAME_DECLENSION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `petNumber` | `number?` |  |
| `declinedName1` | `cstring?` |  |
| `declinedName2` | `cstring?` |  |
| `declinedName3` | `cstring?` |  |
| `declinedName4` | `cstring?` |  |
| `declinedName5` | `cstring?` |  |

Flags: `SynchronousEvent`

### PET_ORDER_MOVE_TO_PENDING_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `isPetOrderMoveToPending` | `bool` |  |

Flags: `SynchronousEvent`

### PET_UI_CLOSE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### RAISED_AS_GHOUL

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_POSSESS_BAR

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_VEHICLE_ACTIONBAR

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### PetTamerMapInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `atlasName` | `string?` |  |
| `textureIndex` | `number?` |  |
