# C_GamepadUI

- **Present in:** Forever, Retail
- **Namespace:** `C_GamepadUI` (functions are called as `C_GamepadUI.Name(...)`)
- **Blizzard system name(s):** GamepadUI
- **Source file(s):** `GamepadUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetFirstGamepadActionBarStorageSlotIndexForActiveStance](#c_gamepaduigetfirstgamepadactionbarstorageslotindexforactivestance) | ✓ | ✓ | · | · | · |
| [GetFirstGamepadActionStorageSlotIndex](#c_gamepaduigetfirstgamepadactionstorageslotindex) | ✓ | ✓ | · | · | · |
| [GetFirstGamepadPetActionStorageSlotIndex](#c_gamepaduigetfirstgamepadpetactionstorageslotindex) | ✓ | ✓ | · | · | · |
| [IsValidGamepadActionStorageSlotIndex](#c_gamepaduiisvalidgamepadactionstorageslotindex) | ✓ | ✓ | · | · | · |
| [IsValidGamepadPossessBarStorageSlotIndex](#c_gamepaduiisvalidgamepadpossessbarstorageslotindex) | ✓ | ✓ | · | · | · |

### C_GamepadUI.GetFirstGamepadActionBarStorageSlotIndexForActiveStance

**Versions:** Forever, Retail `[FR---]`

```lua
activeStanceFirstGamepadStorageSlotIndex = C_GamepadUI.GetFirstGamepadActionBarStorageSlotIndexForActiveStance()
```

| Return | Type | Notes |
|---|---|---|
| `activeStanceFirstGamepadStorageSlotIndex` | `luaIndex?` |  |

### C_GamepadUI.GetFirstGamepadActionStorageSlotIndex

**Versions:** Forever, Retail `[FR---]`

```lua
firstGamepadActionStorageSlotIndex = C_GamepadUI.GetFirstGamepadActionStorageSlotIndex()
```

| Return | Type | Notes |
|---|---|---|
| `firstGamepadActionStorageSlotIndex` | `luaIndex` |  |

### C_GamepadUI.GetFirstGamepadPetActionStorageSlotIndex

**Versions:** Forever, Retail `[FR---]`

```lua
firstGamepadPetActionStorageSlotID = C_GamepadUI.GetFirstGamepadPetActionStorageSlotIndex()
```

| Return | Type | Notes |
|---|---|---|
| `firstGamepadPetActionStorageSlotID` | `luaIndex` |  |

### C_GamepadUI.IsValidGamepadActionStorageSlotIndex

**Versions:** Forever, Retail `[FR---]`

```lua
isValid = C_GamepadUI.IsValidGamepadActionStorageSlotIndex(gamepadActionStorageSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `gamepadActionStorageSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamepadUI.IsValidGamepadPossessBarStorageSlotIndex

**Versions:** Forever, Retail `[FR---]`

```lua
isValid = C_GamepadUI.IsValidGamepadPossessBarStorageSlotIndex(gamepadPossessBarStorageSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `gamepadPossessBarStorageSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GAMEPAD_POSSESS_BAR_OVERRIDE_CHANGED](#gamepad_possess_bar_override_changed) | ✓ | ✓ | · | · | · |
| [GAMEPAD_STANCE_BAR_OVERRIDE_CHANGED](#gamepad_stance_bar_override_changed) | ✓ | ✓ | · | · | · |

### GAMEPAD_POSSESS_BAR_OVERRIDE_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `oldOverride` | [`GamepadPossessBarOverride`](#gamepadpossessbaroverride) |  |
| `newOverride` | [`GamepadPossessBarOverride`](#gamepadpossessbaroverride) |  |

Flags: `UniqueEvent`

### GAMEPAD_STANCE_BAR_OVERRIDE_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `oldOverride` | [`GamepadStanceBarOverride`](#gamepadstancebaroverride) |  |
| `newOverride` | [`GamepadStanceBarOverride`](#gamepadstancebaroverride) |  |

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### GamepadActionBarConstants

*Constants* · **Versions:** Forever, Retail `[FR---]`

| Name | Type | Value |
|---|---|---|
| `NUM_SLOTS_PER_GAMEPAD_ACTION_BAR_GROUP` | `number` | `4` |
| `NUM_GROUPS_PER_GAMEPAD_ACTION_BAR` | `number` | `2` |
| `NUM_SLOTS_PER_GAMEPAD_ACTION_BAR` | `number` | `Constants.GamepadActionBarConstants.NUM_SLOTS_PER_GAMEPAD_ACTION_BAR_GROUP * Constants.GamepadActionBarConstants.NUM_GROUPS_PER_GAMEPAD_ACTION_BAR` |
| `NUM_PAGEABLE_BARS_IN_GAMEPAD_ACTION_BAR_PAGE_UNIT` | `number` | `4` |
| `NUM_PAGEABLE_SLOTS_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT_STANDARD_PAGE` | `number` | `Constants.GamepadActionBarConstants.NUM_PAGEABLE_BARS_IN_GAMEPAD_ACTION_BAR_PAGE_UNIT * Constants.GamepadActionBarConstants.NUM_SLOTS_PER_GAMEPAD_ACTION_BAR` |
| `NUM_RESERVED_SLOTS_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` | `number` | `4` |
| `NUM_PAGES_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` | `number` | `4` |
| `NUM_STANDARD_PAGES_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` | `number` | `3` |
| `GAMEPAD_ACTION_BAR_PAGE_UNIT_SPECIAL_PAGE_INDEX` | `number` | `4` |
| `NUM_PAGEABLE_SLOTS_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` | `number` | `Constants.GamepadActionBarConstants.NUM_PAGEABLE_SLOTS_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT_STANDARD_PAGE * Constants.GamepadActionBarConstants.NUM_STANDARD_PAGES_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` |
| `NUM_GAMEPAD_STANCE_ACTION_BARS` | `number` | `5` |

### GamepadPossessBarOverride

Lua: `Enum.GamepadPossessBarOverride`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `SpecialPageTopBar` | 1 |
| `Page1LeftBar` | 2 |
| `Page1RightBar` | 3 |
| `Page1BottomBar` | 4 |
| `Page2TopBar` | 5 |
| `Page2LeftBar` | 6 |
| `Page2RightBar` | 7 |
| `Page2BottomBar` | 8 |
| `Page3TopBar` | 9 |
| `Page3LeftBar` | 10 |
| `Page3RightBar` | 11 |
| `Page3BottomBar` | 12 |

### GamepadStanceBarOverride

Lua: `Enum.GamepadStanceBarOverride`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 1 |
| `Page1LeftBar` | 2 |
| `Page1RightBar` | 3 |
| `Page1BottomBar` | 4 |
| `Page2TopBar` | 5 |
| `Page2LeftBar` | 6 |
| `Page2RightBar` | 7 |
| `Page2BottomBar` | 8 |
| `Page3TopBar` | 9 |
| `Page3LeftBar` | 10 |
| `Page3RightBar` | 11 |
| `Page3BottomBar` | 12 |
