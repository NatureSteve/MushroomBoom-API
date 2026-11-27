# C_GamepadTargeting

- **Present in:** Forever
- **Namespace:** `C_GamepadTargeting` (functions are called as `C_GamepadTargeting.Name(...)`)
- **Blizzard system name(s):** GamepadTargetingManager
- **Source file(s):** `GamepadTargetingDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [Disable](#c_gamepadtargetingdisable) | ✓ | · | · | · | · |
| [Enable](#c_gamepadtargetingenable) | ✓ | · | · | · | · |
| [SetFilter](#c_gamepadtargetingsetfilter) | ✓ | · | · | · | · |

### C_GamepadTargeting.Disable

**Versions:** Forever `[F----]`

```lua
targetAlreadySelected = C_GamepadTargeting.Disable()
```

| Return | Type | Notes |
|---|---|---|
| `targetAlreadySelected` | `bool` |  |

### C_GamepadTargeting.Enable

**Versions:** Forever `[F----]`

```lua
C_GamepadTargeting.Enable()
```

### C_GamepadTargeting.SetFilter

**Versions:** Forever `[F----]`

```lua
C_GamepadTargeting.SetFilter(filter)
```

| Argument | Type | Notes |
|---|---|---|
| `filter` | [`GamepadTargetingFilters`](#gamepadtargetingfilters) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### GamepadTargetingFilters

Lua: `Enum.GamepadTargetingFilters`

*Enumeration* · **Versions:** Forever `[F----]`

| Name | Value |
|---|---|
| `Hostile` | 0 |
| `Friendly` | 1 |
| `All` | 2 |
