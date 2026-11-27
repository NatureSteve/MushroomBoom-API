# C_CreatureInfo

- **Present in:** all flavors
- **Namespace:** `C_CreatureInfo` (functions are called as `C_CreatureInfo.Name(...)`)
- **Blizzard system name(s):** CreatureInfo
- **Source file(s):** `CreatureInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetClassInfo](#c_creatureinfogetclassinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCreatureFamilyIDs](#c_creatureinfogetcreaturefamilyids) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCreatureFamilyInfo](#c_creatureinfogetcreaturefamilyinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCreatureID](#c_creatureinfogetcreatureid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCreatureTypeIDs](#c_creatureinfogetcreaturetypeids) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCreatureTypeInfo](#c_creatureinfogetcreaturetypeinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFactionInfo](#c_creatureinfogetfactioninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRaceInfo](#c_creatureinfogetraceinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_CreatureInfo.GetClassInfo

**Versions:** all flavors `[FRETM]`

```lua
classInfo = C_CreatureInfo.GetClassInfo(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `classInfo` | [`ClassInfo?`](#classinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CreatureInfo.GetCreatureFamilyIDs

**Versions:** all flavors `[FRETM]`

```lua
creatureFamilyIDs = C_CreatureInfo.GetCreatureFamilyIDs()
```

| Return | Type | Notes |
|---|---|---|
| `creatureFamilyIDs` | `number[]` |  |

### C_CreatureInfo.GetCreatureFamilyInfo

**Versions:** all flavors `[FRETM]`

```lua
creatureFamilyInfo = C_CreatureInfo.GetCreatureFamilyInfo(creatureFamilyID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureFamilyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `creatureFamilyInfo` | [`CreatureFamilyInfo?`](#creaturefamilyinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CreatureInfo.GetCreatureID

**Versions:** all flavors `[FRETM]`

```lua
creatureID = C_CreatureInfo.GetCreatureID(creatureGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `creatureID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CreatureInfo.GetCreatureTypeIDs

**Versions:** all flavors `[FRETM]`

```lua
creatureTypeIDs = C_CreatureInfo.GetCreatureTypeIDs()
```

| Return | Type | Notes |
|---|---|---|
| `creatureTypeIDs` | `number[]` |  |

### C_CreatureInfo.GetCreatureTypeInfo

**Versions:** all flavors `[FRETM]`

```lua
creatureTypeInfo = C_CreatureInfo.GetCreatureTypeInfo(creatureTypeID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureTypeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `creatureTypeInfo` | [`CreatureTypeInfo?`](#creaturetypeinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CreatureInfo.GetFactionInfo

**Versions:** all flavors `[FRETM]`

```lua
factionInfo = C_CreatureInfo.GetFactionInfo(raceID)
```

| Argument | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `factionInfo` | [`FactionInfo?`](#factioninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CreatureInfo.GetRaceInfo

**Versions:** all flavors `[FRETM]`

```lua
raceInfo = C_CreatureInfo.GetRaceInfo(raceID)
```

| Argument | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `raceInfo` | [`RaceInfo?`](#raceinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### ClassInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `className` | `string` |  |
| `classFile` | `string` |  |
| `classID` | `number` |  |

### CreatureFamilyInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `iconFile` | `fileID?` |  |

### CreatureTypeInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |

### FactionInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `groupTag` | `cstring` |  |

### RaceInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `raceName` | `string` |  |
| `clientFileString` | `string` |  |
| `raceID` | `number` |  |
