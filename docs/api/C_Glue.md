# C_Glue

- **Present in:** all flavors
- **Namespace:** `C_Glue` (functions are called as `C_Glue.Name(...)`)
- **Blizzard system name(s):** Glue
- **Source file(s):** `GlueDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [IsFirstLoadThisSession](#c_glueisfirstloadthissession) | ✓ | ✓ | ✓ | ✓ |
| [IsOnGlueScreen](#c_glueisongluescreen) | ✓ | ✓ | ✓ | ✓ |

### C_Glue.IsFirstLoadThisSession

**Versions:** all flavors `[RETM]`

```lua
IsFirstLoadThisSession = C_Glue.IsFirstLoadThisSession()
```

| Return | Type | Notes |
|---|---|---|
| `IsFirstLoadThisSession` | `bool` |  |

### C_Glue.IsOnGlueScreen

**Versions:** all flavors `[RETM]`

```lua
isOnGlueScreen = C_Glue.IsOnGlueScreen()
```

| Return | Type | Notes |
|---|---|---|
| `isOnGlueScreen` | `bool` |  |

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ACCOUNT_CVARS_LOADED](#account_cvars_loaded) | ✓ | ✓ | ✓ | ✓ |

### ACCOUNT_CVARS_LOADED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`
