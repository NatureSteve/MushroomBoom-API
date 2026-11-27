# C_CombatAudioAlert

- **Present in:** all flavors
- **Namespace:** `C_CombatAudioAlert` (functions are called as `C_CombatAudioAlert.Name(...)`)
- **Blizzard system name(s):** CombatAudioAlert
- **Source file(s):** `CombatAudioAlertDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AddToKnownTargetingList](#c_combataudioalertaddtoknowntargetinglist) | ✓ | ✓ | ✓ | ✓ |
| [GetCategoryVoice](#c_combataudioalertgetcategoryvoice) | ✓ | ✓ | ✓ | ✓ |
| [GetCategoryVolume](#c_combataudioalertgetcategoryvolume) | ✓ | ✓ | ✓ | ✓ |
| [GetFormatSetting](#c_combataudioalertgetformatsetting) | ✓ | ✓ | ✓ | ✓ |
| [GetSpeakerSpeed](#c_combataudioalertgetspeakerspeed) | ✓ | ✓ | ✓ | ✓ |
| [GetSpecSetting](#c_combataudioalertgetspecsetting) | ✓ | ✓ | ✓ | ✓ |
| [GetThrottle](#c_combataudioalertgetthrottle) | ✓ | ✓ | ✓ | ✓ |
| [IsEnabled](#c_combataudioalertisenabled) | ✓ | ✓ | ✓ | ✓ |
| [RemoveFromKnownTargetingList](#c_combataudioalertremovefromknowntargetinglist) | ✓ | ✓ | ✓ | ✓ |
| [SetCategoryVoice](#c_combataudioalertsetcategoryvoice) | ✓ | ✓ | ✓ | ✓ |
| [SetCategoryVolume](#c_combataudioalertsetcategoryvolume) | ✓ | ✓ | ✓ | ✓ |
| [SetFormatSetting](#c_combataudioalertsetformatsetting) | ✓ | ✓ | ✓ | ✓ |
| [SetSpeakerSpeed](#c_combataudioalertsetspeakerspeed) | ✓ | ✓ | ✓ | ✓ |
| [SetSpecSetting](#c_combataudioalertsetspecsetting) | ✓ | ✓ | ✓ | ✓ |
| [SetThrottle](#c_combataudioalertsetthrottle) | ✓ | ✓ | ✓ | ✓ |
| [SpeakText](#c_combataudioalertspeaktext) | ✓ | ✓ | ✓ | ✓ |

### C_CombatAudioAlert.AddToKnownTargetingList

**Versions:** all flavors `[RETM]`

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

### C_CombatAudioAlert.GetCategoryVoice

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
speed = C_CombatAudioAlert.GetSpeakerSpeed()
```

| Return | Type | Notes |
|---|---|---|
| `speed` | `number` |  |

### C_CombatAudioAlert.GetSpecSetting

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
isEnabled = C_CombatAudioAlert.IsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_CombatAudioAlert.RemoveFromKnownTargetingList

**Versions:** all flavors `[RETM]`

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

### C_CombatAudioAlert.SetCategoryVoice

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

**Signature in Retail:**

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
