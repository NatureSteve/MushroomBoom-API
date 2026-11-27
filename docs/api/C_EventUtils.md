# C_EventUtils

- **Present in:** all flavors
- **Namespace:** `C_EventUtils` (functions are called as `C_EventUtils.Name(...)`)
- **Blizzard system name(s):** EventUtils
- **Source file(s):** `EventUtilsDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [IsCallbackEvent](#c_eventutilsiscallbackevent) | ✓ | ✓ | ✓ | ✓ |
| [IsEventValid](#c_eventutilsiseventvalid) | ✓ | ✓ | ✓ | ✓ |

### C_EventUtils.IsCallbackEvent

**Versions:** all flavors `[RETM]`

```lua
isCallbackEvent = C_EventUtils.IsCallbackEvent(eventName)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `stringView` |  |

| Return | Type | Notes |
|---|---|---|
| `isCallbackEvent` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EventUtils.IsEventValid

**Versions:** all flavors `[RETM]`

```lua
valid = C_EventUtils.IsEventValid(eventName)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `stringView` |  |

| Return | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
