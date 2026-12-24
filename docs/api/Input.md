# Input

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Input
- **Source file(s):** `InputDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCursorCenterPosition](#getcursorcenterposition) | ✓ | ✓ | · | · | · |
| [GetCursorDelta](#getcursordelta) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCursorPosition](#getcursorposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMouseButtonClicked](#getmousebuttonclicked) | ✓ | ✓ | · | · | · |
| [GetMouseButtonName](#getmousebuttonname) | ✓ | ✓ | · | · | · |
| [GetMouseFoci](#getmousefoci) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStringFromModifiers](#getstringfrommodifiers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAltKeyDown](#isaltkeydown) | ✓ | ✓ | · | · | · |
| [IsControlKeyDown](#iscontrolkeydown) | ✓ | ✓ | · | · | · |
| [IsCursorVisible](#iscursorvisible) | ✓ | ✓ | · | · | · |
| [IsKeyDown](#iskeydown) | ✓ | ✓ | · | · | · |
| [IsLeftAltKeyDown](#isleftaltkeydown) | ✓ | ✓ | · | · | · |
| [IsLeftControlKeyDown](#isleftcontrolkeydown) | ✓ | ✓ | · | · | · |
| [IsLeftMetaKeyDown](#isleftmetakeydown) | ✓ | ✓ | · | · | · |
| [IsLeftShiftKeyDown](#isleftshiftkeydown) | ✓ | ✓ | · | · | · |
| [IsMetaKeyDown](#ismetakeydown) | ✓ | ✓ | · | · | · |
| [IsModifierKeyDown](#ismodifierkeydown) | ✓ | ✓ | · | · | · |
| [IsMouseButtonDown](#ismousebuttondown) | ✓ | ✓ | · | · | · |
| [IsRightAltKeyDown](#isrightaltkeydown) | ✓ | ✓ | · | · | · |
| [IsRightControlKeyDown](#isrightcontrolkeydown) | ✓ | ✓ | · | · | · |
| [IsRightMetaKeyDown](#isrightmetakeydown) | ✓ | ✓ | · | · | · |
| [IsRightShiftKeyDown](#isrightshiftkeydown) | ✓ | ✓ | · | · | · |
| [IsShiftKeyDown](#isshiftkeydown) | ✓ | ✓ | · | · | · |
| [IsUsingGamepad](#isusinggamepad) | ✓ | ✓ | · | · | · |
| [IsUsingMouse](#isusingmouse) | ✓ | ✓ | · | · | · |
| [MakeModifiers](#makemodifiers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCursorPosition](#setcursorposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SimulateMouseClick](#simulatemouseclick) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SimulateMouseDown](#simulatemousedown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SimulateMouseUp](#simulatemouseup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SimulateMouseWheel](#simulatemousewheel) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetCursorCenterPosition

**Versions:** Forever, Retail `[FR---]`

```lua
posX, posY = GetCursorCenterPosition()
```

| Return | Type | Notes |
|---|---|---|
| `posX` | `number` |  |
| `posY` | `number` |  |

### GetCursorDelta

**Versions:** all flavors `[FRETM]`

```lua
deltaX, deltaY = GetCursorDelta()
```

| Return | Type | Notes |
|---|---|---|
| `deltaX` | `number` |  |
| `deltaY` | `number` |  |

### GetCursorPosition

**Versions:** all flavors `[FRETM]`

```lua
posX, posY = GetCursorPosition()
```

| Return | Type | Notes |
|---|---|---|
| `posX` | `number` |  |
| `posY` | `number` |  |

### GetMouseButtonClicked

**Versions:** Forever, Retail `[FR---]`

```lua
buttonName = GetMouseButtonClicked()
```

| Return | Type | Notes |
|---|---|---|
| `buttonName` | `cstring` |  |

### GetMouseButtonName

**Versions:** Forever, Retail `[FR---]`

```lua
buttonName = GetMouseButtonName(button)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `mouseButton` |  |

| Return | Type | Notes |
|---|---|---|
| `buttonName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetMouseFoci

**Versions:** all flavors `[FRETM]`

```lua
region = GetMouseFoci()
```

| Return | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion[]` |  |

### GetStringFromModifiers

**Versions:** all flavors `[FRETM]`

```lua
modifierString = GetStringFromModifiers(modifiers)
```

| Argument | Type | Notes |
|---|---|---|
| `modifiers` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `modifierString` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsAltKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsAltKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsControlKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsControlKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsCursorVisible

**Versions:** Forever, Retail `[FR---]`

```lua
visible = IsCursorVisible()
```

| Return | Type | Notes |
|---|---|---|
| `visible` | `bool` |  |

### IsKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsKeyDown(keyOrMouseName, excludeBindingState)
```

| Argument | Type | Notes |
|---|---|---|
| `keyOrMouseName` | `cstring` |  |
| `excludeBindingState` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `down` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsLeftAltKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsLeftAltKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsLeftControlKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsLeftControlKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsLeftMetaKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsLeftMetaKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsLeftShiftKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsLeftShiftKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsMetaKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsMetaKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsModifierKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsModifierKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsMouseButtonDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsMouseButtonDown(button?)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `mouseButton?` |  |

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsRightAltKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsRightAltKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsRightControlKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsRightControlKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsRightMetaKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsRightMetaKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsRightShiftKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsRightShiftKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsShiftKeyDown

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsShiftKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsUsingGamepad

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsUsingGamepad()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsUsingMouse

**Versions:** Forever, Retail `[FR---]`

```lua
down = IsUsingMouse()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### MakeModifiers

**Versions:** all flavors `[FRETM]`

```lua
modifiers = MakeModifiers()
```

| Return | Type | Notes |
|---|---|---|
| `modifiers` | `number` |  |

### SetCursorPosition

**Versions:** all flavors `[FRETM]`

```lua
SetCursorPosition(xPosition, yPosition)
```

> Insecure code can only call this once in response to gamepad input hardware events.

| Argument | Type | Notes |
|---|---|---|
| `xPosition` | `uiUnit` |  |
| `yPosition` | `uiUnit` |  |

Flags: `RequiresLimitedInput`, `SecretArguments=AllowedWhenUntainted`

### SimulateMouseClick

**Versions:** all flavors `[FRETM]`

```lua
SimulateMouseClick(button)
```

> Effectively the same as SimulateMouseDown plus SimulateMouseUp and consumes limited input for both.

| Argument | Type | Notes |
|---|---|---|
| `button` | `mouseButton` |  |

Flags: `RequiresLimitedInput`, `MouseFocusValidForLimitedInput`, `SecretArguments=AllowedWhenUntainted`

### SimulateMouseDown

**Versions:** all flavors `[FRETM]`

```lua
SimulateMouseDown(button)
```

> Insecure code can only call this once in response to gamepad input hardware events.

| Argument | Type | Notes |
|---|---|---|
| `button` | `mouseButton` |  |

Flags: `RequiresLimitedInput`, `MouseFocusValidForLimitedInput`, `SecretArguments=AllowedWhenUntainted`

### SimulateMouseUp

**Versions:** all flavors `[FRETM]`

```lua
SimulateMouseUp(button)
```

> Insecure code can only call this once in response to gamepad input hardware events.

| Argument | Type | Notes |
|---|---|---|
| `button` | `mouseButton` |  |

Flags: `RequiresLimitedInput`, `MouseFocusValidForLimitedInput`, `SecretArguments=AllowedWhenUntainted`

### SimulateMouseWheel

**Versions:** all flavors `[FRETM]`

```lua
SimulateMouseWheel(delta)
```

> Insecure code can only call this once in response to gamepad input hardware events.

| Argument | Type | Notes |
|---|---|---|
| `delta` | `number` |  |

Flags: `RequiresLimitedInput`, `MouseFocusValidForLimitedInput`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [INPUT_DEVICE_INTERFACE_TRANSITION](#input_device_interface_transition) | ✓ | ✓ | · | · | · |

### INPUT_DEVICE_INTERFACE_TRANSITION

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `newMode` | [`InputDeviceInterfaceType`](InputConstants.md#inputdeviceinterfacetype) |  |
| `oldMode` | [`InputDeviceInterfaceType`](InputConstants.md#inputdeviceinterfacetype) |  |

Flags: `SynchronousEvent`

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `MouseFocusValidForLimitedInput` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ | ✓ |
| `RequiresLimitedInput` | Precondition | Error | ✓ | ✓ | ✓ | ✓ | ✓ |
