# SpecializationShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SpecializationShared
- **Source file(s):** `SpecializationSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetSpecializationInfoForClassID](#getspecializationinfoforclassid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpecializationInfoForSpecID](#getspecializationinfoforspecid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpecializationNameForSpecID](#getspecializationnameforspecid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpecializationSystem](#getspecializationsystem) | ✓ | ✓ | ✓ | ✓ | · |
| [HasLootSpecializations](#haslootspecializations) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetSpecializationInfoForClassID

**Versions:** all flavors `[FRETM]`

```lua
id, name, description, icon, role, recommended, allowedForBoost, masterySpell1, masterySpell2 = GetSpecializationInfoForClassID(classID, index, gender?)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |
| `index` | `luaIndex` |  |
| `gender` | [`UnitSex?`](UnitSexConstants.md#unitsex) |  |

| Return | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `description` | `string` |  |
| `icon` | `fileID` |  |
| `role` | `cstring` |  |
| `recommended` | `bool` |  |
| `allowedForBoost` | `bool` |  |
| `masterySpell1` | `number?` |  |
| `masterySpell2` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetSpecializationInfoForSpecID

**Versions:** all flavors `[FRETM]`

```lua
id, name, description, icon, role, recommended, allowedForBoost, masterySpell1, masterySpell2 = GetSpecializationInfoForSpecID(specID, gender?)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `gender` | [`UnitSex?`](UnitSexConstants.md#unitsex) |  |

| Return | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `description` | `string` |  |
| `icon` | `fileID` |  |
| `role` | `cstring` |  |
| `recommended` | `bool` |  |
| `allowedForBoost` | `bool` |  |
| `masterySpell1` | `number?` |  |
| `masterySpell2` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetSpecializationNameForSpecID

**Versions:** all flavors `[FRETM]`

```lua
name = GetSpecializationNameForSpecID(specID, gender?)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `gender` | [`UnitSex?`](UnitSexConstants.md#unitsex) |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetSpecializationSystem

**Versions:** Forever, Retail, Era, TBC `[FRET-]`

```lua
system = GetSpecializationSystem()
```

| Return | Type | Notes |
|---|---|---|
| `system` | [`SpecializationSystem`](#specializationsystem) |  |

### HasLootSpecializations

**Versions:** all flavors `[FRETM]`

```lua
hasLootSpecializations = HasLootSpecializations()
```

| Return | Type | Notes |
|---|---|---|
| `hasLootSpecializations` | `bool` |  |

## Types (enums, structures, constants)

### SpecializationInfoResult

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `description` | `string` |  |
| `icon` | `fileID` |  |
| `role` | `cstring` |  |
| `recommended` | `bool` |  |
| `allowedForBoost` | `bool` |  |
| `masterySpell1` | `number?` |  |
| `masterySpell2` | `number?` |  |

### SpecializationSystem

Lua: `Enum.SpecializationSystem`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `TalentTab` | 0 |
| `ChrSpecialization` | 1 |
