# ChatConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ChatConstants
- **Source file(s):** `ChatConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### ChannelPlayerFlags

Lua: `Enum.ChannelPlayerFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `ChannelPlayerNone` | 0 |
| `ChannelPlayerOwner` | 1 |
| `ChannelPlayerModerator` | 2 |
| `ChannelPlayerTextAllow` | 4 |
| `ChannelPlayerHidden` | 8 |

### ChatChannelInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `shortcut` | `cstring` |  |
| `localID` | `number` |  |
| `instanceID` | `number` |  |
| `zoneChannelID` | `number` |  |
| `channelType` | [`PermanentChatChannelType`](#permanentchatchanneltype) |  |

### ChatChannelRuleset

Lua: `Enum.ChatChannelRuleset`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Mentor` | 1 |
| `Disabled` | 2 |
| `ChromieTimeCataclysm` | 3 |
| `ChromieTimeBuringCrusade` | 4 |
| `ChromieTimeWrath` | 5 |
| `ChromieTimeMists` | 6 |
| `ChromieTimeWoD` | 7 |
| `ChromieTimeLegion` | 8 |

### ChatChannelType

Lua: `Enum.ChatChannelType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Name | Value |
|---|---|
| `None` | 0 |
| `Custom` | 1 |
| `PrivateParty` | 2 |
| `PublicParty` | 3 |
| `Communities` | 4 |
| `DiscordParty` | 5 |
| `DiscordGuild` | 6 |
| `DiscordSolo` | 7 |

**In Retail:**

| Name | Value |
|---|---|
| `None` | 0 |
| `Custom` | 1 |
| `PrivateParty` | 2 |
| `PublicParty` | 3 |
| `Communities` | 4 |
| `DiscordParty` | 5 |
| `DiscordSolo` | 6 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `None` | 0 |
| `Custom` | 1 |
| `PrivateParty` | 2 |
| `PublicParty` | 3 |
| `Communities` | 4 |

### ChatFrameConstants

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `MaxChatWindows` | `number` | `10` |
| `MaxChatChannels` | `number` | `20` |
| `MaxCharacterNameBytes` | `number` | `FULLNAME_MAX_CHAR` |

### ChatToxityFilterOptOut

Lua: `Enum.ChatToxityFilterOptOut`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `FilterAll` | 0 |
| `ExcludeFilterFriend` | 1 |
| `ExcludeFilterGuild` | 2 |
| `ExcludeFilterAll` | 4294967295 |

### ChatWhisperTargetStatus

Lua: `Enum.ChatWhisperTargetStatus`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `CanWhisper` | 0 |
| `CanWhisperGuild` | 1 |
| `Offline` | 2 |
| `WrongFaction` | 3 |

### ExcludedCensorSources

Lua: `Enum.ExcludedCensorSources`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Friends` | 1 |
| `Guild` | 2 |
| `Reserve1` | 4 |
| `Reserve2` | 8 |
| `Reserve3` | 16 |
| `Reserve4` | 32 |
| `Reserve5` | 64 |
| `Reserve6` | 128 |
| `All` | 255 |

### LanguageFlag

Lua: `Enum.LanguageFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `IsExotic` | 1 |
| `HiddenFromPlayer` | 2 |
| `HideLanguageNameInChat` | 4 |

### PermanentChatChannelType

Lua: `Enum.PermanentChatChannelType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Zone` | 1 |
| `Communities` | 2 |
| `Custom` | 3 |

### RegisterAddonMessagePrefixResult

Lua: `Enum.RegisterAddonMessagePrefixResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `DuplicatePrefix` | 1 |
| `InvalidPrefix` | 2 |
| `MaxPrefixes` | 3 |

### SendAddonMessageResult

Lua: `Enum.SendAddonMessageResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `InvalidPrefix` | 1 |
| `InvalidMessage` | 2 |
| `AddonMessageThrottle` | 3 |
| `InvalidChatType` | 4 |
| `NotInGroup` | 5 |
| `TargetRequired` | 6 |
| `InvalidChannel` | 7 |
| `ChannelThrottle` | 8 |
| `GeneralError` | 9 |
| `NotInGuild` | 10 |
| `AddOnMessageLockdown` | 11 |
| `TargetOffline` | 12 |

### TTSConstants

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `TTSRateMin` | `number` | `-10` |
| `TTSRateMax` | `number` | `10` |
| `TTSRateDefault` | `number` | `0` |
| `TTSVolumeMin` | `number` | `0` |
| `TTSVolumeMax` | `number` | `100` |
| `TTSVolumeDefault` | `number` | `100` |

### TtsBoolSetting

Lua: `Enum.TtsBoolSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `PlaySoundSeparatingChatLineBreaks` | 0 |
| `AddCharacterNameToSpeech` | 1 |
| `PlayActivitySoundWhenNotFocused` | 2 |
| `AlternateSystemVoice` | 3 |
| `NarrateMyMessages` | 4 |

### TtsVoiceType

Lua: `Enum.TtsVoiceType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Standard` | 0 |
| `Alternate` | 1 |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RestrictedForMacroChatMessages` | Precondition |  | ✓ | ✓ | ✓ | ✓ | ✓ |
