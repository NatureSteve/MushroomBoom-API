# C_UI

- **Present in:** all flavors
- **Namespace:** `C_UI` (functions are called as `C_UI.Name(...)`)
- **Blizzard system name(s):** UI
- **Source file(s):** `UIManagerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [DoesAnyDisplayHaveNotch](#c_uidoesanydisplayhavenotch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTopLeftNotchSafeRegion](#c_uigettopleftnotchsaferegion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTopRightNotchSafeRegion](#c_uigettoprightnotchsaferegion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUIParent](#c_uigetuiparent) | ✓ | ✓ | · | · | · |
| [GetWorldFrame](#c_uigetworldframe) | ✓ | ✓ | · | · | · |
| [Reload](#c_uireload) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUIParentAvoidNotch](#c_uishoulduiparentavoidnotch) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_UI.DoesAnyDisplayHaveNotch

**Versions:** all flavors `[FRETM]`

```lua
notchPresent = C_UI.DoesAnyDisplayHaveNotch()
```

> True if any display attached has a notch. This does not mean the current view intersects the notch.

| Return | Type | Notes |
|---|---|---|
| `notchPresent` | `bool` |  |

### C_UI.GetTopLeftNotchSafeRegion

**Versions:** all flavors `[FRETM]`

```lua
left, right, top, bottom = C_UI.GetTopLeftNotchSafeRegion()
```

> Region of screen left of screen notch. Zeros if no notch.

| Return | Type | Notes |
|---|---|---|
| `left` | `number` |  |
| `right` | `number` |  |
| `top` | `number` |  |
| `bottom` | `number` |  |

### C_UI.GetTopRightNotchSafeRegion

**Versions:** all flavors `[FRETM]`

```lua
left, right, top, bottom = C_UI.GetTopRightNotchSafeRegion()
```

> Region of screen right of screen notch. Zeros if no notch.

| Return | Type | Notes |
|---|---|---|
| `left` | `number` |  |
| `right` | `number` |  |
| `top` | `number` |  |
| `bottom` | `number` |  |

### C_UI.GetUIParent

**Versions:** Forever, Retail `[FR---]`

```lua
uiParent = C_UI.GetUIParent()
```

| Return | Type | Notes |
|---|---|---|
| `uiParent` | `SimpleFrame` |  |

### C_UI.GetWorldFrame

**Versions:** Forever, Retail `[FR---]`

```lua
worldFrame = C_UI.GetWorldFrame()
```

| Return | Type | Notes |
|---|---|---|
| `worldFrame` | `SimpleFrame` |  |

### C_UI.Reload

**Versions:** all flavors `[FRETM]`

```lua
C_UI.Reload()
```

### C_UI.ShouldUIParentAvoidNotch

**Versions:** all flavors `[FRETM]`

```lua
willAvoidNotch = C_UI.ShouldUIParentAvoidNotch()
```

> UIParent will shift down to avoid notch if true. This does not mean there is a notch.

| Return | Type | Notes |
|---|---|---|
| `willAvoidNotch` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [NOTCHED_DISPLAY_MODE_CHANGED](#notched_display_mode_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UI_SCALE_CHANGED](#ui_scale_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### NOTCHED_DISPLAY_MODE_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UI_SCALE_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
