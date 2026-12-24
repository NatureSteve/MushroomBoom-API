# C_GamePad

- **Present in:** all flavors
- **Namespace:** `C_GamePad` (functions are called as `C_GamePad.Name(...)`)
- **Blizzard system name(s):** GamePad
- **Source file(s):** `GamePadDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddSDLMapping](#c_gamepadaddsdlmapping) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ApplyConfigs](#c_gamepadapplyconfigs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AxisIndexToConfigName](#c_gamepadaxisindextoconfigname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ButtonBindingToIndex](#c_gamepadbuttonbindingtoindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ButtonIndexToBinding](#c_gamepadbuttonindextobinding) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ButtonIndexToConfigName](#c_gamepadbuttonindextoconfigname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearLedColor](#c_gamepadclearledcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeleteConfig](#c_gamepaddeleteconfig) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveDeviceID](#c_gamepadgetactivedeviceid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllConfigIDs](#c_gamepadgetallconfigids) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllDeviceIDs](#c_gamepadgetalldeviceids) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllowHoverEventsWithFreeLook](#c_gamepadgetallowhovereventswithfreelook) | ✓ | ✓ | · | · | · |
| [GetCombinedDeviceID](#c_gamepadgetcombineddeviceid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetConfig](#c_gamepadgetconfig) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDeviceMappedState](#c_gamepadgetdevicemappedstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDeviceRawState](#c_gamepadgetdevicerawstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLedColor](#c_gamepadgetledcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPowerLevel](#c_gamepadgetpowerlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEnabled](#c_gamepadisenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAllowHoverEventsWithFreeLook](#c_gamepadsetallowhovereventswithfreelook) | ✓ | ✓ | · | · | · |
| [SetConfig](#c_gamepadsetconfig) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetLedColor](#c_gamepadsetledcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetVibration](#c_gamepadsetvibration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StickIndexToConfigName](#c_gamepadstickindextoconfigname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StopVibration](#c_gamepadstopvibration) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_GamePad.AddSDLMapping

**Versions:** all flavors `[FRETM]`

```lua
success = C_GamePad.AddSDLMapping(platform, mapping)
```

| Argument | Type | Notes |
|---|---|---|
| `platform` | [`ClientPlatformType`](C_Platform.md#clientplatformtype) |  |
| `mapping` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_GamePad.ApplyConfigs

**Versions:** all flavors `[FRETM]`

```lua
C_GamePad.ApplyConfigs()
```

Flags: `HasRestrictions`

### C_GamePad.AxisIndexToConfigName

**Versions:** all flavors `[FRETM]`

```lua
configName = C_GamePad.AxisIndexToConfigName(axisIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `axisIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `configName` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.ButtonBindingToIndex

**Versions:** all flavors `[FRETM]`

```lua
buttonIndex = C_GamePad.ButtonBindingToIndex(bindingName)
```

| Argument | Type | Notes |
|---|---|---|
| `bindingName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `buttonIndex` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.ButtonIndexToBinding

**Versions:** all flavors `[FRETM]`

```lua
bindingName = C_GamePad.ButtonIndexToBinding(buttonIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `buttonIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `bindingName` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.ButtonIndexToConfigName

**Versions:** all flavors `[FRETM]`

```lua
configName = C_GamePad.ButtonIndexToConfigName(buttonIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `buttonIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `configName` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.ClearLedColor

**Versions:** all flavors `[FRETM]`

```lua
C_GamePad.ClearLedColor()
```

### C_GamePad.DeleteConfig

**Versions:** all flavors `[FRETM]`

```lua
C_GamePad.DeleteConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | [`GamePadConfigID`](#gamepadconfigid) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_GamePad.GetActiveDeviceID

**Versions:** all flavors `[FRETM]`

```lua
deviceID = C_GamePad.GetActiveDeviceID()
```

| Return | Type | Notes |
|---|---|---|
| `deviceID` | `number` |  |

### C_GamePad.GetAllConfigIDs

**Versions:** all flavors `[FRETM]`

```lua
configIDs = C_GamePad.GetAllConfigIDs()
```

| Return | Type | Notes |
|---|---|---|
| `configIDs` | [`GamePadConfigID[]`](#gamepadconfigid) |  |

### C_GamePad.GetAllDeviceIDs

**Versions:** all flavors `[FRETM]`

```lua
deviceIDs = C_GamePad.GetAllDeviceIDs()
```

| Return | Type | Notes |
|---|---|---|
| `deviceIDs` | `number[]` |  |

### C_GamePad.GetAllowHoverEventsWithFreeLook

**Versions:** Forever, Retail `[FR---]`

```lua
enabled = C_GamePad.GetAllowHoverEventsWithFreeLook()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_GamePad.GetCombinedDeviceID

**Versions:** all flavors `[FRETM]`

```lua
deviceID = C_GamePad.GetCombinedDeviceID()
```

| Return | Type | Notes |
|---|---|---|
| `deviceID` | `number` |  |

### C_GamePad.GetConfig

**Versions:** all flavors `[FRETM]`

```lua
config = C_GamePad.GetConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | [`GamePadConfigID`](#gamepadconfigid) |  |

| Return | Type | Notes |
|---|---|---|
| `config` | [`GamePadConfig?`](#gamepadconfig) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.GetDeviceMappedState

**Versions:** all flavors `[FRETM]`

```lua
state = C_GamePad.GetDeviceMappedState(deviceID?)
```

| Argument | Type | Notes |
|---|---|---|
| `deviceID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `state` | [`GamePadMappedState?`](#gamepadmappedstate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.GetDeviceRawState

**Versions:** all flavors `[FRETM]`

```lua
rawState = C_GamePad.GetDeviceRawState(deviceID)
```

| Argument | Type | Notes |
|---|---|---|
| `deviceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `rawState` | [`GamePadRawState?`](#gamepadrawstate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.GetLedColor

**Versions:** all flavors `[FRETM]`

```lua
color = C_GamePad.GetLedColor()
```

| Return | Type | Notes |
|---|---|---|
| `color` | `colorRGB (ColorMixin)` |  |

### C_GamePad.GetPowerLevel

**Versions:** all flavors `[FRETM]`

```lua
powerLevel = C_GamePad.GetPowerLevel(deviceID?)
```

| Argument | Type | Notes |
|---|---|---|
| `deviceID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `powerLevel` | [`GamePadPowerLevel`](GamePadConst.md#gamepadpowerlevel) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.IsEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_GamePad.IsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_GamePad.SetAllowHoverEventsWithFreeLook

**Versions:** Forever, Retail `[FR---]`

```lua
C_GamePad.SetAllowHoverEventsWithFreeLook(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.SetConfig

**Versions:** all flavors `[FRETM]`

```lua
C_GamePad.SetConfig(config)
```

| Argument | Type | Notes |
|---|---|---|
| `config` | [`GamePadConfig`](#gamepadconfig) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_GamePad.SetLedColor

**Versions:** all flavors `[FRETM]`

```lua
C_GamePad.SetLedColor(color)
```

| Argument | Type | Notes |
|---|---|---|
| `color` | `colorRGB (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.SetVibration

**Versions:** all flavors `[FRETM]`

```lua
C_GamePad.SetVibration(vibrationType, intensity)
```

| Argument | Type | Notes |
|---|---|---|
| `vibrationType` | `cstring` |  |
| `intensity` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.StickIndexToConfigName

**Versions:** all flavors `[FRETM]`

```lua
configName = C_GamePad.StickIndexToConfigName(stickIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `stickIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `configName` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.StopVibration

**Versions:** all flavors `[FRETM]`

```lua
C_GamePad.StopVibration()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GAME_PAD_ACTIVE_CHANGED](#game_pad_active_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GAME_PAD_ALLOW_HOVER_EVENTS_WITH_FREE_LOOK_CHANGED](#game_pad_allow_hover_events_with_free_look_changed) | ✓ | ✓ | · | · | · |
| [GAME_PAD_CONFIGS_CHANGED](#game_pad_configs_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GAME_PAD_CONNECTED](#game_pad_connected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GAME_PAD_DISCONNECTED](#game_pad_disconnected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GAME_PAD_POWER_CHANGED](#game_pad_power_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GAME_PAD_ACTIVE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SynchronousEvent`

### GAME_PAD_ALLOW_HOVER_EVENTS_WITH_FREE_LOOK_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SynchronousEvent`

### GAME_PAD_CONFIGS_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GAME_PAD_CONNECTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GAME_PAD_DISCONNECTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GAME_PAD_POWER_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `powerLevel` | [`GamePadPowerLevel`](GamePadConst.md#gamepadpowerlevel) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### GamePadAxisConfig

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `axis` | `string` |  |
| `shift` | `number?` |  |
| `scale` | `number?` |  |
| `deadzone` | `number?` |  |
| `buttonThreshold` | `number?` |  |
| `buttonPos` | `string?` |  |
| `buttonNeg` | `string?` |  |
| `comment` | `string?` |  |

### GamePadConfig

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `comment` | `string?` |  |
| `name` | `string?` |  |
| `configID` | [`GamePadConfigID`](#gamepadconfigid) |  |
| `labelStyle` | `string?` |  |
| `rawButtonMappings` | [`GamePadRawButtonMapping[]`](#gamepadrawbuttonmapping) |  |
| `rawAxisMappings` | [`GamePadRawAxisMapping[]`](#gamepadrawaxismapping) |  |
| `axisConfigs` | [`GamePadAxisConfig[]`](#gamepadaxisconfig) |  |
| `stickConfigs` | [`GamePadStickConfig[]`](#gamepadstickconfig) |  |

### GamePadConfigID

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `vendorID` | `number?` |  |
| `productID` | `number?` |  |

### GamePadMappedState

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `labelStyle` | `string` |  |
| `buttonCount` | `number` |  |
| `axisCount` | `number` |  |
| `stickCount` | `number` |  |
| `buttons` | `bool[]` |  |
| `axes` | `number[]` |  |
| `sticks` | [`GamePadStick[]`](#gamepadstick) |  |

### GamePadRawAxisMapping

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `rawIndex` | `number` |  |
| `axis` | `string?` |  |
| `comment` | `string?` |  |

### GamePadRawButtonMapping

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `rawIndex` | `number` |  |
| `button` | `string?` |  |
| `axis` | `string?` |  |
| `axisValue` | `number?` |  |
| `comment` | `string?` |  |

### GamePadRawState

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `vendorID` | `number` |  |
| `productID` | `number` |  |
| `rawButtonCount` | `number` |  |
| `rawAxisCount` | `number` |  |
| `rawButtons` | `bool[]` |  |
| `rawAxes` | `number[]` |  |

### GamePadStick

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |
| `len` | `number` |  |

### GamePadStickConfig

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `stick` | `string` |  |
| `axisX` | `string?` |  |
| `axisY` | `string?` |  |
| `deadzone` | `number?` |  |
| `deadzoneX` | `number?` |  |
| `deadzoneY` | `number?` |  |
| `comment` | `string?` |  |
