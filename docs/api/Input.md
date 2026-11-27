# Input

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Input
- **Source file(s):** `InputDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetCursorDelta](#getcursordelta) | ✓ | ✓ | ✓ | ✓ |
| [GetCursorPosition](#getcursorposition) | ✓ | ✓ | ✓ | ✓ |
| [GetMouseButtonClicked](#getmousebuttonclicked) | ✓ | · | · | · |
| [GetMouseButtonName](#getmousebuttonname) | ✓ | · | · | · |
| [GetMouseFoci](#getmousefoci) | ✓ | ✓ | ✓ | ✓ |
| [GetStringFromModifiers](#getstringfrommodifiers) | ✓ | ✓ | ✓ | ✓ |
| [IsAltKeyDown](#isaltkeydown) | ✓ | · | · | · |
| [IsControlKeyDown](#iscontrolkeydown) | ✓ | · | · | · |
| [IsKeyDown](#iskeydown) | ✓ | · | · | · |
| [IsLeftAltKeyDown](#isleftaltkeydown) | ✓ | · | · | · |
| [IsLeftControlKeyDown](#isleftcontrolkeydown) | ✓ | · | · | · |
| [IsLeftMetaKeyDown](#isleftmetakeydown) | ✓ | · | · | · |
| [IsLeftShiftKeyDown](#isleftshiftkeydown) | ✓ | · | · | · |
| [IsMetaKeyDown](#ismetakeydown) | ✓ | · | · | · |
| [IsModifierKeyDown](#ismodifierkeydown) | ✓ | · | · | · |
| [IsMouseButtonDown](#ismousebuttondown) | ✓ | · | · | · |
| [IsRightAltKeyDown](#isrightaltkeydown) | ✓ | · | · | · |
| [IsRightControlKeyDown](#isrightcontrolkeydown) | ✓ | · | · | · |
| [IsRightMetaKeyDown](#isrightmetakeydown) | ✓ | · | · | · |
| [IsRightShiftKeyDown](#isrightshiftkeydown) | ✓ | · | · | · |
| [IsShiftKeyDown](#isshiftkeydown) | ✓ | · | · | · |
| [IsUsingGamepad](#isusinggamepad) | ✓ | · | · | · |
| [IsUsingMouse](#isusingmouse) | ✓ | · | · | · |
| [MakeModifiers](#makemodifiers) | ✓ | ✓ | ✓ | ✓ |
| [SetCursorPosition](#setcursorposition) | ✓ | ✓ | ✓ | ✓ |
| [SimulateMouseClick](#simulatemouseclick) | ✓ | ✓ | ✓ | ✓ |
| [SimulateMouseDown](#simulatemousedown) | ✓ | ✓ | ✓ | ✓ |
| [SimulateMouseUp](#simulatemouseup) | ✓ | ✓ | ✓ | ✓ |
| [SimulateMouseWheel](#simulatemousewheel) | ✓ | ✓ | ✓ | ✓ |

### GetCursorDelta

**Versions:** all flavors `[RETM]`

```lua
deltaX, deltaY = GetCursorDelta()
```

| Return | Type | Notes |
|---|---|---|
| `deltaX` | `number` |  |
| `deltaY` | `number` |  |

### GetCursorPosition

**Versions:** all flavors `[RETM]`

```lua
posX, posY = GetCursorPosition()
```

| Return | Type | Notes |
|---|---|---|
| `posX` | `number` |  |
| `posY` | `number` |  |

### GetMouseButtonClicked

**Versions:** Retail `[R---]`

```lua
buttonName = GetMouseButtonClicked()
```

| Return | Type | Notes |
|---|---|---|
| `buttonName` | `cstring` |  |

### GetMouseButtonName

**Versions:** Retail `[R---]`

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

**Versions:** all flavors `[RETM]`

```lua
region = GetMouseFoci()
```

| Return | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion[]` |  |

### GetStringFromModifiers

**Versions:** all flavors `[RETM]`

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

**Versions:** Retail `[R---]`

```lua
down = IsAltKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsControlKeyDown

**Versions:** Retail `[R---]`

```lua
down = IsControlKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsKeyDown

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

```lua
down = IsLeftAltKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsLeftControlKeyDown

**Versions:** Retail `[R---]`

```lua
down = IsLeftControlKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsLeftMetaKeyDown

**Versions:** Retail `[R---]`

```lua
down = IsLeftMetaKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsLeftShiftKeyDown

**Versions:** Retail `[R---]`

```lua
down = IsLeftShiftKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsMetaKeyDown

**Versions:** Retail `[R---]`

```lua
down = IsMetaKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsModifierKeyDown

**Versions:** Retail `[R---]`

```lua
down = IsModifierKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsMouseButtonDown

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

```lua
down = IsRightAltKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsRightControlKeyDown

**Versions:** Retail `[R---]`

```lua
down = IsRightControlKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsRightMetaKeyDown

**Versions:** Retail `[R---]`

```lua
down = IsRightMetaKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsRightShiftKeyDown

**Versions:** Retail `[R---]`

```lua
down = IsRightShiftKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsShiftKeyDown

**Versions:** Retail `[R---]`

```lua
down = IsShiftKeyDown()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsUsingGamepad

**Versions:** Retail `[R---]`

```lua
down = IsUsingGamepad()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### IsUsingMouse

**Versions:** Retail `[R---]`

```lua
down = IsUsingMouse()
```

| Return | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

### MakeModifiers

**Versions:** all flavors `[RETM]`

```lua
modifiers = MakeModifiers()
```

| Return | Type | Notes |
|---|---|---|
| `modifiers` | `number` |  |

### SetCursorPosition

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
SimulateMouseClick(button)
```

> Effectively the same as SimulateMouseDown plus SimulateMouseUp and consumes limited input for both.

| Argument | Type | Notes |
|---|---|---|
| `button` | `mouseButton` |  |

Flags: `RequiresLimitedInput`, `MouseFocusValidForLimitedInput`, `SecretArguments=AllowedWhenUntainted`

### SimulateMouseDown

**Versions:** all flavors `[RETM]`

```lua
SimulateMouseDown(button)
```

> Insecure code can only call this once in response to gamepad input hardware events.

| Argument | Type | Notes |
|---|---|---|
| `button` | `mouseButton` |  |

Flags: `RequiresLimitedInput`, `MouseFocusValidForLimitedInput`, `SecretArguments=AllowedWhenUntainted`

### SimulateMouseUp

**Versions:** all flavors `[RETM]`

```lua
SimulateMouseUp(button)
```

> Insecure code can only call this once in response to gamepad input hardware events.

| Argument | Type | Notes |
|---|---|---|
| `button` | `mouseButton` |  |

Flags: `RequiresLimitedInput`, `MouseFocusValidForLimitedInput`, `SecretArguments=AllowedWhenUntainted`

### SimulateMouseWheel

**Versions:** all flavors `[RETM]`

```lua
SimulateMouseWheel(delta)
```

> Insecure code can only call this once in response to gamepad input hardware events.

| Argument | Type | Notes |
|---|---|---|
| `delta` | `number` |  |

Flags: `RequiresLimitedInput`, `MouseFocusValidForLimitedInput`, `SecretArguments=AllowedWhenUntainted`

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|
| `MouseFocusValidForLimitedInput` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ |
| `RequiresLimitedInput` | Precondition | Error | ✓ | ✓ | ✓ | ✓ |
