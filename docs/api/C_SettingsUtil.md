# C_SettingsUtil

- **Present in:** all flavors
- **Namespace:** `C_SettingsUtil` (functions are called as `C_SettingsUtil.Name(...)`)
- **Blizzard system name(s):** SettingsUtil
- **Source file(s):** `SettingsUtilDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [NotifySettingsLoaded](#c_settingsutilnotifysettingsloaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OpenSettingsPanel](#c_settingsutilopensettingspanel) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_SettingsUtil.NotifySettingsLoaded

**Versions:** all flavors `[FRETM]`

```lua
C_SettingsUtil.NotifySettingsLoaded()
```

### C_SettingsUtil.OpenSettingsPanel

**Versions:** all flavors `[FRETM]`

```lua
C_SettingsUtil.OpenSettingsPanel(openToCategoryID?, scrollToElementName?)
```

| Argument | Type | Notes |
|---|---|---|
| `openToCategoryID` | `number?` |  |
| `scrollToElementName` | `stringView?` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SETTINGS_LOADED](#settings_loaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SETTINGS_PANEL_OPEN](#settings_panel_open) | ✓ | ✓ | ✓ | ✓ | ✓ |

### SETTINGS_LOADED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SETTINGS_PANEL_OPEN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `openToCategoryID` | `number?` |  |
| `scrollToElementName` | `stringView?` |  |

Flags: `SynchronousEvent`
