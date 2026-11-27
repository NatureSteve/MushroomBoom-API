# C_AutoComplete

- **Present in:** all flavors
- **Namespace:** `C_AutoComplete` (functions are called as `C_AutoComplete.Name(...)`)
- **Blizzard system name(s):** AutoComplete
- **Source file(s):** `AutoCompleteDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAutoCompletePresenceID](#c_autocompletegetautocompletepresenceid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAutoCompleteRealms](#c_autocompletegetautocompleterealms) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAutoCompleteResults](#c_autocompletegetautocompleteresults) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRecognizedName](#c_autocompleteisrecognizedname) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_AutoComplete.GetAutoCompletePresenceID

**Versions:** all flavors `[FRETM]`

```lua
presenceID = C_AutoComplete.GetAutoCompletePresenceID(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `presenceID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AutoComplete.GetAutoCompleteRealms

**Versions:** all flavors `[FRETM]`

```lua
realms = C_AutoComplete.GetAutoCompleteRealms()
```

| Return | Type | Notes |
|---|---|---|
| `realms` | `string[]` |  |

### C_AutoComplete.GetAutoCompleteResults

**Versions:** all flavors `[FRETM]`

```lua
results = C_AutoComplete.GetAutoCompleteResults(name, numResults, cursorPosition, allowFullMatch, includeFlags, excludeFlags)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `numResults` | `number` |  |
| `cursorPosition` | `number` |  |
| `allowFullMatch` | `bool` |  |
| `includeFlags` | `number` |  |
| `excludeFlags` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `results` | [`AutoCompleteResult[]`](#autocompleteresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AutoComplete.IsRecognizedName

**Versions:** all flavors `[FRETM]`

```lua
isRecognizedName = C_AutoComplete.IsRecognizedName(name, includeFlags, excludeFlags)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `includeFlags` | `number` |  |
| `excludeFlags` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isRecognizedName` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### AutoCompleteResult

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `priority` | [`AutoCompletePriority`](AutoCompleteShared.md#autocompletepriority) |  |
| `bnetID` | `number` |  |
