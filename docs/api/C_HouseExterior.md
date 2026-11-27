# C_HouseExterior

- **Present in:** all flavors
- **Namespace:** `C_HouseExterior` (functions are called as `C_HouseExterior.Name(...)`)
- **Blizzard system name(s):** HouseExteriorUI
- **Source file(s):** `HouseExteriorUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CancelActiveExteriorEditing](#c_houseexteriorcancelactiveexteriorediting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCoreFixtureOptionsInfo](#c_houseexteriorgetcorefixtureoptionsinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentHouseExteriorSize](#c_houseexteriorgetcurrenthouseexteriorsize) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentHouseExteriorType](#c_houseexteriorgetcurrenthouseexteriortype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHouseExteriorSizeOptions](#c_houseexteriorgethouseexteriorsizeoptions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHouseExteriorTypeOptions](#c_houseexteriorgethouseexteriortypeoptions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSelectedFixturePointInfo](#c_houseexteriorgetselectedfixturepointinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasHoveredFixture](#c_houseexteriorhashoveredfixture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasSelectedFixturePoint](#c_houseexteriorhasselectedfixturepoint) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAnyDecorAttachedToCoreFixture](#c_houseexteriorisanydecorattachedtocorefixture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAnyDecorAttachedToDoor](#c_houseexteriorisanydecorattachedtodoor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAnyDecorAttachedToHouseExterior](#c_houseexteriorisanydecorattachedtohouseexterior) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAnyDecorAttachedToSelectedFixturePoint](#c_houseexteriorisanydecorattachedtoselectedfixturepoint) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsExteriorDecorHidden](#c_houseexteriorisexteriordecorhidden) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveFixtureFromSelectedPoint](#c_houseexteriorremovefixturefromselectedpoint) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SelectCoreFixtureOption](#c_houseexteriorselectcorefixtureoption) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SelectFixtureOption](#c_houseexteriorselectfixtureoption) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetExteriorDecorHidden](#c_houseexteriorsetexteriordecorhidden) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHouseExteriorSize](#c_houseexteriorsethouseexteriorsize) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHouseExteriorType](#c_houseexteriorsethouseexteriortype) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_HouseExterior.CancelActiveExteriorEditing

**Versions:** all flavors `[FRETM]`

```lua
C_HouseExterior.CancelActiveExteriorEditing()
```

> Cancels all in-progress editing of house exterior fixtures, which will deselect any active targets

### C_HouseExterior.GetCoreFixtureOptionsInfo

**Versions:** all flavors `[FRETM]`

```lua
coreFixtureOptionsInfo = C_HouseExterior.GetCoreFixtureOptionsInfo(coreFixtureType)
```

| Argument | Type | Notes |
|---|---|---|
| `coreFixtureType` | [`HousingFixtureType`](PlayerHousingConstants.md#housingfixturetype) |  |

| Return | Type | Notes |
|---|---|---|
| `coreFixtureOptionsInfo` | [`HousingCoreFixtureInfo?`](HouseExteriorConstants.md#housingcorefixtureinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.GetCurrentHouseExteriorSize

**Versions:** all flavors `[FRETM]`

```lua
houseExteriorSize = C_HouseExterior.GetCurrentHouseExteriorSize()
```

| Return | Type | Notes |
|---|---|---|
| `houseExteriorSize` | [`HousingFixtureSize?`](PlayerHousingConstants.md#housingfixturesize) |  |

### C_HouseExterior.GetCurrentHouseExteriorType

**Versions:** all flavors `[FRETM]`

```lua
houseExteriorTypeID, houseExteriorTypeName = C_HouseExterior.GetCurrentHouseExteriorType()
```

| Return | Type | Notes |
|---|---|---|
| `houseExteriorTypeID` | `number?` |  |
| `houseExteriorTypeName` | `cstring?` |  |

### C_HouseExterior.GetHouseExteriorSizeOptions

**Versions:** all flavors `[FRETM]`

```lua
options = C_HouseExterior.GetHouseExteriorSizeOptions()
```

| Return | Type | Notes |
|---|---|---|
| `options` | [`HouseExteriorSizeOptionsInfo?`](HouseExteriorConstants.md#houseexteriorsizeoptionsinfo) |  |

### C_HouseExterior.GetHouseExteriorTypeOptions

**Versions:** all flavors `[FRETM]`

```lua
options = C_HouseExterior.GetHouseExteriorTypeOptions()
```

| Return | Type | Notes |
|---|---|---|
| `options` | [`HouseExteriorTypeOptionsInfo?`](HouseExteriorConstants.md#houseexteriortypeoptionsinfo) |  |

### C_HouseExterior.GetSelectedFixturePointInfo

**Versions:** all flavors `[FRETM]`

```lua
fixturePointInfo = C_HouseExterior.GetSelectedFixturePointInfo()
```

| Return | Type | Notes |
|---|---|---|
| `fixturePointInfo` | [`HousingFixturePointInfo?`](HouseExteriorConstants.md#housingfixturepointinfo) |  |

### C_HouseExterior.HasHoveredFixture

**Versions:** all flavors `[FRETM]`

```lua
anyHoveredFixture = C_HouseExterior.HasHoveredFixture()
```

| Return | Type | Notes |
|---|---|---|
| `anyHoveredFixture` | `bool` |  |

### C_HouseExterior.HasSelectedFixturePoint

**Versions:** all flavors `[FRETM]`

```lua
anySelectedFixturePoint = C_HouseExterior.HasSelectedFixturePoint()
```

| Return | Type | Notes |
|---|---|---|
| `anySelectedFixturePoint` | `bool` |  |

### C_HouseExterior.IsAnyDecorAttachedToCoreFixture

**Versions:** all flavors `[FRETM]`

```lua
anyAttachedDecor = C_HouseExterior.IsAnyDecorAttachedToCoreFixture(coreFixtureType)
```

> Returns true if any decor is attached to the specified core fixture type, OR any child fixtures attached to it; Will also return false if the type provided is not a core fixture type, or if not in Exterior Customization mode on an owned plot

| Argument | Type | Notes |
|---|---|---|
| `coreFixtureType` | [`HousingFixtureType`](PlayerHousingConstants.md#housingfixturetype) |  |

| Return | Type | Notes |
|---|---|---|
| `anyAttachedDecor` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.IsAnyDecorAttachedToDoor

**Versions:** all flavors `[FRETM]`

```lua
anyAttachedDecor = C_HouseExterior.IsAnyDecorAttachedToDoor()
```

> Returns true if any decor is attached to the current House Exterior's door; Will also return false if not in Exterior Customization mode on an owned plot

| Return | Type | Notes |
|---|---|---|
| `anyAttachedDecor` | `bool` |  |

### C_HouseExterior.IsAnyDecorAttachedToHouseExterior

**Versions:** all flavors `[FRETM]`

```lua
anyAttachedDecor = C_HouseExterior.IsAnyDecorAttachedToHouseExterior()
```

> Returns true if any decor is attached to any component of the current House Exterior; Will also return false if not in House Exterior Customization mode on an owned Plot

| Return | Type | Notes |
|---|---|---|
| `anyAttachedDecor` | `bool` |  |

### C_HouseExterior.IsAnyDecorAttachedToSelectedFixturePoint

**Versions:** all flavors `[FRETM]`

```lua
anyAttachedDecor = C_HouseExterior.IsAnyDecorAttachedToSelectedFixturePoint()
```

> Returns true if any decor is attached to the Fixture occupying the currently selected fixture point; Will also return false if no point is currently selected, or if there is currently no Fixture there

| Return | Type | Notes |
|---|---|---|
| `anyAttachedDecor` | `bool` |  |

### C_HouseExterior.IsExteriorDecorHidden

**Versions:** all flavors `[FRETM]`

```lua
decorHidden = C_HouseExterior.IsExteriorDecorHidden()
```

| Return | Type | Notes |
|---|---|---|
| `decorHidden` | `bool` |  |

### C_HouseExterior.RemoveFixtureFromSelectedPoint

**Versions:** all flavors `[FRETM]`

```lua
C_HouseExterior.RemoveFixtureFromSelectedPoint(attachedDecorAction)
```

| Argument | Type | Notes |
|---|---|---|
| `attachedDecorAction` | [`HousingFixtureDecorAction`](PlayerHousingConstants.md#housingfixturedecoraction) | default `Store`; What to do with any decor currently attached to the fixture |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.SelectCoreFixtureOption

**Versions:** all flavors `[FRETM]`

```lua
C_HouseExterior.SelectCoreFixtureOption(fixtureID, attachedDecorAction)
```

| Argument | Type | Notes |
|---|---|---|
| `fixtureID` | `number` |  |
| `attachedDecorAction` | [`HousingFixtureDecorAction`](PlayerHousingConstants.md#housingfixturedecoraction) | default `Store`; What to do with any decor attached to the old core fixture; If the fixture being swapped is a variant (ie recolor) of the existing one, attached decor will always be reparented directly to the new one |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.SelectFixtureOption

**Versions:** all flavors `[FRETM]`

```lua
C_HouseExterior.SelectFixtureOption(fixtureID, attachedDecorAction)
```

| Argument | Type | Notes |
|---|---|---|
| `fixtureID` | `number` |  |
| `attachedDecorAction` | [`HousingFixtureDecorAction`](PlayerHousingConstants.md#housingfixturedecoraction) | default `Store`; If this fixture choice is replacing an existing one that has decor attached, what to do with any decor attached to the old one |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.SetExteriorDecorHidden

**Versions:** all flavors `[FRETM]`

```lua
C_HouseExterior.SetExteriorDecorHidden(decorHidden)
```

| Argument | Type | Notes |
|---|---|---|
| `decorHidden` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.SetHouseExteriorSize

**Versions:** all flavors `[FRETM]`

```lua
C_HouseExterior.SetHouseExteriorSize(size, attachedDecorAction)
```

| Argument | Type | Notes |
|---|---|---|
| `size` | [`HousingFixtureSize`](PlayerHousingConstants.md#housingfixturesize) |  |
| `attachedDecorAction` | [`HousingFixtureDecorAction`](PlayerHousingConstants.md#housingfixturedecoraction) | default `Store`; What to do with decor attached to any of the house's existing exterior components |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.SetHouseExteriorType

**Versions:** all flavors `[FRETM]`

```lua
C_HouseExterior.SetHouseExteriorType(houseExteriorTypeID, attachedDecorAction)
```

| Argument | Type | Notes |
|---|---|---|
| `houseExteriorTypeID` | `number` |  |
| `attachedDecorAction` | [`HousingFixtureDecorAction`](PlayerHousingConstants.md#housingfixturedecoraction) | default `Store`; What to do with decor attached to any of the house's existing exterior components |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HOUSE_EXTERIOR_DECOR_HIDDEN_CHANGED](#house_exterior_decor_hidden_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSE_EXTERIOR_TYPE_UNLOCKED](#house_exterior_type_unlocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_CORE_FIXTURE_CHANGED](#housing_core_fixture_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_FIXTURE_HOVER_CHANGED](#housing_fixture_hover_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_FIXTURE_POINT_FRAMES_RELEASED](#housing_fixture_point_frames_released) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_FIXTURE_POINT_FRAME_ADDED](#housing_fixture_point_frame_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_FIXTURE_POINT_FRAME_RELEASED](#housing_fixture_point_frame_released) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_FIXTURE_POINT_SELECTION_CHANGED](#housing_fixture_point_selection_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_FIXTURE_UNLOCKED](#housing_fixture_unlocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_SET_EXTERIOR_HOUSE_SIZE_RESPONSE](#housing_set_exterior_house_size_response) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_SET_EXTERIOR_HOUSE_TYPE_RESPONSE](#housing_set_exterior_house_type_response) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_SET_FIXTURE_RESPONSE](#housing_set_fixture_response) | ✓ | ✓ | ✓ | ✓ | ✓ |

### HOUSE_EXTERIOR_DECOR_HIDDEN_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isDecorHidden` | `bool` |  |

Flags: `SynchronousEvent`

### HOUSE_EXTERIOR_TYPE_UNLOCKED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `fixtureID` | `number` |  |

Flags: `UniqueEvent`

### HOUSING_CORE_FIXTURE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `coreFixtureType` | [`HousingFixtureType`](PlayerHousingConstants.md#housingfixturetype) |  |

Flags: `UniqueEvent`

### HOUSING_FIXTURE_HOVER_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `anyHovered` | `bool` |  |

Flags: `SynchronousEvent`

### HOUSING_FIXTURE_POINT_FRAMES_RELEASED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSING_FIXTURE_POINT_FRAME_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `pointFrame` | `HousingFixturePointFrame` |  |

Flags: `SynchronousEvent`

### HOUSING_FIXTURE_POINT_FRAME_RELEASED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `pointFrame` | `HousingFixturePointFrame` |  |

Flags: `SynchronousEvent`

### HOUSING_FIXTURE_POINT_SELECTION_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hasSelection` | `bool` |  |

Flags: `SynchronousEvent`

### HOUSING_FIXTURE_UNLOCKED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `fixtureID` | `number` |  |

Flags: `UniqueEvent`

### HOUSING_SET_EXTERIOR_HOUSE_SIZE_RESPONSE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSING_SET_EXTERIOR_HOUSE_TYPE_RESPONSE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSING_SET_FIXTURE_RESPONSE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`
