# C_BarberShop

- **Present in:** all flavors
- **Namespace:** `C_BarberShop` (functions are called as `C_BarberShop.Name(...)`)
- **Blizzard system name(s):** BarberShop
- **Source file(s):** `BarberShopDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ApplyCustomizationChoices](#c_barbershopapplycustomizationchoices) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Cancel](#c_barbershopcancel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearPreviewChoices](#c_barbershopclearpreviewchoices) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CycleCharCustomization](#c_barbershopcyclecharcustomization) | · | · | ✓ | ✓ | ✓ |
| [GetAvailableCustomizations](#c_barbershopgetavailablecustomizations) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBarbersChoiceCost](#c_barbershopgetbarberschoicecost) | · | · | ✓ | ✓ | ✓ |
| [GetCurrentCameraZoom](#c_barbershopgetcurrentcamerazoom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentCharacterData](#c_barbershopgetcurrentcharacterdata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentCost](#c_barbershopgetcurrentcost) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCustomizationTypeInfo](#c_barbershopgetcustomizationtypeinfo) | · | · | ✓ | ✓ | ✓ |
| [GetViewingChrModel](#c_barbershopgetviewingchrmodel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasAlteredForm](#c_barbershophasalteredform) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasAnyChanges](#c_barbershophasanychanges) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasCustomizationFeature](#c_barbershophascustomizationfeature) | ✓ | ✓ | · | · | · |
| [IsValidCustomizationType](#c_barbershopisvalidcustomizationtype) | · | · | ✓ | ✓ | ✓ |
| [IsViewingAlteredForm](#c_barbershopisviewingalteredform) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsViewingNativeSex](#c_barbershopisviewingnativesex) | · | · | ✓ | ✓ | ✓ |
| [IsViewingVisibleSex](#c_barbershopisviewingvisiblesex) | · | · | ✓ | ✓ | ✓ |
| [MarkCustomizationChoiceAsSeen](#c_barbershopmarkcustomizationchoiceasseen) | ✓ | ✓ | · | · | · |
| [MarkCustomizationOptionAsSeen](#c_barbershopmarkcustomizationoptionasseen) | ✓ | ✓ | · | · | · |
| [PreviewCustomizationChoice](#c_barbershoppreviewcustomizationchoice) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RandomizeCustomizationChoices](#c_barbershoprandomizecustomizationchoices) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetCameraRotation](#c_barbershopresetcamerarotation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetCustomizationChoices](#c_barbershopresetcustomizationchoices) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RotateCamera](#c_barbershoprotatecamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SaveSeenChoices](#c_barbershopsaveseenchoices) | ✓ | ✓ | · | · | · |
| [SetCameraDistanceOffset](#c_barbershopsetcameradistanceoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCameraZoomLevel](#c_barbershopsetcamerazoomlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCustomizationChoice](#c_barbershopsetcustomizationchoice) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetModelDressState](#c_barbershopsetmodeldressstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPortraitTexture](#c_barbershopsetportraittexture) | · | · | ✓ | ✓ | ✓ |
| [SetSelectedSex](#c_barbershopsetselectedsex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetViewingAlteredForm](#c_barbershopsetviewingalteredform) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetViewingChrModel](#c_barbershopsetviewingchrmodel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetViewingShapeshiftForm](#c_barbershopsetviewingshapeshiftform) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ZoomCamera](#c_barbershopzoomcamera) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_BarberShop.ApplyCustomizationChoices

**Versions:** all flavors `[FRETM]`

```lua
success = C_BarberShop.ApplyCustomizationChoices()
```

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

### C_BarberShop.Cancel

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.Cancel()
```

### C_BarberShop.ClearPreviewChoices

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.ClearPreviewChoices(clearSavedChoices)
```

| Argument | Type | Notes |
|---|---|---|
| `clearSavedChoices` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.CycleCharCustomization

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_BarberShop.CycleCharCustomization(type, forward)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`CharCustomizationType`](CharacterCustomizationShared.md#charcustomizationtype) |  |
| `forward` | `bool` |  |

### C_BarberShop.GetAvailableCustomizations

**Versions:** all flavors `[FRETM]`

```lua
categories = C_BarberShop.GetAvailableCustomizations()
```

| Return | Type | Notes |
|---|---|---|
| `categories` | [`CharCustomizationCategory[]`](CharacterCustomizationShared.md#charcustomizationcategory) |  |

Flags: `MayReturnNothing`

### C_BarberShop.GetBarbersChoiceCost

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
cost = C_BarberShop.GetBarbersChoiceCost()
```

| Return | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

### C_BarberShop.GetCurrentCameraZoom

**Versions:** all flavors `[FRETM]`

```lua
zoomLevel = C_BarberShop.GetCurrentCameraZoom()
```

| Return | Type | Notes |
|---|---|---|
| `zoomLevel` | `number` |  |

### C_BarberShop.GetCurrentCharacterData

**Versions:** all flavors `[FRETM]`

```lua
characterData = C_BarberShop.GetCurrentCharacterData()
```

| Return | Type | Notes |
|---|---|---|
| `characterData` | [`PlayerInfoCharacterData`](PlayerInfoShared.md#playerinfocharacterdata) |  |

Flags: `MayReturnNothing`

### C_BarberShop.GetCurrentCost

**Versions:** all flavors `[FRETM]`

```lua
cost = C_BarberShop.GetCurrentCost()
```

| Return | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

### C_BarberShop.GetCustomizationTypeInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
customizationName, name, isCurrent = C_BarberShop.GetCustomizationTypeInfo(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`CharCustomizationType`](CharacterCustomizationShared.md#charcustomizationtype) |  |

| Return | Type | Notes |
|---|---|---|
| `customizationName` | `cstring` |  |
| `name` | `cstring` |  |
| `isCurrent` | `bool` |  |

### C_BarberShop.GetViewingChrModel

**Versions:** all flavors `[FRETM]`

```lua
chrModelID = C_BarberShop.GetViewingChrModel()
```

| Return | Type | Notes |
|---|---|---|
| `chrModelID` | `number?` |  |

### C_BarberShop.HasAlteredForm

**Versions:** all flavors `[FRETM]`

```lua
hasAlteredForm = C_BarberShop.HasAlteredForm()
```

| Return | Type | Notes |
|---|---|---|
| `hasAlteredForm` | `bool` |  |

### C_BarberShop.HasAnyChanges

**Versions:** all flavors `[FRETM]`

```lua
hasChanges = C_BarberShop.HasAnyChanges()
```

| Return | Type | Notes |
|---|---|---|
| `hasChanges` | `bool` |  |

### C_BarberShop.HasCustomizationFeature

**Versions:** Forever, Retail `[FR---]`

```lua
hasCustomizationFeature = C_BarberShop.HasCustomizationFeature(featureMask)
```

| Argument | Type | Notes |
|---|---|---|
| `featureMask` | [`ChrModelFeatureFlags`](CharacterCustomizationShared.md#chrmodelfeatureflags) |  |

| Return | Type | Notes |
|---|---|---|
| `hasCustomizationFeature` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.IsValidCustomizationType

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
isValid = C_BarberShop.IsValidCustomizationType(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`CharCustomizationType`](CharacterCustomizationShared.md#charcustomizationtype) |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

### C_BarberShop.IsViewingAlteredForm

**Versions:** all flavors `[FRETM]`

```lua
isViewingAlteredForm = C_BarberShop.IsViewingAlteredForm()
```

| Return | Type | Notes |
|---|---|---|
| `isViewingAlteredForm` | `bool` |  |

### C_BarberShop.IsViewingNativeSex

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
isNativeSex = C_BarberShop.IsViewingNativeSex()
```

| Return | Type | Notes |
|---|---|---|
| `isNativeSex` | `bool` |  |

### C_BarberShop.IsViewingVisibleSex

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
isVisibleSex = C_BarberShop.IsViewingVisibleSex(sex)
```

| Argument | Type | Notes |
|---|---|---|
| `sex` | [`UnitSex`](UnitSexConstants.md#unitsex) |  |

| Return | Type | Notes |
|---|---|---|
| `isVisibleSex` | `bool` |  |

### C_BarberShop.MarkCustomizationChoiceAsSeen

**Versions:** Forever, Retail `[FR---]`

```lua
C_BarberShop.MarkCustomizationChoiceAsSeen(choiceID)
```

| Argument | Type | Notes |
|---|---|---|
| `choiceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.MarkCustomizationOptionAsSeen

**Versions:** Forever, Retail `[FR---]`

```lua
C_BarberShop.MarkCustomizationOptionAsSeen(optionID)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.PreviewCustomizationChoice

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.PreviewCustomizationChoice(optionID, choiceID)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |
| `choiceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.RandomizeCustomizationChoices

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.RandomizeCustomizationChoices()
```

### C_BarberShop.ResetCameraRotation

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.ResetCameraRotation()
```

### C_BarberShop.ResetCustomizationChoices

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.ResetCustomizationChoices()
```

### C_BarberShop.RotateCamera

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.RotateCamera(diffDegrees)
```

| Argument | Type | Notes |
|---|---|---|
| `diffDegrees` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SaveSeenChoices

**Versions:** Forever, Retail `[FR---]`

```lua
C_BarberShop.SaveSeenChoices()
```

### C_BarberShop.SetCameraDistanceOffset

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.SetCameraDistanceOffset(offset)
```

| Argument | Type | Notes |
|---|---|---|
| `offset` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetCameraZoomLevel

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.SetCameraZoomLevel(zoomLevel, keepCustomZoom?)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomLevel` | `number` |  |
| `keepCustomZoom` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetCustomizationChoice

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.SetCustomizationChoice(optionID, choiceID)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |
| `choiceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetModelDressState

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.SetModelDressState(dressedState)
```

| Argument | Type | Notes |
|---|---|---|
| `dressedState` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetPortraitTexture

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_BarberShop.SetPortraitTexture(texture, raceID, sex)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `raceID` | `number` |  |
| `sex` | [`UnitSex`](UnitSexConstants.md#unitsex) |  |

### C_BarberShop.SetSelectedSex

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.SetSelectedSex(sex)
```

| Argument | Type | Notes |
|---|---|---|
| `sex` | [`UnitSex`](UnitSexConstants.md#unitsex) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetViewingAlteredForm

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.SetViewingAlteredForm(isViewingAlteredForm)
```

| Argument | Type | Notes |
|---|---|---|
| `isViewingAlteredForm` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetViewingChrModel

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.SetViewingChrModel(chrModelID?, spellShapeshiftFormID?)
```

| Argument | Type | Notes |
|---|---|---|
| `chrModelID` | `number?` |  |
| `spellShapeshiftFormID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetViewingShapeshiftForm

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.SetViewingShapeshiftForm(shapeshiftFormID?)
```

| Argument | Type | Notes |
|---|---|---|
| `shapeshiftFormID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.ZoomCamera

**Versions:** all flavors `[FRETM]`

```lua
C_BarberShop.ZoomCamera(zoomAmount)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomAmount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BARBER_SHOP_APPEARANCE_APPLIED](#barber_shop_appearance_applied) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BARBER_SHOP_CAMERA_VALUES_UPDATED](#barber_shop_camera_values_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BARBER_SHOP_CLOSE](#barber_shop_close) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BARBER_SHOP_COST_UPDATE](#barber_shop_cost_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BARBER_SHOP_FORCE_CUSTOMIZATIONS_UPDATE](#barber_shop_force_customizations_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BARBER_SHOP_OPEN](#barber_shop_open) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BARBER_SHOP_RESULT](#barber_shop_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONFIRM_BARBERS_CHOICE](#confirm_barbers_choice) | · | · | ✓ | ✓ | ✓ |

### BARBER_SHOP_APPEARANCE_APPLIED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### BARBER_SHOP_CAMERA_VALUES_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BARBER_SHOP_CLOSE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BARBER_SHOP_COST_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BARBER_SHOP_FORCE_CUSTOMIZATIONS_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BARBER_SHOP_OPEN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BARBER_SHOP_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### CONFIRM_BARBERS_CHOICE

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

Flags: `SynchronousEvent`
