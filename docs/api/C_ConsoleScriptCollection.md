# C_ConsoleScriptCollection

- **Present in:** all flavors
- **Namespace:** `C_ConsoleScriptCollection` (functions are called as `C_ConsoleScriptCollection.Name(...)`)
- **Blizzard system name(s):** ConsoleScriptCollection
- **Source file(s):** `ConsoleScriptCollectionDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCollectionDataByID](#c_consolescriptcollectiongetcollectiondatabyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCollectionDataByTag](#c_consolescriptcollectiongetcollectiondatabytag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetElements](#c_consolescriptcollectiongetelements) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScriptData](#c_consolescriptcollectiongetscriptdata) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_ConsoleScriptCollection.GetCollectionDataByID

**Versions:** all flavors `[FRETM]`

```lua
data = C_ConsoleScriptCollection.GetCollectionDataByID(collectionID)
```

| Argument | Type | Notes |
|---|---|---|
| `collectionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | [`ConsoleScriptCollectionData?`](#consolescriptcollectiondata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ConsoleScriptCollection.GetCollectionDataByTag

**Versions:** all flavors `[FRETM]`

```lua
data = C_ConsoleScriptCollection.GetCollectionDataByTag(collectionTag)
```

| Argument | Type | Notes |
|---|---|---|
| `collectionTag` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | [`ConsoleScriptCollectionData?`](#consolescriptcollectiondata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ConsoleScriptCollection.GetElements

**Versions:** all flavors `[FRETM]`

```lua
elementIDs = C_ConsoleScriptCollection.GetElements(collectionID)
```

| Argument | Type | Notes |
|---|---|---|
| `collectionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `elementIDs` | [`ConsoleScriptCollectionElementData[]`](#consolescriptcollectionelementdata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ConsoleScriptCollection.GetScriptData

**Versions:** all flavors `[FRETM]`

```lua
data = C_ConsoleScriptCollection.GetScriptData(consoleScriptID)
```

| Argument | Type | Notes |
|---|---|---|
| `consoleScriptID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | [`ConsoleScriptData`](#consolescriptdata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### ConsoleScriptCollectionData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `name` | `cstring` |  |

### ConsoleScriptCollectionElementData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `collectionID` | `number?` |  |
| `consoleScriptID` | `number?` |  |

### ConsoleScriptData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `name` | `cstring` |  |
| `help` | `cstring` |  |
| `script` | `cstring` |  |
| `params` | `cstring` |  |
| `isLuaScript` | `bool` |  |

### ConsoleScriptParameter

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |
