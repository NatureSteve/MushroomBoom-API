# C_Log

- **Present in:** all flavors
- **Namespace:** `C_Log` (functions are called as `C_Log.Name(...)`)
- **Blizzard system name(s):** Log
- **Source file(s):** `LogDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [LogErrorMessage](#c_loglogerrormessage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LogMessage](#c_loglogmessage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LogMessageWithPriority](#c_loglogmessagewithpriority) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LogWarningMessage](#c_loglogwarningmessage) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_Log.LogErrorMessage

**Versions:** all flavors `[FRETM]`

```lua
C_Log.LogErrorMessage(message)
```

| Argument | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Log.LogMessage

**Versions:** all flavors `[FRETM]`

```lua
C_Log.LogMessage(message)
```

| Argument | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Log.LogMessageWithPriority

**Versions:** all flavors `[FRETM]`

```lua
C_Log.LogMessageWithPriority(priority, message)
```

| Argument | Type | Notes |
|---|---|---|
| `priority` | [`LogPriority`](LogConstants.md#logpriority) |  |
| `message` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Log.LogWarningMessage

**Versions:** all flavors `[FRETM]`

```lua
C_Log.LogWarningMessage(message)
```

| Argument | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
