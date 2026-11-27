# CharacterCustomizationShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CharacterCustomizationShared
- **Source file(s):** `CharacterCustomizationSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CharCustomizationCategory

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `orderIndex` | `number` |  |
| `name` | `cstring` |  |
| `icon` | `textureAtlas` |  |
| `selectedIcon` | `textureAtlas` |  |
| `undressModel` | `bool` |  |
| `subcategory` | `bool` |  |
| `cameraZoomLevel` | `number` |  |
| `cameraDistanceOffset` | `number` |  |
| `spellShapeshiftFormID` | `number?` |  |
| `chrModelID` | `number?` |  |
| `options` | [`CharCustomizationOption[]`](#charcustomizationoption) |  |
| `hasNewChoices` | `bool` |  |
| `needsNativeFormCategory` | `bool` |  |

### CharCustomizationChoice

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `ineligibleChoice` | `bool` |  |
| `isNew` | `bool` |  |
| `swatchColor1` | `colorRGB (ColorMixin)?` |  |
| `swatchColor2` | `colorRGB (ColorMixin)?` |  |
| `soundKit` | `number?` |  |
| `isLocked` | `bool` |  |
| `lockedText` | `string?` |  |

### CharCustomizationConstants

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `CHAR_CUSTOMIZE_CUSTOM_DISPLAY_OPTION_FIRST` | `CharCustomizationType` | `CustomOptionTattoo` |
| `CHAR_CUSTOMIZE_CUSTOM_DISPLAY_OPTION_LAST` | `CharCustomizationType` | `CustomOptionTattooColor` |
| `NUM_CUSTOM_DISPLAY` | `number` | `Constants.CharCustomizationConstants.CHAR_CUSTOMIZE_CUSTOM_DISPLAY_OPTION_LAST - Constants.CharCustomizationConstants.CHAR_CUSTOMIZE_CUSTOM_DISPLAY_OPTION_FIRST + 1` |
| `NAME_RESERVATION_DAYS` | `number` | `30` |

### CharCustomizationOption

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `orderIndex` | `number` |  |
| `optionType` | [`ChrCustomizationOptionType`](#chrcustomizationoptiontype) |  |
| `choices` | [`CharCustomizationChoice[]`](#charcustomizationchoice) |  |
| `currentChoiceIndex` | `luaIndex?` |  |
| `hasNewChoices` | `bool` |  |
| `isSound` | `bool` |  |

### CharCustomizationType

Lua: `Enum.CharCustomizationType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Skin` | 0 |
| `Face` | 1 |
| `Hair` | 2 |
| `HairColor` | 3 |
| `FacialHair` | 4 |
| `CustomOptionTattoo` | 5 |
| `CustomOptionHorn` | 6 |
| `CustomOptionFacewear` | 7 |
| `CustomOptionTattooColor` | 8 |

### ChrCustomizationCategoryFlag

Lua: `Enum.ChrCustomizationCategoryFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `UndressModel` | 1 |
| `Subcategory` | 2 |

### ChrCustomizationOptionType

Lua: `Enum.ChrCustomizationOptionType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Dropdown` | 0 |
| `Checkbox` | 1 |
| `Slider` | 2 |

### ChrModelFeatureFlags

Lua: `Enum.ChrModelFeatureFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Summons` | 1 |
| `Forms` | 2 |
| `Identity` | 4 |
| `Deprecated0` | 8 |
| `Mounts` | 16 |
| `HunterPets` | 32 |
| `Players` | 64 |

### NewCharGear

Lua: `Enum.NewCharGear`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Start` | 0 |
| `Preview` | 1 |
