# C_CVar

- **Present in:** all flavors
- **Namespace:** `C_CVar` (functions are called as `C_CVar.Name(...)`)
- **Blizzard system name(s):** CVarScripts
- **Source file(s):** `CVarDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AreCVarsLoaded](#c_cvararecvarsloaded) | ✓ | ✓ | · | · | · |
| [GetCVar](#c_cvargetcvar) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCVarBitfield](#c_cvargetcvarbitfield) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCVarBool](#c_cvargetcvarbool) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCVarDefault](#c_cvargetcvardefault) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCVarInfo](#c_cvargetcvarinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RegisterCVar](#c_cvarregistercvar) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveTempCVar](#c_cvarremovetempcvar) | ✓ | ✓ | · | · | · |
| [ResetTestCVars](#c_cvarresettestcvars) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCVar](#c_cvarsetcvar) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCVarBitfield](#c_cvarsetcvarbitfield) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTempCVar](#c_cvarsettempcvar) | ✓ | ✓ | · | · | · |

### C_CVar.AreCVarsLoaded

**Versions:** Forever, Retail `[FR---]`

```lua
loaded = C_CVar.AreCVarsLoaded()
```

| Return | Type | Notes |
|---|---|---|
| `loaded` | `bool` |  |

### C_CVar.GetCVar

**Versions:** all flavors `[FRETM]`

```lua
value = C_CVar.GetCVar(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `value` | `string?` |  |

Flags: `SecretArguments=NotAllowed`

### C_CVar.GetCVarBitfield

**Versions:** all flavors `[FRETM]`

```lua
value = C_CVar.GetCVarBitfield(name, index)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `value` | `bool?` |  |

Flags: `SecretArguments=NotAllowed`

### C_CVar.GetCVarBool

**Versions:** all flavors `[FRETM]`

```lua
value = C_CVar.GetCVarBool(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `value` | `bool?` |  |

Flags: `SecretArguments=NotAllowed`

### C_CVar.GetCVarDefault

**Versions:** all flavors `[FRETM]`

```lua
defaultValue = C_CVar.GetCVarDefault(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `defaultValue` | `string?` |  |

Flags: `RequiresValidAndPublicCVar`, `SecretArguments=NotAllowed`

### C_CVar.GetCVarInfo

**Versions:** all flavors `[FRETM]`

```lua
value, defaultValue, isStoredServerAccount, isStoredServerCharacter, isLockedFromUser, isSecure, isReadOnly = C_CVar.GetCVarInfo(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `value` | `cstring` |  |
| `defaultValue` | `cstring` |  |
| `isStoredServerAccount` | `bool` |  |
| `isStoredServerCharacter` | `bool` |  |
| `isLockedFromUser` | `bool` |  |
| `isSecure` | `bool` |  |
| `isReadOnly` | `bool` |  |

Flags: `SecretArguments=NotAllowed`

### C_CVar.RegisterCVar

**Versions:** all flavors `[FRETM]`

```lua
C_CVar.RegisterCVar(name, value?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `value` | `cstring?` |  |

Flags: `SecretArguments=NotAllowed`

### C_CVar.RemoveTempCVar

**Versions:** Forever, Retail `[FR---]`

```lua
C_CVar.RemoveTempCVar(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `RequiresValidAndPublicCVar`, `RequiresNonReadOnlyCVar`, `RequiresNonSecureCVar`, `SecretArguments=NotAllowed`

### C_CVar.ResetTestCVars

**Versions:** all flavors `[FRETM]`

```lua
C_CVar.ResetTestCVars()
```

### C_CVar.SetCVar

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
success = C_CVar.SetCVar(name, value?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `value` | `cstring?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresValidAndPublicCVar`, `RequiresNonReadOnlyCVar`, `RequiresNonSecureCVar`, `SecretArguments=NotAllowed`

**Signature in Era, TBC, MoP:**

```lua
success = C_CVar.SetCVar(name, value?, scriptCVar?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `value` | `cstring?` |  |
| `scriptCVar` | `cstring?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `IsValidAndPublic`, `IsNotReadOnly`, `IsNotSecure`

### C_CVar.SetCVarBitfield

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
success = C_CVar.SetCVarBitfield(name, index, value)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `index` | `luaIndex` |  |
| `value` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresValidAndPublicCVar`, `RequiresNonReadOnlyCVar`, `RequiresNonSecureCVar`, `RequiresIndexInRange`, `SecretArguments=NotAllowed`

**Signature in Era, TBC, MoP:**

```lua
success = C_CVar.SetCVarBitfield(name, index, value, scriptCVar?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `index` | `luaIndex` |  |
| `value` | `bool` |  |
| `scriptCVar` | `cstring?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `IsValidAndPublic`, `IsNotReadOnly`, `IsNotSecure`, `IsIndexInRange`

### C_CVar.SetTempCVar

**Versions:** Forever, Retail `[FR---]`

```lua
C_CVar.SetTempCVar(name, value?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `value` | `cstring?` |  |

Flags: `RequiresValidAndPublicCVar`, `RequiresNonReadOnlyCVar`, `RequiresNonSecureCVar`, `SecretArguments=NotAllowed`

## Types (enums, structures, constants)

### CVarInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `value` | `cstring` |  |
| `defaultValue` | `cstring` |  |
| `isStoredServerAccount` | `bool` |  |
| `isStoredServerCharacter` | `bool` |  |
| `isLockedFromUser` | `bool` |  |
| `isSecure` | `bool` |  |
| `isReadOnly` | `bool` |  |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `IsIndexInRange` | Precondition | ReturnNothing | · | · | ✓ | ✓ | ✓ |
| `IsNotReadOnly` | Precondition | ReturnNothing | · | · | ✓ | ✓ | ✓ |
| `IsNotSecure` | Precondition | ReturnNothing | · | · | ✓ | ✓ | ✓ |
| `IsValidAndPublic` | Precondition | ReturnNothing | · | · | ✓ | ✓ | ✓ |
| `RequiresIndexInRange` | Precondition | Error | ✓ | ✓ | · | · | · |
| `RequiresNonReadOnlyCVar` | Precondition | ReturnNothing | ✓ | ✓ | · | · | · |
| `RequiresNonSecureCVar` | Precondition | ReturnNothing | ✓ | ✓ | · | · | · |
| `RequiresValidAndPublicCVar` | Precondition | ReturnNothing | ✓ | ✓ | · | · | · |
