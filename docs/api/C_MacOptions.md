# C_MacOptions

- **Present in:** all flavors
- **Namespace:** `C_MacOptions` (functions are called as `C_MacOptions.Name(...)`)
- **Blizzard system name(s):** MacOptions
- **Source file(s):** `MacOptionsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AreOSShortcutsDisabled](#c_macoptionsareosshortcutsdisabled) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [GetGameBundleName](#c_macoptionsgetgamebundlename) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [HasNewStyleInputMonitoring](#c_macoptionshasnewstyleinputmonitoring) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [IsInputMonitoringEnabled](#c_macoptionsisinputmonitoringenabled) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [IsMicrophoneEnabled](#c_macoptionsismicrophoneenabled) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [IsUniversalAccessEnabled](#c_macoptionsisuniversalaccessenabled) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [OpenInputMonitoring](#c_macoptionsopeninputmonitoring) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [OpenMicrophoneRequestDialogue](#c_macoptionsopenmicrophonerequestdialogue) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [OpenUniversalAccess](#c_macoptionsopenuniversalaccess) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [SetOSShortcutsDisabled](#c_macoptionssetosshortcutsdisabled) | ◦ | ◦ | ◦ | ◦ | ◦ |

### C_MacOptions.AreOSShortcutsDisabled

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
osShortcutsDisabledCVar, osShortcutsDisabled = C_MacOptions.AreOSShortcutsDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `osShortcutsDisabledCVar` | `bool?` |  |
| `osShortcutsDisabled` | `bool` |  |

### C_MacOptions.GetGameBundleName

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
result = C_MacOptions.GetGameBundleName()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

### C_MacOptions.HasNewStyleInputMonitoring

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
result = C_MacOptions.HasNewStyleInputMonitoring()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_MacOptions.IsInputMonitoringEnabled

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
result = C_MacOptions.IsInputMonitoringEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_MacOptions.IsMicrophoneEnabled

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
result = C_MacOptions.IsMicrophoneEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_MacOptions.IsUniversalAccessEnabled

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
result = C_MacOptions.IsUniversalAccessEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_MacOptions.OpenInputMonitoring

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_MacOptions.OpenInputMonitoring()
```

### C_MacOptions.OpenMicrophoneRequestDialogue

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_MacOptions.OpenMicrophoneRequestDialogue()
```

### C_MacOptions.OpenUniversalAccess

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_MacOptions.OpenUniversalAccess()
```

### C_MacOptions.SetOSShortcutsDisabled

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_MacOptions.SetOSShortcutsDisabled(disable)
```

| Argument | Type | Notes |
|---|---|---|
| `disable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
