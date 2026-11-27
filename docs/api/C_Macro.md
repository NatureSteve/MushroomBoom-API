# C_Macro

- **Present in:** all flavors
- **Namespace:** `C_Macro` (functions are called as `C_Macro.Name(...)`)
- **Blizzard system name(s):** UIMacros
- **Source file(s):** `UIMacrosDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetMacroName](#c_macrogetmacroname) | ✓ | ✓ | ✓ | ✓ |
| [GetNumIcons](#c_macrogetnumicons) | · | ✓ | ✓ | ✓ |
| [GetSelectedMacroIcon](#c_macrogetselectedmacroicon) | ✓ | ✓ | ✓ | ✓ |
| [RunMacroText](#c_macrorunmacrotext) | ✓ | ✓ | ✓ | ✓ |
| [SetMacroExecuteLineCallback](#c_macrosetmacroexecutelinecallback) | ◦ | ◦ | ◦ | ◦ |

### C_Macro.GetMacroName

**Versions:** all flavors `[RETM]`

```lua
name = C_Macro.GetMacroName(macroId)
```

| Argument | Type | Notes |
|---|---|---|
| `macroId` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Macro.GetNumIcons

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
numIcons = C_Macro.GetNumIcons()
```

| Return | Type | Notes |
|---|---|---|
| `numIcons` | `number` |  |

### C_Macro.GetSelectedMacroIcon

**Versions:** all flavors `[RETM]`

```lua
textureNum = C_Macro.GetSelectedMacroIcon(macroId)
```

| Argument | Type | Notes |
|---|---|---|
| `macroId` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `textureNum` | `fileID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Macro.RunMacroText

**Versions:** all flavors `[RETM]`

```lua
C_Macro.RunMacroText(text, button)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `button` | `cstring` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Macro.SetMacroExecuteLineCallback

**Versions:** none (also listed in Blizzard's export for Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[retm]`

```lua
C_Macro.SetMacroExecuteLineCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`MacroExecuteLineCallback`](#macroexecutelinecallback) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [UPDATE_MACROS](#update_macros) | ✓ | ✓ | ✓ | ✓ |

### UPDATE_MACROS

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### MacroExecuteLineCallback

*CallbackType* · **Versions:** all flavors `[RETM]`

```lua
function(macroLine: cstring)
```
