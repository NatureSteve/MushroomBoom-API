# C_PlayerInteractionManager

- **Present in:** all flavors
- **Namespace:** `C_PlayerInteractionManager` (functions are called as `C_PlayerInteractionManager.Name(...)`)
- **Blizzard system name(s):** PlayerInteractionManager
- **Source file(s):** `PlayerInteractionManagerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearInteraction](#c_playerinteractionmanagerclearinteraction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConfirmationInteraction](#c_playerinteractionmanagerconfirmationinteraction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InteractUnit](#c_playerinteractionmanagerinteractunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInteractingWithNpcOfType](#c_playerinteractionmanagerisinteractingwithnpcoftype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsReplacingUnit](#c_playerinteractionmanagerisreplacingunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValidNPCInteraction](#c_playerinteractionmanagerisvalidnpcinteraction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReopenInteraction](#c_playerinteractionmanagerreopeninteraction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShardTransferConfirm](#c_playerinteractionmanagershardtransferconfirm) | ✓ | ✓ | · | · | · |

### C_PlayerInteractionManager.ClearInteraction

**Versions:** all flavors `[FRETM]`

```lua
C_PlayerInteractionManager.ClearInteraction(type?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`PlayerInteractionType?`](PlayerInteractionManagerConstants.md#playerinteractiontype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInteractionManager.ConfirmationInteraction

**Versions:** all flavors `[FRETM]`

```lua
C_PlayerInteractionManager.ConfirmationInteraction(type?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`PlayerInteractionType?`](PlayerInteractionManagerConstants.md#playerinteractiontype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInteractionManager.InteractUnit

**Versions:** all flavors `[FRETM]`

```lua
success = C_PlayerInteractionManager.InteractUnit(unit, exactMatch, looseTargeting)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `string` |  |
| `exactMatch` | `bool` | default `False` |
| `looseTargeting` | `bool` | default `True` |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_PlayerInteractionManager.IsInteractingWithNpcOfType

**Versions:** all flavors `[FRETM]`

```lua
interacting = C_PlayerInteractionManager.IsInteractingWithNpcOfType(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`PlayerInteractionType`](PlayerInteractionManagerConstants.md#playerinteractiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `interacting` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInteractionManager.IsReplacingUnit

**Versions:** all flavors `[FRETM]`

```lua
replacing = C_PlayerInteractionManager.IsReplacingUnit()
```

| Return | Type | Notes |
|---|---|---|
| `replacing` | `bool` |  |

### C_PlayerInteractionManager.IsValidNPCInteraction

**Versions:** all flavors `[FRETM]`

```lua
isValidInteraction = C_PlayerInteractionManager.IsValidNPCInteraction(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`PlayerInteractionType`](PlayerInteractionManagerConstants.md#playerinteractiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `isValidInteraction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInteractionManager.ReopenInteraction

**Versions:** all flavors `[FRETM]`

```lua
C_PlayerInteractionManager.ReopenInteraction()
```

Flags: `HasRestrictions`

### C_PlayerInteractionManager.ShardTransferConfirm

**Versions:** Forever, Retail `[FR---]`

```lua
C_PlayerInteractionManager.ShardTransferConfirm()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [PLAYER_INTERACTION_MANAGER_FRAME_HIDE](#player_interaction_manager_frame_hide) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_INTERACTION_MANAGER_FRAME_SHOW](#player_interaction_manager_frame_show) | ✓ | ✓ | ✓ | ✓ | ✓ |

### PLAYER_INTERACTION_MANAGER_FRAME_HIDE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`PlayerInteractionType`](PlayerInteractionManagerConstants.md#playerinteractiontype) |  |

Flags: `SynchronousEvent`

### PLAYER_INTERACTION_MANAGER_FRAME_SHOW

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`PlayerInteractionType`](PlayerInteractionManagerConstants.md#playerinteractiontype) |  |

Flags: `SynchronousEvent`
