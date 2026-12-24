# C_ClickBindings

- **Present in:** Forever, Retail
- **Namespace:** `C_ClickBindings` (functions are called as `C_ClickBindings.Name(...)`)
- **Blizzard system name(s):** ClickBindings
- **Source file(s):** `ClickBindingsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanSpellBeClickBound](#c_clickbindingscanspellbeclickbound) | ✓ | ✓ | · | · | · |
| [ExecuteBinding](#c_clickbindingsexecutebinding) | ✓ | ✓ | · | · | · |
| [GetBindingType](#c_clickbindingsgetbindingtype) | ✓ | ✓ | · | · | · |
| [GetEffectiveInteractionButton](#c_clickbindingsgeteffectiveinteractionbutton) | ✓ | ✓ | · | · | · |
| [GetProfileInfo](#c_clickbindingsgetprofileinfo) | ✓ | ✓ | · | · | · |
| [GetTutorialShown](#c_clickbindingsgettutorialshown) | ✓ | ✓ | · | · | · |
| [ResetCurrentProfile](#c_clickbindingsresetcurrentprofile) | ✓ | ✓ | · | · | · |
| [SetProfileByInfo](#c_clickbindingssetprofilebyinfo) | ✓ | ✓ | · | · | · |
| [SetTutorialShown](#c_clickbindingssettutorialshown) | ✓ | ✓ | · | · | · |

### C_ClickBindings.CanSpellBeClickBound

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
C_ClickBindings.ExecuteBinding(targetToken, button, modifiers)
```

| Argument | Type | Notes |
|---|---|---|
| `targetToken` | `cstring` |  |
| `button` | `cstring` |  |
| `modifiers` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_ClickBindings.GetBindingType

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
infoVec = C_ClickBindings.GetProfileInfo()
```

| Return | Type | Notes |
|---|---|---|
| `infoVec` | [`ClickBindingInfo[]`](ClickBindingsConstants.md#clickbindinginfo) |  |

### C_ClickBindings.GetTutorialShown

**Versions:** Forever, Retail `[FR---]`

```lua
tutorialShown = C_ClickBindings.GetTutorialShown()
```

| Return | Type | Notes |
|---|---|---|
| `tutorialShown` | `bool` |  |

### C_ClickBindings.ResetCurrentProfile

**Versions:** Forever, Retail `[FR---]`

```lua
C_ClickBindings.ResetCurrentProfile()
```

Flags: `HasRestrictions`

### C_ClickBindings.SetProfileByInfo

**Versions:** Forever, Retail `[FR---]`

```lua
C_ClickBindings.SetProfileByInfo(infoVec)
```

| Argument | Type | Notes |
|---|---|---|
| `infoVec` | [`ClickBindingInfo[]`](ClickBindingsConstants.md#clickbindinginfo) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_ClickBindings.SetTutorialShown

**Versions:** Forever, Retail `[FR---]`

```lua
C_ClickBindings.SetTutorialShown()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CLICKBINDINGS_SET_HIGHLIGHTS_SHOWN](#clickbindings_set_highlights_shown) | ✓ | ✓ | · | · | · |

### CLICKBINDINGS_SET_HIGHLIGHTS_SHOWN

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `showHighlights` | `bool` |  |

Flags: `SynchronousEvent`
