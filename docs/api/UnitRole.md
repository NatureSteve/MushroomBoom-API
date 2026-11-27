# UnitRole

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** UnitRole
- **Source file(s):** `UnitRoleDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AreClassRolesSoftSuggestions](#areclassrolessoftsuggestions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanShowSetRoleButton](#canshowsetrolebutton) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InitiateRolePoll](#initiaterolepoll) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitGetAvailableRoles](#unitgetavailableroles) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitSetRole](#unitsetrole) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitSetRoleEnum](#unitsetroleenum) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AreClassRolesSoftSuggestions

**Versions:** all flavors `[FRETM]`

```lua
result = AreClassRolesSoftSuggestions()
```

> If true, UnitGetAvailableRoles results should be treated as suggested role, not hard limits on what role the current player can display as.

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### CanShowSetRoleButton

**Versions:** all flavors `[FRETM]`

```lua
result = CanShowSetRoleButton()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### InitiateRolePoll

**Versions:** all flavors `[FRETM]`

```lua
result = InitiateRolePoll()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### UnitGetAvailableRoles

**Versions:** all flavors `[FRETM]`

```lua
tank, healer, dps = UnitGetAvailableRoles(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `tank` | `bool` |  |
| `healer` | `bool` |  |
| `dps` | `bool` |  |

Flags: `MayReturnNothing`, `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitSetRole

**Versions:** all flavors `[FRETM]`

```lua
result = UnitSetRole(unit, roleStr?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `roleStr` | `cstring?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### UnitSetRoleEnum

**Versions:** all flavors `[FRETM]`

```lua
result = UnitSetRoleEnum(unit, role?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `role` | [`LFGRole?`](LFGConstants.md#lfgrole) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ROLE_CHANGED_INFORM](#role_changed_inform) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ROLE_POLL_BEGIN](#role_poll_begin) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ROLE_CHANGED_INFORM

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `changedName` | `cstring` |  |
| `fromName` | `cstring` |  |
| `oldRole` | `cstring` |  |
| `newRole` | `cstring` |  |

Flags: `SynchronousEvent`

### ROLE_POLL_BEGIN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `fromName` | `cstring` |  |

Flags: `SynchronousEvent`
