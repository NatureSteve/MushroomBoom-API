# C_ConfigurationWarnings

- **Present in:** all flavors
- **Namespace:** `C_ConfigurationWarnings` (functions are called as `C_ConfigurationWarnings.Name(...)`)
- **Blizzard system name(s):** ConfigurationWarnings
- **Source file(s):** `ConfigurationWarningsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetConfigurationWarningSeen](#c_configurationwarningsgetconfigurationwarningseen) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [GetConfigurationWarningString](#c_configurationwarningsgetconfigurationwarningstring) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [GetConfigurationWarnings](#c_configurationwarningsgetconfigurationwarnings) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [SetConfigurationWarningSeen](#c_configurationwarningssetconfigurationwarningseen) | ◦ | ◦ | ◦ | ◦ | ◦ |

### C_ConfigurationWarnings.GetConfigurationWarningSeen

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
hasSeenConfigurationWarning = C_ConfigurationWarnings.GetConfigurationWarningSeen(configurationWarning)
```

| Argument | Type | Notes |
|---|---|---|
| `configurationWarning` | [`ConfigurationWarning`](ConfigurationWarningConstants.md#configurationwarning) |  |

| Return | Type | Notes |
|---|---|---|
| `hasSeenConfigurationWarning` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ConfigurationWarnings.GetConfigurationWarningString

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
configurationWarningString = C_ConfigurationWarnings.GetConfigurationWarningString(configurationWarning)
```

| Argument | Type | Notes |
|---|---|---|
| `configurationWarning` | [`ConfigurationWarning`](ConfigurationWarningConstants.md#configurationwarning) |  |

| Return | Type | Notes |
|---|---|---|
| `configurationWarningString` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ConfigurationWarnings.GetConfigurationWarnings

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
configurationWarnings = C_ConfigurationWarnings.GetConfigurationWarnings(includeSeenWarnings)
```

| Argument | Type | Notes |
|---|---|---|
| `includeSeenWarnings` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `configurationWarnings` | [`ConfigurationWarning[]`](ConfigurationWarningConstants.md#configurationwarning) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ConfigurationWarnings.SetConfigurationWarningSeen

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_ConfigurationWarnings.SetConfigurationWarningSeen(configurationWarning)
```

| Argument | Type | Notes |
|---|---|---|
| `configurationWarning` | [`ConfigurationWarning`](ConfigurationWarningConstants.md#configurationwarning) |  |

Flags: `SecretArguments=AllowedWhenUntainted`
