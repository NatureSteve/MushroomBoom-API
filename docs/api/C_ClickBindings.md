# C_ClickBindings

- **Present in:** Retail
- **Namespace:** `C_ClickBindings` (functions are called as `C_ClickBindings.Name(...)`)
- **Blizzard system name(s):** ClickBindings
- **Source file(s):** `ClickBindingsDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CanSpellBeClickBound](#c_clickbindingscanspellbeclickbound) | ✓ | · | · | · |
| [ExecuteBinding](#c_clickbindingsexecutebinding) | ✓ | · | · | · |
| [GetBindingType](#c_clickbindingsgetbindingtype) | ✓ | · | · | · |
| [GetEffectiveInteractionButton](#c_clickbindingsgeteffectiveinteractionbutton) | ✓ | · | · | · |
| [GetProfileInfo](#c_clickbindingsgetprofileinfo) | ✓ | · | · | · |
| [GetTutorialShown](#c_clickbindingsgettutorialshown) | ✓ | · | · | · |
| [ResetCurrentProfile](#c_clickbindingsresetcurrentprofile) | ✓ | · | · | · |
| [SetProfileByInfo](#c_clickbindingssetprofilebyinfo) | ✓ | · | · | · |
| [SetTutorialShown](#c_clickbindingssettutorialshown) | ✓ | · | · | · |

### C_ClickBindings.CanSpellBeClickBound

**Versions:** Retail `[R---]`

```lua
canBeBound = C_ClickBindings.CanSpellBeClickBound(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` | Base spellID for spell, spellID for PetAction |

| Return | Type | Notes |
|---|---|---|
| `canBeBound` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ClickBindings.ExecuteBinding

**Versions:** Retail `[R---]`

```lua
C_ClickBindings.ExecuteBinding(targetToken, button, modifiers)
```

| Argument | Type | Notes |
|---|---|---|
| `targetToken` | `cstring` |  |
| `button` | `cstring` |  |
| `modifiers` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_ClickBindings.GetBindingType

**Versions:** Retail `[R---]`

```lua
type = C_ClickBindings.GetBindingType(button, modifiers)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `cstring` |  |
| `modifiers` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `type` | [`ClickBindingType`](ClickBindingsConstants.md#clickbindingtype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClickBindings.GetEffectiveInteractionButton

**Versions:** Retail `[R---]`

```lua
effectiveButton = C_ClickBindings.GetEffectiveInteractionButton(button, modifiers)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `cstring` |  |
| `modifiers` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `effectiveButton` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClickBindings.GetProfileInfo

**Versions:** Retail `[R---]`

```lua
infoVec = C_ClickBindings.GetProfileInfo()
```

| Return | Type | Notes |
|---|---|---|
| `infoVec` | [`ClickBindingInfo[]`](ClickBindingsConstants.md#clickbindinginfo) |  |

### C_ClickBindings.GetTutorialShown

**Versions:** Retail `[R---]`

```lua
tutorialShown = C_ClickBindings.GetTutorialShown()
```

| Return | Type | Notes |
|---|---|---|
| `tutorialShown` | `bool` |  |

### C_ClickBindings.ResetCurrentProfile

**Versions:** Retail `[R---]`

```lua
C_ClickBindings.ResetCurrentProfile()
```

Flags: `HasRestrictions`

### C_ClickBindings.SetProfileByInfo

**Versions:** Retail `[R---]`

```lua
C_ClickBindings.SetProfileByInfo(infoVec)
```

| Argument | Type | Notes |
|---|---|---|
| `infoVec` | [`ClickBindingInfo[]`](ClickBindingsConstants.md#clickbindinginfo) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_ClickBindings.SetTutorialShown

**Versions:** Retail `[R---]`

```lua
C_ClickBindings.SetTutorialShown()
```

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CLICKBINDINGS_SET_HIGHLIGHTS_SHOWN](#clickbindings_set_highlights_shown) | ✓ | · | · | · |

### CLICKBINDINGS_SET_HIGHLIGHTS_SHOWN

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `showHighlights` | `bool` |  |

Flags: `SynchronousEvent`
