# C_ExternalEventURL

- **Present in:** all flavors
- **Namespace:** `C_ExternalEventURL` (functions are called as `C_ExternalEventURL.Name(...)`)
- **Blizzard system name(s):** ExternalEventURL
- **Source file(s):** `ExternalEventURLDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanShow](#c_externaleventurlcanshow) | ✓ | · | · | · | · |
| [HasURL](#c_externaleventurlhasurl) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsNew](#c_externaleventurlisnew) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LaunchURL](#c_externaleventurllaunchurl) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_ExternalEventURL.CanShow

**Versions:** Forever `[F----]`

```lua
canShow = C_ExternalEventURL.CanShow()
```

| Return | Type | Notes |
|---|---|---|
| `canShow` | `bool` |  |

### C_ExternalEventURL.HasURL

**Versions:** all flavors `[FRETM]`

```lua
hasURL = C_ExternalEventURL.HasURL()
```

| Return | Type | Notes |
|---|---|---|
| `hasURL` | `bool` |  |

### C_ExternalEventURL.IsNew

**Versions:** all flavors `[FRETM]`

```lua
isNew = C_ExternalEventURL.IsNew()
```

| Return | Type | Notes |
|---|---|---|
| `isNew` | `bool` |  |

### C_ExternalEventURL.LaunchURL

**Versions:** all flavors `[FRETM]`

```lua
C_ExternalEventURL.LaunchURL()
```

Flags: `HasRestrictions`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [EXTERNAL_EVENT_LAUNCH_URL_FAILED](#external_event_launch_url_failed) | · | ✓ | · | · | · |
| [EXTERNAL_EVENT_LAUNCH_URL_RESULT](#external_event_launch_url_result) | ✓ | · | · | · | · |
| [EXTERNAL_EVENT_URL_CHANGED](#external_event_url_changed) | ✓ | · | · | · | · |

### EXTERNAL_EVENT_LAUNCH_URL_FAILED

**Versions:** Retail `[-R---]`

No payload.

Flags: `SynchronousEvent`

### EXTERNAL_EVENT_LAUNCH_URL_RESULT

**Versions:** Forever `[F----]`

| Payload | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SynchronousEvent`

### EXTERNAL_EVENT_URL_CHANGED

**Versions:** Forever `[F----]`

No payload.

Flags: `SynchronousEvent`
