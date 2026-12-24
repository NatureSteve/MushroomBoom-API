# Camera

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Camera
- **Source file(s):** `CameraDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCameraFOVDefaults](#getcamerafovdefaults) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUICameraInfo](#getuicamerainfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TurnOrActionToggle](#turnoractiontoggle) | · | ✓ | · | · | · |

### GetCameraFOVDefaults

**Versions:** all flavors `[FRETM]`

```lua
fieldOfViewDegreesDefault, fieldOfViewDegreesPlayerMin, fieldOfViewDegreesPlayerMax = GetCameraFOVDefaults()
```

| Return | Type | Notes |
|---|---|---|
| `fieldOfViewDegreesDefault` | `number` |  |
| `fieldOfViewDegreesPlayerMin` | `number` |  |
| `fieldOfViewDegreesPlayerMax` | `number` |  |

### GetUICameraInfo

**Versions:** all flavors `[FRETM]`

```lua
posX, posY, posZ, lookAtX, lookAtY, lookAtZ, animID, animVariation, animFrame, useModelCenter = GetUICameraInfo(uiCameraID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiCameraID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `posX` | `number` |  |
| `posY` | `number` |  |
| `posZ` | `number` |  |
| `lookAtX` | `number` |  |
| `lookAtY` | `number` |  |
| `lookAtZ` | `number` |  |
| `animID` | `number` |  |
| `animVariation` | `number` |  |
| `animFrame` | `number` |  |
| `useModelCenter` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### TurnOrActionToggle

**Versions:** Retail `[-R---]`

```lua
TurnOrActionToggle()
```

Flags: `HasRestrictions`
