# C_CombatLogSecure

- **Present in:** all flavors
- **Namespace:** `C_CombatLogSecure` (functions are called as `C_CombatLogSecure.Name(...)`)
- **Blizzard system name(s):** CombatLogSecure
- **Source file(s):** `CombatLogSecureDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddEventFilter](#c_combatlogsecureaddeventfilter) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [ClearEventFilters](#c_combatlogsecurecleareventfilters) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [CreateCombatLogMessage](#c_combatlogsecurecreatecombatlogmessage) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [GetCurrentEntryInfo](#c_combatlogsecuregetcurrententryinfo) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [GetCurrentEventInfo](#c_combatlogsecuregetcurrenteventinfo) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [GetEntryCount](#c_combatlogsecuregetentrycount) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [SeekToNewestEntry](#c_combatlogsecureseektonewestentry) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [SeekToPreviousEntry](#c_combatlogsecureseektopreviousentry) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [ShouldShowCurrentEntry](#c_combatlogsecureshouldshowcurrententry) | ◦ | ◦ | ◦ | ◦ | ◦ |

### C_CombatLogSecure.AddEventFilter

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_CombatLogSecure.AddEventFilter()
```

Flags: `HasRestrictions`

### C_CombatLogSecure.ClearEventFilters

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_CombatLogSecure.ClearEventFilters()
```

Flags: `HasRestrictions`

### C_CombatLogSecure.CreateCombatLogMessage

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_CombatLogSecure.CreateCombatLogMessage(message, colorR, colorG, colorB, order)
```

| Argument | Type | Notes |
|---|---|---|
| `message` | `string` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `order` | [`CombatLogMessageOrder`](CombatLogShared.md#combatlogmessageorder) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_CombatLogSecure.GetCurrentEntryInfo

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_CombatLogSecure.GetCurrentEntryInfo()
```

Flags: `HasRestrictions`

### C_CombatLogSecure.GetCurrentEventInfo

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_CombatLogSecure.GetCurrentEventInfo()
```

Flags: `HasRestrictions`

### C_CombatLogSecure.GetEntryCount

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
count = C_CombatLogSecure.GetEntryCount(ignoreFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreFilter` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_CombatLogSecure.SeekToNewestEntry

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
isValidEntry = C_CombatLogSecure.SeekToNewestEntry(ignoreFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreFilter` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `isValidEntry` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_CombatLogSecure.SeekToPreviousEntry

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
isValidEntry = C_CombatLogSecure.SeekToPreviousEntry(ignoreFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreFilter` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `isValidEntry` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_CombatLogSecure.ShouldShowCurrentEntry

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
shouldShow = C_CombatLogSecure.ShouldShowCurrentEntry()
```

| Return | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

Flags: `HasRestrictions`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [COMBAT_LOG_APPLY_FILTER_SETTINGS](#combat_log_apply_filter_settings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMBAT_LOG_MESSAGE](#combat_log_message) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMBAT_LOG_REFILTER_ENTRIES](#combat_log_refilter_entries) | ✓ | ✓ | ✓ | ✓ | ✓ |

### COMBAT_LOG_APPLY_FILTER_SETTINGS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `filterSettings` | `LuaValueVariant` |  |

Flags: `HasRestrictions`, `CallbackEvent`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` fails with "unknown event", `RegisterEventCallback` is refused.**

### COMBAT_LOG_MESSAGE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `message` | `string` | A preformatted combat log message protected by a /K string wrapper. |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `order` | [`CombatLogMessageOrder`](CombatLogShared.md#combatlogmessageorder) |  |

Flags: `SynchronousEvent`

### COMBAT_LOG_REFILTER_ENTRIES

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `HasRestrictions`, `CallbackEvent`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` fails with "unknown event", `RegisterEventCallback` is refused.**
