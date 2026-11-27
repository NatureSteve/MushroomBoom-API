# C_LFGListRoles

- **Present in:** Forever, Era, TBC, MoP
- **Namespace:** `C_LFGListRoles` (functions are called as `C_LFGListRoles.Name(...)`)
- **Blizzard system name(s):** LFGListRoles
- **Source file(s):** `LFGListRolesDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetRoles](#c_lfglistrolesgetroles) | ✓ | · | ✓ | ✓ | ✓ |
| [GetSavedRoles](#c_lfglistrolesgetsavedroles) | ✓ | · | ✓ | ✓ | ✓ |
| [SetRoles](#c_lfglistrolessetroles) | ✓ | · | ✓ | ✓ | ✓ |

### C_LFGListRoles.GetRoles

**Versions:** Forever, Era, TBC, MoP `[F-ETM]`

```lua
roles = C_LFGListRoles.GetRoles()
```

| Return | Type | Notes |
|---|---|---|
| `roles` | [`LFGRoles`](LFGConstants.md#lfgroles) |  |

Flags: `MayReturnNothing`

### C_LFGListRoles.GetSavedRoles

**Versions:** Forever, Era, TBC, MoP `[F-ETM]`

```lua
roles = C_LFGListRoles.GetSavedRoles()
```

| Return | Type | Notes |
|---|---|---|
| `roles` | [`LFGRoles`](LFGConstants.md#lfgroles) |  |

Flags: `MayReturnNothing`

### C_LFGListRoles.SetRoles

**Versions:** Forever, Era, TBC, MoP `[F-ETM]`

```lua
success = C_LFGListRoles.SetRoles(roles, limitToClassRoles)
```

| Argument | Type | Notes |
|---|---|---|
| `roles` | [`LFGRoles`](LFGConstants.md#lfgroles) |  |
| `limitToClassRoles` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [LFG_LIST_ROLE_UPDATE](#lfg_list_role_update) | ✓ | · | ✓ | ✓ | ✓ |

### LFG_LIST_ROLE_UPDATE

**Versions:** Forever, Era, TBC, MoP `[F-ETM]`

No payload.

Flags: `SynchronousEvent`
