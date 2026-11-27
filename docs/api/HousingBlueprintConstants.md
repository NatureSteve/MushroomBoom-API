# HousingBlueprintConstants

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** HousingBlueprintConstants
- **Source file(s):** `HousingBlueprintConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### HousingBlueprintBudgetEntry

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `budgetType` | [`HousingBudgetType`](PlayerHousingConstants.md#housingbudgettype) |  |
| `cost` | `number` |  |
| `max` | `number?` | Will be nil if there is no target house or information for it is unavailable |
| `current` | `number?` | Will be nil if there is no target house or information for it is unavailable |

### HousingBlueprintBudgetInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `exteriorBudgets` | [`HousingBlueprintBudgetEntry[]`](#housingblueprintbudgetentry) | Map of budget type to budget entry |
| `interiorBudgets` | [`HousingBlueprintBudgetEntry[]`](#housingblueprintbudgetentry) | Map of budget type to budget entry |

### HousingBlueprintCollection

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `groups` | [`HousingBlueprintGroup[]`](#housingblueprintgroup) |  |

> List of Blueprints, separated into like groups
### HousingBlueprintContentEntry

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `contentType` | [`HousingBlueprintContentType`](#housingblueprintcontenttype) |  |
| `recordID` | `number` |  |
| `name` | `string` |  |
| `total` | `number` | default `0`; Total instances of the object contained within or required by the Blueprint |
| `numMissing` | `number` | default `0`; The number of instances of this item that the player doesn't own, or have unlocked, or have available for use (depending on the type of content) |
| `invalid` | `bool` | default `False`; True for content that isn't valid for use whether it's owned or not, for example exterior types of the opposite faction than the house's neighborhood |
| `tooltip` | `string?` |  |

> A single specific object that makes up a Blueprint's contents
### HousingBlueprintContentGroup

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `contentType` | [`HousingBlueprintContentType`](#housingblueprintcontenttype) |  |
| `entries` | [`HousingBlueprintContentEntry[]`](#housingblueprintcontententry) |  |

> Group of entries of one specific type of object within a Blueprint
### HousingBlueprintContentInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `shareCode` | `string` |  |
| `targetHouseGUID` | `WOWGUID?` |  |
| `budgetInfo` | [`HousingBlueprintBudgetInfo`](#housingblueprintbudgetinfo) |  |
| `contentGroups` | [`HousingBlueprintContentGroup[]`](#housingblueprintcontentgroup) |  |
| `unmetRequirementFlags` | [`HousingBlueprintUnmetRequirementFlags`](#housingblueprintunmetrequirementflags) |  |
| `blockingRequirementFlags` | [`HousingBlueprintUnmetRequirementFlags`](#housingblueprintunmetrequirementflags) |  |

### HousingBlueprintContentType

Lua: `Enum.HousingBlueprintContentType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `HouseType` | 1 |
| `Room` | 2 |
| `Decor` | 3 |
| `Dye` | 4 |
| `Fixture` | 5 |
| `Other` | 6 |

### HousingBlueprintGroup

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `entries` | [`HousingBlueprintInfo[]`](#housingblueprintinfo) |  |

> Group of Blueprints of the same or similar types
### HousingBlueprintInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `blueprintID` | `BigUInteger` |  |
| `shareCode` | `string` |  |
| `name` | `string` |  |
| `blueprintType` | [`HousingBlueprintType`](PlayerHousingConstants.md#housingblueprinttype) |  |
| `creationTime` | `time_t` |  |
| `isAutoSave` | `bool` | True if this blueprint is an automatically saved backup, rather than a manually player-saved blueprint |

> List of entries of one specific type of object within a Blueprint
### HousingBlueprintUnmetRequirementFlags

Lua: `Enum.HousingBlueprintUnmetRequirementFlags`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `InsufficientBudget` | 1 |
| `MissingRoom` | 2 |
| `MissingFixture` | 4 |
| `MissingDecor` | 8 |
| `MissingDye` | 16 |
| `MismatchedExteriorFaction` | 32 |
| `HouseTypeLocked` | 64 |
| `HouseSizeLocked` | 128 |
