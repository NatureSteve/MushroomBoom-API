# C_SwingTimer

- **Present in:** Forever
- **Namespace:** `C_SwingTimer` (functions are called as `C_SwingTimer.Name(...)`)
- **Blizzard system name(s):** SwingTimer
- **Source file(s):** `SwingTimerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [EnableRangeCheck](#c_swingtimerenablerangecheck) | ✓ | · | · | · | · |
| [IsTargetWithinSwingRange](#c_swingtimeristargetwithinswingrange) | ✓ | · | · | · | · |

### C_SwingTimer.EnableRangeCheck

**Versions:** Forever `[F----]`

```lua
C_SwingTimer.EnableRangeCheck(swingType, enable)
```

> Used in conjunction with PlayerSwingRangeUpdate to inform the UI when the current target goes in or out of auto attack range.

| Argument | Type | Notes |
|---|---|---|
| `swingType` | [`PlayerSwingType`](#playerswingtype) |  |
| `enable` | `bool` | True if changes in range for the swing type should dispatch PlayerSwingRangeUpdate. False if the swing type no longer needs the event. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SwingTimer.IsTargetWithinSwingRange

**Versions:** Forever `[F----]`

```lua
isInRange = C_SwingTimer.IsTargetWithinSwingRange(swingType)
```

> Whether the current target is within range of the player's auto attack for the given swing type. Auto attacks only ever apply to the current target, so no other unit can be queried.

| Argument | Type | Notes |
|---|---|---|
| `swingType` | [`PlayerSwingType`](#playerswingtype) |  |

| Return | Type | Notes |
|---|---|---|
| `isInRange` | `bool?` | Nil when no range check could be made, for example there is no target, the target cannot be attacked, or no weapon is equipped for the swing type. Nil must not be treated as out of range. |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [PLAYER_SWING](#player_swing) | ✓ | · | · | · | · |
| [PLAYER_SWING_RANGE_UPDATE](#player_swing_range_update) | ✓ | · | · | · | · |

### PLAYER_SWING

**Versions:** Forever `[F----]`

| Payload | Type | Notes |
|---|---|---|
| `swingDuration` | `number` |  |
| `swingType` | [`PlayerSwingType`](#playerswingtype) |  |

Flags: `SynchronousEvent`

### PLAYER_SWING_RANGE_UPDATE

**Versions:** Forever `[F----]`

| Payload | Type | Notes |
|---|---|---|
| `swingType` | [`PlayerSwingType`](#playerswingtype) |  |
| `isInRange` | `bool` | Whether the current target is within auto attack range. Should not be used if the 'checksRange' parameter is false. |
| `checksRange` | `bool` | Can be false if a range check was not made for any reason, for example there is not a current target. |

> Only signaled for swing types that have an active range check. See C_SwingTimer.EnableRangeCheck.
Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### PlayerSwingType

Lua: `Enum.PlayerSwingType`

*Enumeration* · **Versions:** Forever `[F----]`

| Name | Value |
|---|---|
| `MainHand` | 0 |
| `OffHand` | 1 |
| `Ranged` | 2 |
