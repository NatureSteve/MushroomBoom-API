# C_CombatAudioAlert

- **Present in:** all flavors
- **Namespace:** `C_CombatAudioAlert` (functions are called as `C_CombatAudioAlert.Name(...)`)
- **Blizzard system name(s):** CombatAudioAlert
- **Source file(s):** `CombatAudioAlertDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddToKnownTargetingList](#c_combataudioalertaddtoknowntargetinglist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCategoryVoice](#c_combataudioalertgetcategoryvoice) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCategoryVolume](#c_combataudioalertgetcategoryvolume) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFormatSetting](#c_combataudioalertgetformatsetting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpeakerSpeed](#c_combataudioalertgetspeakerspeed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpecSetting](#c_combataudioalertgetspecsetting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetThrottle](#c_combataudioalertgetthrottle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEnabled](#c_combataudioalertisenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveFromKnownTargetingList](#c_combataudioalertremovefromknowntargetinglist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCategoryVoice](#c_combataudioalertsetcategoryvoice) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCategoryVolume](#c_combataudioalertsetcategoryvolume) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFormatSetting](#c_combataudioalertsetformatsetting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSpeakerSpeed](#c_combataudioalertsetspeakerspeed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSpecSetting](#c_combataudioalertsetspecsetting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetThrottle](#c_combataudioalertsetthrottle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SpeakText](#c_combataudioalertspeaktext) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_CombatAudioAlert.AddToKnownTargetingList

**Versions:** all flavors `[FRETM]`

```lua
added = C_CombatAudioAlert.AddToKnownTargetingList(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `added` | `bool` | SecretValue |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_CombatAudioAlert.GetCategoryVoice

**Versions:** all flavors `[FRETM]`

```lua
voice = C_CombatAudioAlert.GetCategoryVoice(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`CombatAudioAlertCategory`](CombatAudioAlertShared.md#combataudioalertcategory) |  |

| Return | Type | Notes |
|---|---|---|
| `voice` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.GetCategoryVolume

**Versions:** all flavors `[FRETM]`

```lua
volume = C_CombatAudioAlert.GetCategoryVolume(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`CombatAudioAlertCategory`](CombatAudioAlertShared.md#combataudioalertcategory) |  |

| Return | Type | Notes |
|---|---|---|
| `volume` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.GetFormatSetting

**Versions:** all flavors `[FRETM]`

```lua
formatVal = C_CombatAudioAlert.GetFormatSetting(unit, alertType)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | [`CombatAudioAlertUnit`](CombatAudioAlertShared.md#combataudioalertunit) |  |
| `alertType` | [`CombatAudioAlertType`](CombatAudioAlertShared.md#combataudioalerttype) |  |

| Return | Type | Notes |
|---|---|---|
| `formatVal` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.GetSpeakerSpeed

**Versions:** all flavors `[FRETM]`

```lua
speed = C_CombatAudioAlert.GetSpeakerSpeed()
```

| Return | Type | Notes |
|---|---|---|
| `speed` | `number` |  |

### C_CombatAudioAlert.GetSpecSetting

**Versions:** all flavors `[FRETM]`

```lua
value = C_CombatAudioAlert.GetSpecSetting(setting)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`CombatAudioAlertSpecSetting`](CombatAudioAlertShared.md#combataudioalertspecsetting) |  |

| Return | Type | Notes |
|---|---|---|
| `value` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.GetThrottle

**Versions:** all flavors `[FRETM]`

```lua
throttle = C_CombatAudioAlert.GetThrottle(throttleType)
```

| Argument | Type | Notes |
|---|---|---|
| `throttleType` | [`CombatAudioAlertThrottle`](CombatAudioAlertShared.md#combataudioalertthrottle) |  |

| Return | Type | Notes |
|---|---|---|
| `throttle` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.IsEnabled

**Versions:** all flavors `[FRETM]`

```lua
isEnabled = C_CombatAudioAlert.IsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_CombatAudioAlert.RemoveFromKnownTargetingList

**Versions:** all flavors `[FRETM]`

```lua
removed = C_CombatAudioAlert.RemoveFromKnownTargetingList(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `removed` | `bool` | SecretValue |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_CombatAudioAlert.SetCategoryVoice

**Versions:** all flavors `[FRETM]`

```lua
success = C_CombatAudioAlert.SetCategoryVoice(category, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`CombatAudioAlertCategory`](CombatAudioAlertShared.md#combataudioalertcategory) |  |
| `newVal` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.SetCategoryVolume

**Versions:** all flavors `[FRETM]`

```lua
success = C_CombatAudioAlert.SetCategoryVolume(category, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`CombatAudioAlertCategory`](CombatAudioAlertShared.md#combataudioalertcategory) |  |
| `newVal` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.SetFormatSetting

**Versions:** all flavors `[FRETM]`

```lua
success = C_CombatAudioAlert.SetFormatSetting(unit, alertType, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | [`CombatAudioAlertUnit`](CombatAudioAlertShared.md#combataudioalertunit) |  |
| `alertType` | [`CombatAudioAlertType`](CombatAudioAlertShared.md#combataudioalerttype) |  |
| `newVal` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.SetSpeakerSpeed

**Versions:** all flavors `[FRETM]`

```lua
success = C_CombatAudioAlert.SetSpeakerSpeed(newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `newVal` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.SetSpecSetting

**Versions:** all flavors `[FRETM]`

```lua
success = C_CombatAudioAlert.SetSpecSetting(setting, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`CombatAudioAlertSpecSetting`](CombatAudioAlertShared.md#combataudioalertspecsetting) |  |
| `newVal` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.SetThrottle

**Versions:** all flavors `[FRETM]`

```lua
success = C_CombatAudioAlert.SetThrottle(throttleType, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `throttleType` | [`CombatAudioAlertThrottle`](CombatAudioAlertShared.md#combataudioalertthrottle) |  |
| `newVal` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.SpeakText

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
utteranceID = C_CombatAudioAlert.SpeakText(text, category, allowOverlap)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `category` | [`CombatAudioAlertCategory`](CombatAudioAlertShared.md#combataudioalertcategory) |  |
| `allowOverlap` | `bool` | default `True` |

| Return | Type | Notes |
|---|---|---|
| `utteranceID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
C_CombatAudioAlert.SpeakText(text, category, allowOverlap)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `category` | [`CombatAudioAlertCategory`](CombatAudioAlertShared.md#combataudioalertcategory) |  |
| `allowOverlap` | `bool` | default `True` |
