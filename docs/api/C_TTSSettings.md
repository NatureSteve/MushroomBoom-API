# C_TTSSettings

- **Present in:** all flavors
- **Namespace:** `C_TTSSettings` (functions are called as `C_TTSSettings.Name(...)`)
- **Blizzard system name(s):** TTSSettings
- **Source file(s):** `TTSSettingsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetChannelEnabled](#c_ttssettingsgetchannelenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCharacterSettingsSaved](#c_ttssettingsgetcharactersettingssaved) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChatTypeEnabled](#c_ttssettingsgetchattypeenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSetting](#c_ttssettingsgetsetting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpeechRate](#c_ttssettingsgetspeechrate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpeechVolume](#c_ttssettingsgetspeechvolume) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetVoiceOptionID](#c_ttssettingsgetvoiceoptionid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetVoiceOptionName](#c_ttssettingsgetvoiceoptionname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MarkCharacterSettingsSaved](#c_ttssettingsmarkcharactersettingssaved) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetChannelEnabled](#c_ttssettingssetchannelenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetChannelKeyEnabled](#c_ttssettingssetchannelkeyenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetChatTypeEnabled](#c_ttssettingssetchattypeenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDefaultSettings](#c_ttssettingssetdefaultsettings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSetting](#c_ttssettingssetsetting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSpeechRate](#c_ttssettingssetspeechrate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSpeechVolume](#c_ttssettingssetspeechvolume) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetVoiceOption](#c_ttssettingssetvoiceoption) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetVoiceOptionName](#c_ttssettingssetvoiceoptionname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldOverrideMessage](#c_ttssettingsshouldoverridemessage) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_TTSSettings.GetChannelEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_TTSSettings.GetChannelEnabled(channelInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `channelInfo` | [`ChatChannelInfo`](ChatConstants.md#chatchannelinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.GetCharacterSettingsSaved

**Versions:** all flavors `[FRETM]`

```lua
settingsBeenSaved = C_TTSSettings.GetCharacterSettingsSaved()
```

| Return | Type | Notes |
|---|---|---|
| `settingsBeenSaved` | `bool` |  |

### C_TTSSettings.GetChatTypeEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_TTSSettings.GetChatTypeEnabled(chatName)
```

| Argument | Type | Notes |
|---|---|---|
| `chatName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.GetSetting

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_TTSSettings.GetSetting(setting)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`TtsBoolSetting`](ChatConstants.md#ttsboolsetting) |  |

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.GetSpeechRate

**Versions:** all flavors `[FRETM]`

```lua
rate = C_TTSSettings.GetSpeechRate()
```

| Return | Type | Notes |
|---|---|---|
| `rate` | `number` |  |

### C_TTSSettings.GetSpeechVolume

**Versions:** all flavors `[FRETM]`

```lua
volume = C_TTSSettings.GetSpeechVolume()
```

| Return | Type | Notes |
|---|---|---|
| `volume` | `number` |  |

### C_TTSSettings.GetVoiceOptionID

**Versions:** all flavors `[FRETM]`

```lua
voiceID = C_TTSSettings.GetVoiceOptionID(voiceType)
```

| Argument | Type | Notes |
|---|---|---|
| `voiceType` | [`TtsVoiceType`](ChatConstants.md#ttsvoicetype) |  |

| Return | Type | Notes |
|---|---|---|
| `voiceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.GetVoiceOptionName

**Versions:** all flavors `[FRETM]`

```lua
voiceName = C_TTSSettings.GetVoiceOptionName(voiceType)
```

| Argument | Type | Notes |
|---|---|---|
| `voiceType` | [`TtsVoiceType`](ChatConstants.md#ttsvoicetype) |  |

| Return | Type | Notes |
|---|---|---|
| `voiceName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.MarkCharacterSettingsSaved

**Versions:** all flavors `[FRETM]`

```lua
C_TTSSettings.MarkCharacterSettingsSaved()
```

### C_TTSSettings.SetChannelEnabled

**Versions:** all flavors `[FRETM]`

```lua
C_TTSSettings.SetChannelEnabled(channelInfo, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `channelInfo` | [`ChatChannelInfo`](ChatConstants.md#chatchannelinfo) |  |
| `newVal` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetChannelKeyEnabled

**Versions:** all flavors `[FRETM]`

```lua
C_TTSSettings.SetChannelKeyEnabled(channelKey, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `channelKey` | `string` |  |
| `newVal` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetChatTypeEnabled

**Versions:** all flavors `[FRETM]`

```lua
C_TTSSettings.SetChatTypeEnabled(chatName, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `chatName` | `cstring` |  |
| `newVal` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetDefaultSettings

**Versions:** all flavors `[FRETM]`

```lua
C_TTSSettings.SetDefaultSettings()
```

### C_TTSSettings.SetSetting

**Versions:** all flavors `[FRETM]`

```lua
C_TTSSettings.SetSetting(setting, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`TtsBoolSetting`](ChatConstants.md#ttsboolsetting) |  |
| `newVal` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetSpeechRate

**Versions:** all flavors `[FRETM]`

```lua
C_TTSSettings.SetSpeechRate(newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `newVal` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetSpeechVolume

**Versions:** all flavors `[FRETM]`

```lua
C_TTSSettings.SetSpeechVolume(newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `newVal` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetVoiceOption

**Versions:** all flavors `[FRETM]`

```lua
C_TTSSettings.SetVoiceOption(voiceType, voiceID)
```

| Argument | Type | Notes |
|---|---|---|
| `voiceType` | [`TtsVoiceType`](ChatConstants.md#ttsvoicetype) |  |
| `voiceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetVoiceOptionName

**Versions:** all flavors `[FRETM]`

```lua
C_TTSSettings.SetVoiceOptionName(voiceType, voiceName)
```

| Argument | Type | Notes |
|---|---|---|
| `voiceType` | [`TtsVoiceType`](ChatConstants.md#ttsvoicetype) |  |
| `voiceName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.ShouldOverrideMessage

**Versions:** all flavors `[FRETM]`

```lua
overrideMessage = C_TTSSettings.ShouldOverrideMessage(language, messageText)
```

| Argument | Type | Notes |
|---|---|---|
| `language` | `number` |  |
| `messageText` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `overrideMessage` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
