# HouseExteriorConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** HouseExteriorConstants
- **Source file(s):** `HouseExteriorConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### HouseExteriorSizeOption

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `size` | [`HousingFixtureSize`](PlayerHousingConstants.md#housingfixturesize) |  |
| `name` | `cstring` |  |
| `isLocked` | `bool` |  |

### HouseExteriorSizeOptionsInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `selectedSize` | [`HousingFixtureSize`](PlayerHousingConstants.md#housingfixturesize) |  |
| `options` | [`HouseExteriorSizeOption[]`](#houseexteriorsizeoption) |  |

### HouseExteriorTypeOption

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Era, TBC:**

| Field | Type | Notes |
|---|---|---|
| `houseExteriorTypeID` | `number` |  |
| `name` | `cstring` |  |
| `isLocked` | `bool` |  |
| `isInvalid` | `bool` |  |
| `reasonString` | `cstring` |  |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `houseExteriorTypeID` | `number` |  |
| `name` | `cstring` |  |
| `isLocked` | `bool` |  |
| `isInvalid` | `bool` |  |
| `reasonString` | `cstring` |  |
| `onSelectSoundKitID` | `number?` | If set, a unique custom sound to play when selecting the house type instead of the default sound |

**In MoP:**

| Field | Type | Notes |
|---|---|---|
| `houseExteriorTypeID` | `number` |  |
| `name` | `cstring` |  |
| `isLocked` | `bool` |  |
| `lockReasonString` | `cstring` |  |

### HouseExteriorTypeOptionsInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `selectedExteriorType` | `number` |  |
| `options` | [`HouseExteriorTypeOption[]`](#houseexteriortypeoption) |  |

### HousingCoreFixtureInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `selectedVariantFixtureID` | `number` | For fixtures that are variants, the id of specific selected variant; If fixture has no variants, will be the same id as selectedStyleFixtureID |
| `selectedStyleFixtureID` | `number` | For fixtures that are variants, the id of their specific base style fixture; If fixture has no variants, will be the same id as selectedVariantFixtureID |
| `currentStyleVariantOptions` | [`HousingFixtureOption[]`](#housingfixtureoption) | Fixtures that are variants of the same style as the selected (meaning they all share the same hooks); Includes the currently selected fixture |
| `styleOptions` | [`HousingFixtureOption[]`](#housingfixtureoption) | Fixtures that are different styles for this type and size of fixture (swapping will clear all hooks); Includes the currently selected fixture |

### HousingFixtureOption

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail, Era, TBC:**

| Field | Type | Notes |
|---|---|---|
| `fixtureID` | `number` |  |
| `name` | `cstring` |  |
| `typeID` | `number` |  |
| `typeName` | `cstring` |  |
| `isLocked` | `bool` |  |
| `isInvalid` | `bool` |  |
| `reasonString` | `cstring` |  |
| `colorID` | `number` |  |

**In MoP:**

| Field | Type | Notes |
|---|---|---|
| `fixtureID` | `number` |  |
| `name` | `cstring` |  |
| `typeID` | `number` |  |
| `typeName` | `cstring` |  |
| `isLocked` | `bool` |  |
| `lockReasonString` | `cstring` |  |
| `colorID` | `number` |  |

### HousingFixturePointInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ownerHash` | `number` |  |
| `selectedFixtureID` | `number?` |  |
| `fixtureOptions` | [`HousingFixtureOption[]`](#housingfixtureoption) |  |
| `canSelectionBeRemoved` | `bool` |  |
