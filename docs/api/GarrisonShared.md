# GarrisonShared

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** GarrisonShared
- **Source file(s):** `GarrisonSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### GarrisonAbilityEffect

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `icon` | `number` |  |
| `factor` | `number` |  |

### GarrisonFollowerAbilityInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `description` | `string` |  |
| `icon` | `number` |  |
| `isTrait` | `bool` |  |
| `isSpecialization` | `bool` |  |
| `temporary` | `bool` |  |
| `category` | `cstring?` |  |
| `counters` | [`GarrisonAbilityEffect[]`](#garrisonabilityeffect) |  |
| `isEmptySlot` | `bool` |  |

### GarrisonTalentCurrencyCostInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `currencyType` | `number` |  |
| `currencyQuantity` | `number` |  |

### GarrisonTalentInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `ability` | [`GarrisonFollowerAbilityInfo`](#garrisonfollowerabilityinfo) |  |
| `name` | `string` |  |
| `icon` | `number` |  |
| `tier` | `number` |  |
| `uiOrder` | `number` |  |
| `type` | `number` |  |
| `prerequisiteTalentID` | `number?` |  |
| `selected` | `bool` |  |
| `researched` | `bool` |  |
| `ignoreTalent` | `bool` |  |
| `researchDuration` | `time_t` |  |
| `startTime` | `time_t` |  |
| `timeRemaining` | `time_t` |  |
| `researchGoldCost` | `number` |  |
| `researchCurrencyCosts` | [`GarrisonTalentCurrencyCostInfo[]`](#garrisontalentcurrencycostinfo) |  |
| `talentAvailability` | [`GarrisonTalentAvailability`](GarrisonConstants.md#garrisontalentavailability) |  |
| `talentRank` | `number` |  |
| `talentMaxRank` | `number` |  |
| `isBeingResearched` | `bool` |  |
| `description` | `string` |  |
| `perkSpellID` | `number` |  |
| `researchDescription` | `string?` |  |
| `playerConditionReason` | `string?` |  |
| `socketInfo` | [`GarrisonTalentSocketInfo`](#garrisontalentsocketinfo) |  |
| `treeID` | `number` |  |

### GarrisonTalentSocketInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `socketType` | `number` |  |
| `socketSubtype` | `number` |  |
| `misc0` | `number` |  |
| `misc1` | `number` |  |

### GarrisonTalentTreeInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |
| `title` | `cstring` |  |
| `textureKit` | `textureKit` |  |
| `talents` | [`GarrisonTalentInfo[]`](#garrisontalentinfo) |  |
| `isClassAgnostic` | `bool` |  |
| `isThemed` | `bool` |  |
| `featureType` | `number` |  |
| `featureSubtype` | `number` |  |
