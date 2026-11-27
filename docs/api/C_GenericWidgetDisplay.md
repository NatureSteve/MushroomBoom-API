# C_GenericWidgetDisplay

- **Present in:** all flavors
- **Namespace:** `C_GenericWidgetDisplay` (functions are called as `C_GenericWidgetDisplay.Name(...)`)
- **Blizzard system name(s):** GenericWidgetDisplay
- **Source file(s):** `UIGenericWidgetDisplayDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [Acknowledge](#c_genericwidgetdisplayacknowledge) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Close](#c_genericwidgetdisplayclose) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_GenericWidgetDisplay.Acknowledge

**Versions:** all flavors `[FRETM]`

```lua
C_GenericWidgetDisplay.Acknowledge()
```

### C_GenericWidgetDisplay.Close

**Versions:** all flavors `[FRETM]`

```lua
C_GenericWidgetDisplay.Close()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GENERIC_WIDGET_DISPLAY_SHOW](#generic_widget_display_show) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GENERIC_WIDGET_DISPLAY_SHOW

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `info` | [`GenericWidgetDisplayFrameInfo`](#genericwidgetdisplayframeinfo) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### GenericWidgetDisplayFrameInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `uiWidgetSetID` | `number?` |  |
| `uiTextureKit` | `textureKit?` |  |
| `title` | `string?` |  |
| `frameWidth` | `number` |  |
| `frameHeight` | `number` |  |
| `extraButtonText` | `string?` |  |
| `closeButtonText` | `string?` |  |
