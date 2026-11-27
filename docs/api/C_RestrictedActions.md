# C_RestrictedActions

- **Present in:** all flavors
- **Namespace:** `C_RestrictedActions` (functions are called as `C_RestrictedActions.Name(...)`)
- **Blizzard system name(s):** RestrictedActions
- **Source file(s):** `RestrictedActionsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CheckAllowProtectedFunctions](#c_restrictedactionscheckallowprotectedfunctions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnRestrictionState](#c_restrictedactionsgetaddonrestrictionstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InCombatLockdown](#c_restrictedactionsincombatlockdown) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [IsAddOnRestrictionActive](#c_restrictedactionsisaddonrestrictionactive) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_RestrictedActions.CheckAllowProtectedFunctions

**Versions:** all flavors `[FRETM]`

```lua
protectedFunctionsAllowed = C_RestrictedActions.CheckAllowProtectedFunctions(object, silent)
```

> Returns true if the calling context has permissions to call protected functions on the supplied object.

| Argument | Type | Notes |
|---|---|---|
| `object` | `FrameScriptObject` |  |
| `silent` | `bool` | default `False`; If true, don't signal blocked action errors if protected function calls are disallowed. |

| Return | Type | Notes |
|---|---|---|
| `protectedFunctionsAllowed` | `bool` |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### C_RestrictedActions.GetAddOnRestrictionState

**Versions:** all flavors `[FRETM]`

```lua
state = C_RestrictedActions.GetAddOnRestrictionState(type)
```

> Returns the current state of an addon restriction type.

| Argument | Type | Notes |
|---|---|---|
| `type` | [`AddOnRestrictionType`](RestrictedActionsConstants.md#addonrestrictiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `state` | [`AddOnRestrictionState`](RestrictedActionsConstants.md#addonrestrictionstate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_RestrictedActions.InCombatLockdown

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
inCombatLockdown = C_RestrictedActions.InCombatLockdown()
```

| Return | Type | Notes |
|---|---|---|
| `inCombatLockdown` | `bool` |  |

Flags: `Namespace=`

### C_RestrictedActions.IsAddOnRestrictionActive

**Versions:** all flavors `[FRETM]`

```lua
active = C_RestrictedActions.IsAddOnRestrictionActive(type)
```

> Returns true if an addon restriction type is in an active state. Will always return false during dispatch of ADDON_RESTRICTION_STATE_CHANGED.

| Argument | Type | Notes |
|---|---|---|
| `type` | [`AddOnRestrictionType`](RestrictedActionsConstants.md#addonrestrictiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ADDON_ACTION_BLOCKED](#addon_action_blocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ADDON_ACTION_FORBIDDEN](#addon_action_forbidden) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ADDON_RESTRICTION_STATE_CHANGED](#addon_restriction_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MACRO_ACTION_BLOCKED](#macro_action_blocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MACRO_ACTION_FORBIDDEN](#macro_action_forbidden) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ADDON_ACTION_BLOCKED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isTainted` | `cstring` |  |
| `function` | `cstring` |  |

Flags: `SynchronousEvent`

### ADDON_ACTION_FORBIDDEN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isTainted` | `cstring` |  |
| `function` | `cstring` |  |

Flags: `SynchronousEvent`

### ADDON_RESTRICTION_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`AddOnRestrictionType`](RestrictedActionsConstants.md#addonrestrictiontype) |  |
| `state` | [`AddOnRestrictionState`](RestrictedActionsConstants.md#addonrestrictionstate) |  |

> Fired when the state of an addon restriction type is changing. This event is sequenced such that it will always be fired before a restriction becomes active, or after it is deactivated.
Flags: `SynchronousEvent`

### MACRO_ACTION_BLOCKED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `function` | `cstring` |  |

Flags: `SynchronousEvent`

### MACRO_ACTION_FORBIDDEN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `function` | `cstring` |  |

Flags: `SynchronousEvent`
