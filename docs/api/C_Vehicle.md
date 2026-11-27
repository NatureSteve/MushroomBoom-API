# C_Vehicle

- **Present in:** all flavors
- **Namespace:** `C_Vehicle` (functions are called as `C_Vehicle.Name(...)`)
- **Blizzard system name(s):** Vehicle
- **Source file(s):** `VehicleDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [PLAYER_GAINS_VEHICLE_DATA](#player_gains_vehicle_data) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_LOSES_VEHICLE_DATA](#player_loses_vehicle_data) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_ENTERED_VEHICLE](#unit_entered_vehicle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_ENTERING_VEHICLE](#unit_entering_vehicle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_EXITED_VEHICLE](#unit_exited_vehicle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_EXITING_VEHICLE](#unit_exiting_vehicle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VEHICLE_ANGLE_SHOW](#vehicle_angle_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VEHICLE_PASSENGERS_CHANGED](#vehicle_passengers_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VEHICLE_POWER_SHOW](#vehicle_power_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VEHICLE_UPDATE](#vehicle_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### PLAYER_GAINS_VEHICLE_DATA

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `vehicleUIIndicatorID` | `number` |  |

Flags: `SynchronousEvent`

### PLAYER_LOSES_VEHICLE_DATA

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_ENTERED_VEHICLE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `showVehicleFrame` | `bool` |  |
| `isControlSeat` | `bool` |  |
| `vehicleUIIndicatorID` | `number` |  |
| `vehicleGUID` | `WOWGUID` |  |
| `mayChooseExit` | `bool` |  |
| `hasPitch` | `bool` |  |

Flags: `SynchronousEvent`

### UNIT_ENTERING_VEHICLE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `showVehicleFrame` | `bool` |  |
| `isControlSeat` | `bool` |  |
| `vehicleUIIndicatorID` | `number` |  |
| `vehicleGUID` | `WOWGUID` |  |
| `mayChooseExit` | `bool` |  |
| `hasPitch` | `bool` |  |

Flags: `SynchronousEvent`

### UNIT_EXITED_VEHICLE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_EXITING_VEHICLE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### VEHICLE_ANGLE_SHOW

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `shouldShow` | `number?` |  |

Flags: `SynchronousEvent`

### VEHICLE_PASSENGERS_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VEHICLE_POWER_SHOW

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `shouldShow` | `number?` |  |

Flags: `SynchronousEvent`

### VEHICLE_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
