# C_CombatLog

- **Present in:** all flavors
- **Namespace:** `C_CombatLog` (functions are called as `C_CombatLog.Name(...)`)
- **Blizzard system name(s):** CombatLog
- **Source file(s):** `CombatLogDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddEventFilter](#c_combatlogaddeventfilter) | · | · | ✓ | ✓ | ✓ |
| [ApplyFilterSettings](#c_combatlogapplyfiltersettings) | ✓ | ✓ | · | · | · |
| [AreFilteredEventsEnabled](#c_combatlogarefilteredeventsenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearEntries](#c_combatlogclearentries) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearEventFilters](#c_combatlogcleareventfilters) | · | · | ✓ | ✓ | ✓ |
| [DoesObjectMatchFilter](#c_combatlogdoesobjectmatchfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentEntryInfo](#c_combatloggetcurrententryinfo) | · | · | ✓ | ✓ | ✓ |
| [GetCurrentEventInfo](#c_combatloggetcurrenteventinfo) | · | · | ✓ | ✓ | ✓ |
| [GetEntryCount](#c_combatloggetentrycount) | · | · | ✓ | ✓ | ✓ |
| [GetEntryRetentionTime](#c_combatloggetentryretentiontime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMessageLimit](#c_combatloggetmessagelimit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsCombatLogRestricted](#c_combatlogiscombatlogrestricted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RefilterEntries](#c_combatlogrefilterentries) | ✓ | ✓ | · | · | · |
| [SeekToNewestEntry](#c_combatlogseektonewestentry) | · | · | ✓ | ✓ | ✓ |
| [SeekToPreviousEntry](#c_combatlogseektopreviousentry) | · | · | ✓ | ✓ | ✓ |
| [SetEntryRetentionTime](#c_combatlogsetentryretentiontime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFilteredEventsEnabled](#c_combatlogsetfilteredeventsenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMessageLimit](#c_combatlogsetmessagelimit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldShowCurrentEntry](#c_combatlogshouldshowcurrententry) | · | · | ✓ | ✓ | ✓ |

### C_CombatLog.AddEventFilter

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_CombatLog.AddEventFilter()
```

Flags: `HasRestrictions`

### C_CombatLog.ApplyFilterSettings

**Versions:** Forever, Retail `[FR---]`

```lua
C_CombatLog.ApplyFilterSettings(filterSettings)
```

| Argument | Type | Notes |
|---|---|---|
| `filterSettings` | `LuaValueVariant` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_CombatLog.AreFilteredEventsEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_CombatLog.AreFilteredEventsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_CombatLog.ClearEntries

**Versions:** all flavors `[FRETM]`

```lua
C_CombatLog.ClearEntries()
```

### C_CombatLog.ClearEventFilters

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_CombatLog.ClearEventFilters()
```

Flags: `HasRestrictions`

### C_CombatLog.DoesObjectMatchFilter

**Versions:** all flavors `[FRETM]`

```lua
matches = C_CombatLog.DoesObjectMatchFilter(mask, flags)
```

| Argument | Type | Notes |
|---|---|---|
| `mask` | [`CombatLogObject`](CombatLogConstants.md#combatlogobject) |  |
| `flags` | [`CombatLogObject`](CombatLogConstants.md#combatlogobject) |  |

| Return | Type | Notes |
|---|---|---|
| `matches` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatLog.GetCurrentEntryInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_CombatLog.GetCurrentEntryInfo()
```

Flags: `HasRestrictions`

### C_CombatLog.GetCurrentEventInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_CombatLog.GetCurrentEventInfo()
```

Flags: `HasRestrictions`

### C_CombatLog.GetEntryCount

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
count = C_CombatLog.GetEntryCount(ignoreFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreFilter` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `HasRestrictions`

### C_CombatLog.GetEntryRetentionTime

**Versions:** all flavors `[FRETM]`

```lua
retentionTime = C_CombatLog.GetEntryRetentionTime()
```

| Return | Type | Notes |
|---|---|---|
| `retentionTime` | `number` |  |

### C_CombatLog.GetMessageLimit

**Versions:** all flavors `[FRETM]`

```lua
messageLimit = C_CombatLog.GetMessageLimit()
```

| Return | Type | Notes |
|---|---|---|
| `messageLimit` | `number` |  |

### C_CombatLog.IsCombatLogRestricted

**Versions:** all flavors `[FRETM]`

```lua
restricted = C_CombatLog.IsCombatLogRestricted()
```

| Return | Type | Notes |
|---|---|---|
| `restricted` | `bool` |  |

### C_CombatLog.RefilterEntries

**Versions:** Forever, Retail `[FR---]`

```lua
C_CombatLog.RefilterEntries()
```

### C_CombatLog.SeekToNewestEntry

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
isValidEntry = C_CombatLog.SeekToNewestEntry(ignoreFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreFilter` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `isValidEntry` | `bool` |  |

Flags: `HasRestrictions`

### C_CombatLog.SeekToPreviousEntry

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
isValidEntry = C_CombatLog.SeekToPreviousEntry(ignoreFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreFilter` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `isValidEntry` | `bool` |  |

Flags: `HasRestrictions`

### C_CombatLog.SetEntryRetentionTime

**Versions:** all flavors `[FRETM]`

```lua
C_CombatLog.SetEntryRetentionTime(retentionTime)
```

| Argument | Type | Notes |
|---|---|---|
| `retentionTime` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatLog.SetFilteredEventsEnabled

**Versions:** all flavors `[FRETM]`

```lua
C_CombatLog.SetFilteredEventsEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatLog.SetMessageLimit

**Versions:** all flavors `[FRETM]`

```lua
C_CombatLog.SetMessageLimit(messageLimit)
```

| Argument | Type | Notes |
|---|---|---|
| `messageLimit` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatLog.ShouldShowCurrentEntry

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
shouldShow = C_CombatLog.ShouldShowCurrentEntry()
```

| Return | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

Flags: `HasRestrictions`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [COMBAT_LOG_ENTRIES_CLEARED](#combat_log_entries_cleared) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMBAT_LOG_EVENT](#combat_log_event) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMBAT_LOG_EVENT_UNFILTERED](#combat_log_event_unfiltered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMBAT_LOG_MESSAGE_LIMIT_CHANGED](#combat_log_message_limit_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### COMBAT_LOG_ENTRIES_CLEARED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### COMBAT_LOG_EVENT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`, `HasRestrictions`, `CallbackEvent`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` is refused, `RegisterEventCallback` is refused.**

### COMBAT_LOG_EVENT_UNFILTERED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`, `HasRestrictions`, `CallbackEvent`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` is refused, `RegisterEventCallback` is refused.**

### COMBAT_LOG_MESSAGE_LIMIT_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `messageLimit` | `number` |  |

Flags: `SynchronousEvent`
