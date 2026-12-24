# C_KeyBindings

- **Present in:** all flavors
- **Namespace:** `C_KeyBindings` (functions are called as `C_KeyBindings.Name(...)`)
- **Blizzard system name(s):** KeyBindings
- **Source file(s):** `KeyBindingsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ActivateBindingContext](#c_keybindingsactivatebindingcontext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeactivateBindingContext](#c_keybindingsdeactivatebindingcontext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBindingByKey](#c_keybindingsgetbindingbykey) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBindingContextForAction](#c_keybindingsgetbindingcontextforaction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBindingIndex](#c_keybindingsgetbindingindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCustomBindingType](#c_keybindingsgetcustombindingtype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSearchTagsForAction](#c_keybindingsgetsearchtagsforaction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTurnStrafeStyle](#c_keybindingsgetturnstrafestyle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsBindingContextActive](#c_keybindingsisbindingcontextactive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTurnStrafeStyle](#c_keybindingssetturnstrafestyle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UpdateTurnStrafeBindingsForCharacter](#c_keybindingsupdateturnstrafebindingsforcharacter) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_KeyBindings.ActivateBindingContext

**Versions:** all flavors `[FRETM]`

```lua
C_KeyBindings.ActivateBindingContext(newContext)
```

| Argument | Type | Notes |
|---|---|---|
| `newContext` | [`BindingContext`](#bindingcontext) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.DeactivateBindingContext

**Versions:** all flavors `[FRETM]`

```lua
C_KeyBindings.DeactivateBindingContext(context)
```

| Argument | Type | Notes |
|---|---|---|
| `context` | [`BindingContext`](#bindingcontext) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.GetBindingByKey

**Versions:** all flavors `[FRETM]`

```lua
binding = C_KeyBindings.GetBindingByKey(action, context?)
```

| Argument | Type | Notes |
|---|---|---|
| `action` | `cstring` |  |
| `context` | [`BindingContext?`](#bindingcontext) |  |

| Return | Type | Notes |
|---|---|---|
| `binding` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.GetBindingContextForAction

**Versions:** all flavors `[FRETM]`

```lua
context = C_KeyBindings.GetBindingContextForAction(action)
```

| Argument | Type | Notes |
|---|---|---|
| `action` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `context` | [`BindingContext?`](#bindingcontext) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.GetBindingIndex

**Versions:** all flavors `[FRETM]`

```lua
bindingIndex = C_KeyBindings.GetBindingIndex(action)
```

| Argument | Type | Notes |
|---|---|---|
| `action` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `bindingIndex` | `luaIndex?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.GetCustomBindingType

**Versions:** all flavors `[FRETM]`

```lua
customBindingType = C_KeyBindings.GetCustomBindingType(bindingIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bindingIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `customBindingType` | [`CustomBindingType?`](#custombindingtype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.GetSearchTagsForAction

**Versions:** all flavors `[FRETM]`

```lua
searchTags = C_KeyBindings.GetSearchTagsForAction(action)
```

| Argument | Type | Notes |
|---|---|---|
| `action` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `searchTags` | `string[]?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.GetTurnStrafeStyle

**Versions:** all flavors `[FRETM]`

```lua
style = C_KeyBindings.GetTurnStrafeStyle()
```

| Return | Type | Notes |
|---|---|---|
| `style` | [`TurnStrafeStyle`](#turnstrafestyle) |  |

### C_KeyBindings.IsBindingContextActive

**Versions:** all flavors `[FRETM]`

```lua
isActive = C_KeyBindings.IsBindingContextActive(context)
```

| Argument | Type | Notes |
|---|---|---|
| `context` | [`BindingContext`](#bindingcontext) |  |

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.SetTurnStrafeStyle

**Versions:** all flavors `[FRETM]`

```lua
C_KeyBindings.SetTurnStrafeStyle(style)
```

> Can only set to Modern or Legacy.

| Argument | Type | Notes |
|---|---|---|
| `style` | [`TurnStrafeStyle`](#turnstrafestyle) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.UpdateTurnStrafeBindingsForCharacter

**Versions:** all flavors `[FRETM]`

```lua
C_KeyBindings.UpdateTurnStrafeBindingsForCharacter()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BINDINGS_LOADED](#bindings_loaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MODIFIER_STATE_CHANGED](#modifier_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NOTIFY_TURN_STRAFE_CHANGE](#notify_turn_strafe_change) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_BINDINGS](#update_bindings) | ✓ | ✓ | ✓ | ✓ | ✓ |

### BINDINGS_LOADED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### MODIFIER_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `key` | `cstring` |  |
| `down` | `number` |  |

Flags: `SynchronousEvent`

### NOTIFY_TURN_STRAFE_CHANGE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_BINDINGS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### BindingContext

Lua: `Enum.BindingContext`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `None` | 0 |
| `HousingEditor` | 1 |
| `HousingEditorBasicDecorMode` | 2 |
| `HousingEditorExpertDecorMode` | 3 |
| `HousingEditorCustomizeMode` | 4 |
| `HousingEditorCleanupMode` | 5 |
| `HousingEditorLayoutMode` | 6 |
| `HousingEditorBasicAndExpertDecorMode` | 7 |
| `HousingEditorExteriorCustomizationMode` | 8 |
| `GamepadModeInGameCore` | 9 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `None` | 0 |
| `HousingEditor` | 1 |
| `HousingEditorBasicDecorMode` | 2 |
| `HousingEditorExpertDecorMode` | 3 |
| `HousingEditorCustomizeMode` | 4 |
| `HousingEditorCleanupMode` | 5 |
| `HousingEditorLayoutMode` | 6 |
| `HousingEditorBasicAndExpertDecorMode` | 7 |
| `HousingEditorExteriorCustomizationMode` | 8 |
| `ReservedFutureFeatureBinding01` | 9 |

### BindingSet

Lua: `Enum.BindingSet`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Default` | 0 |
| `Account` | 1 |
| `Character` | 2 |
| `Current` | 3 |

### CustomBindingType

Lua: `Enum.CustomBindingType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `VoicePushToTalk` | 0 |

### InputCommandCallback

*CallbackType* · **Versions:** all flavors `[FRETM]`

```lua
function(keystate: cstring)
```

### TurnStrafeStyle

Lua: `Enum.TurnStrafeStyle`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Modern` | 0 |
| `Legacy` | 1 |
| `Custom` | 2 |
