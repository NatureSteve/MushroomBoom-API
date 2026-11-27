# C_EventToastManager

- **Present in:** all flavors
- **Namespace:** `C_EventToastManager` (functions are called as `C_EventToastManager.Name(...)`)
- **Blizzard system name(s):** UIEventToastManagerInfo
- **Source file(s):** `UIEventToastManagerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetLevelUpDisplayToastsFromLevel](#c_eventtoastmanagergetlevelupdisplaytoastsfromlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNextToastToDisplay](#c_eventtoastmanagergetnexttoasttodisplay) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveCurrentToast](#c_eventtoastmanagerremovecurrenttoast) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_EventToastManager.GetLevelUpDisplayToastsFromLevel

**Versions:** all flavors `[FRETM]`

```lua
toastInfo = C_EventToastManager.GetLevelUpDisplayToastsFromLevel(level)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `toastInfo` | [`EventToastInfo[]`](#eventtoastinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EventToastManager.GetNextToastToDisplay

**Versions:** all flavors `[FRETM]`

```lua
toastInfo = C_EventToastManager.GetNextToastToDisplay()
```

| Return | Type | Notes |
|---|---|---|
| `toastInfo` | [`EventToastInfo`](#eventtoastinfo) |  |

Flags: `MayReturnNothing`

### C_EventToastManager.RemoveCurrentToast

**Versions:** all flavors `[FRETM]`

```lua
C_EventToastManager.RemoveCurrentToast()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [DISPLAY_EVENT_TOASTS](#display_event_toasts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DISPLAY_EVENT_TOAST_LINK](#display_event_toast_link) | ✓ | ✓ | ✓ | ✓ | ✓ |

### DISPLAY_EVENT_TOASTS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### DISPLAY_EVENT_TOAST_LINK

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `link` | `string` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### EventToastInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `eventToastID` | `number` |  |
| `title` | `string` |  |
| `subtitle` | `string` |  |
| `instructionText` | `string` |  |
| `iconFileID` | `fileID` |  |
| `subIcon` | `textureAtlas?` |  |
| `link` | `string` |  |
| `qualityString` | `string?` |  |
| `quality` | `number?` |  |
| `eventType` | [`EventToastEventType`](UIEventToastConstants.md#eventtoasteventtype) |  |
| `displayType` | [`EventToastDisplayType`](UIEventToastConstants.md#eventtoastdisplaytype) |  |
| `uiTextureKit` | `textureKit` |  |
| `sortOrder` | `number` |  |
| `time` | `number?` |  |
| `uiWidgetSetID` | `number?` |  |
| `extraUiWidgetSetID` | `number?` |  |
| `titleTooltip` | `string?` |  |
| `subtitleTooltip` | `string?` |  |
| `titleTooltipUiWidgetSetID` | `number?` |  |
| `subtitleTooltipUiWidgetSetID` | `number?` |  |
| `showSoundKitID` | `number?` |  |
| `hideSoundKitID` | `number?` |  |
| `colorTint` | `colorRGB (ColorMixin)?` |  |
| `flags` | `number` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `eventToastID` | `number` |  |
| `title` | `string` |  |
| `subtitle` | `string` |  |
| `instructionText` | `string` |  |
| `iconFileID` | `fileID` |  |
| `subIcon` | `textureAtlas?` |  |
| `link` | `string` |  |
| `qualityString` | `string?` |  |
| `quality` | `number?` |  |
| `eventType` | [`EventToastEventType`](UIEventToastConstants.md#eventtoasteventtype) |  |
| `displayType` | [`EventToastDisplayType`](UIEventToastConstants.md#eventtoastdisplaytype) |  |
| `uiTextureKit` | `textureKit` |  |
| `sortOrder` | `number` |  |
| `time` | `number?` |  |
| `uiWidgetSetID` | `number?` |  |
| `extraUiWidgetSetID` | `number?` |  |
| `titleTooltip` | `string?` |  |
| `subtitleTooltip` | `string?` |  |
| `titleTooltipUiWidgetSetID` | `number?` |  |
| `subtitleTooltipUiWidgetSetID` | `number?` |  |
| `hideDefaultAtlas` | `bool?` |  |
| `showSoundKitID` | `number?` |  |
| `hideSoundKitID` | `number?` |  |
| `colorTint` | `colorRGB (ColorMixin)?` |  |
| `flags` | `number` |  |
