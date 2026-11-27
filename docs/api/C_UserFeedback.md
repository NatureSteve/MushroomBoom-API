# C_UserFeedback

- **Present in:** all flavors
- **Namespace:** `C_UserFeedback` (functions are called as `C_UserFeedback.Name(...)`)
- **Blizzard system name(s):** UserFeedback
- **Source file(s):** `UserFeedbackDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SubmitBug](#c_userfeedbacksubmitbug) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SubmitSuggestion](#c_userfeedbacksubmitsuggestion) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_UserFeedback.SubmitBug

**Versions:** all flavors `[FRETM]`

```lua
success = C_UserFeedback.SubmitBug(bugInfo, suppressNotification)
```

| Argument | Type | Notes |
|---|---|---|
| `bugInfo` | `cstring` |  |
| `suppressNotification` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UserFeedback.SubmitSuggestion

**Versions:** all flavors `[FRETM]`

```lua
success = C_UserFeedback.SubmitSuggestion(suggestion)
```

| Argument | Type | Notes |
|---|---|---|
| `suggestion` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
