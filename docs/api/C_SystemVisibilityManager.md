# C_SystemVisibilityManager

- **Present in:** all flavors
- **Namespace:** `C_SystemVisibilityManager` (functions are called as `C_SystemVisibilityManager.Name(...)`)
- **Blizzard system name(s):** UISystemVisibilityManager
- **Source file(s):** `UISystemVisibilityManagerDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [IsSystemVisible](#c_systemvisibilitymanagerissystemvisible) | ✓ | ✓ | ✓ | ✓ |

### C_SystemVisibilityManager.IsSystemVisible

**Versions:** all flavors `[RETM]`

```lua
visible = C_SystemVisibilityManager.IsSystemVisible(system)
```

| Argument | Type | Notes |
|---|---|---|
| `system` | [`UISystemType`](#uisystemtype) |  |

| Return | Type | Notes |
|---|---|---|
| `visible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [SYSTEM_VISIBILITY_CHANGED](#system_visibility_changed) | ✓ | ✓ | ✓ | ✓ |

### SYSTEM_VISIBILITY_CHANGED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### UISystemType

Lua: `Enum.UISystemType`

*Enumeration* · **Versions:** all flavors `[RETM]`

| Name | Value |
|---|---|
| `InGameNavigation` | 0 |
