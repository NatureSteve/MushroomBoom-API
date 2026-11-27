# C_ExternalEventURL

- **Present in:** all flavors
- **Namespace:** `C_ExternalEventURL` (functions are called as `C_ExternalEventURL.Name(...)`)
- **Blizzard system name(s):** ExternalEventURL
- **Source file(s):** `ExternalEventURLDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [HasURL](#c_externaleventurlhasurl) | ✓ | ✓ | ✓ | ✓ |
| [IsNew](#c_externaleventurlisnew) | ✓ | ✓ | ✓ | ✓ |
| [LaunchURL](#c_externaleventurllaunchurl) | ✓ | ✓ | ✓ | ✓ |

### C_ExternalEventURL.HasURL

**Versions:** all flavors `[RETM]`

```lua
hasURL = C_ExternalEventURL.HasURL()
```

| Return | Type | Notes |
|---|---|---|
| `hasURL` | `bool` |  |

### C_ExternalEventURL.IsNew

**Versions:** all flavors `[RETM]`

```lua
isNew = C_ExternalEventURL.IsNew()
```

| Return | Type | Notes |
|---|---|---|
| `isNew` | `bool` |  |

### C_ExternalEventURL.LaunchURL

**Versions:** all flavors `[RETM]`

```lua
C_ExternalEventURL.LaunchURL()
```

Flags: `HasRestrictions`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [EXTERNAL_EVENT_LAUNCH_URL_FAILED](#external_event_launch_url_failed) | ✓ | · | · | · |

### EXTERNAL_EVENT_LAUNCH_URL_FAILED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`
