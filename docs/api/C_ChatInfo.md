# C_ChatInfo

- **Present in:** all flavors
- **Namespace:** `C_ChatInfo` (functions are called as `C_ChatInfo.Name(...)`)
- **Blizzard system name(s):** ChatInfo
- **Source file(s):** `ChatInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AreOutgoingAddonChatMessagesRestricted](#c_chatinfoareoutgoingaddonchatmessagesrestricted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanPlayerSpeakLanguage](#c_chatinfocanplayerspeaklanguage) | ✓ | ✓ | · | · | · |
| [CanReportPlayer](#c_chatinfocanreportplayer) | · | · | ✓ | ✓ | ✓ |
| [CancelEmote](#c_chatinfocancelemote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DropCautionaryChatMessage](#c_chatinfodropcautionarychatmessage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChannelInfoFromIdentifier](#c_chatinfogetchannelinfofromidentifier) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChannelRosterInfo](#c_chatinfogetchannelrosterinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChannelRuleset](#c_chatinfogetchannelruleset) | ✓ | ✓ | · | · | · |
| [GetChannelRulesetForChannelID](#c_chatinfogetchannelrulesetforchannelid) | ✓ | ✓ | · | · | · |
| [GetChannelShortcut](#c_chatinfogetchannelshortcut) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChannelShortcutForChannelID](#c_chatinfogetchannelshortcutforchannelid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChatLineSenderGUID](#c_chatinfogetchatlinesenderguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChatLineSenderName](#c_chatinfogetchatlinesendername) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChatLineText](#c_chatinfogetchatlinetext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChatTypeName](#c_chatinfogetchattypename) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClubStreamIDs](#c_chatinfogetclubstreamids) | ✓ | ✓ | · | · | · |
| [GetColorForChatType](#c_chatinfogetcolorforchattype) | ✓ | ✓ | · | · | · |
| [GetGeneralChannelID](#c_chatinfogetgeneralchannelid) | ✓ | ✓ | · | · | · |
| [GetGeneralChannelLocalID](#c_chatinfogetgeneralchannellocalid) | ✓ | ✓ | · | · | · |
| [GetMentorChannelID](#c_chatinfogetmentorchannelid) | ✓ | ✓ | · | · | · |
| [GetNumActiveChannels](#c_chatinfogetnumactivechannels) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumReservedChatWindows](#c_chatinfogetnumreservedchatwindows) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRegisteredAddonMessagePrefixes](#c_chatinfogetregisteredaddonmessageprefixes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InChatMessagingLockdown](#c_chatinfoinchatmessaginglockdown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAddonMessagePrefixRegistered](#c_chatinfoisaddonmessageprefixregistered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsChannelRegional](#c_chatinfoischannelregional) | ✓ | ✓ | · | · | · |
| [IsChannelRegionalForChannelID](#c_chatinfoischannelregionalforchannelid) | ✓ | ✓ | · | · | · |
| [IsChatLineCensored](#c_chatinfoischatlinecensored) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsLoggingChat](#c_chatinfoisloggingchat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsLoggingCombat](#c_chatinfoisloggingcombat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPartyChannelType](#c_chatinfoispartychanneltype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRegionalServiceAvailable](#c_chatinfoisregionalserviceavailable) | ✓ | ✓ | · | · | · |
| [IsTimerunningPlayer](#c_chatinfoistimerunningplayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValidChatLine](#c_chatinfoisvalidchatline) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValidCombatFilterName](#c_chatinfoisvalidcombatfiltername) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PerformEmote](#c_chatinfoperformemote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RegisterAddonMessagePrefix](#c_chatinforegisteraddonmessageprefix) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReplaceIconAndGroupExpressions](#c_chatinforeplaceiconandgroupexpressions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReportServerLag](#c_chatinforeportserverlag) | · | · | ✓ | ✓ | ✓ |
| [RequestCanLocalWhisperTarget](#c_chatinforequestcanlocalwhispertarget) | ✓ | ✓ | · | · | · |
| [ResetDefaultZoneChannels](#c_chatinforesetdefaultzonechannels) | ✓ | ✓ | · | · | · |
| [SendAddonMessage](#c_chatinfosendaddonmessage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendAddonMessageLogged](#c_chatinfosendaddonmessagelogged) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendCautionaryChatMessage](#c_chatinfosendcautionarychatmessage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendChatMessage](#c_chatinfosendchatmessage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SwapChatChannelsByChannelIndex](#c_chatinfoswapchatchannelsbychannelindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UncensorChatLine](#c_chatinfouncensorchatline) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_ChatInfo.AreOutgoingAddonChatMessagesRestricted

**Versions:** all flavors `[FRETM]`

```lua
isRestricted = C_ChatInfo.AreOutgoingAddonChatMessagesRestricted()
```

> Returns false if addons are allowed to send outgoing chat messages. This is controlled on a realm-by-realm basis (tournament realms allow it), and the ability for addons to receive comms is controlled separately.

| Return | Type | Notes |
|---|---|---|
| `isRestricted` | `bool` |  |

### C_ChatInfo.CanPlayerSpeakLanguage

**Versions:** Forever, Retail `[FR---]`

```lua
canSpeakLanguage = C_ChatInfo.CanPlayerSpeakLanguage(languageId)
```

| Argument | Type | Notes |
|---|---|---|
| `languageId` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canSpeakLanguage` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.CanReportPlayer

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
canReport = C_ChatInfo.CanReportPlayer(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `canReport` | `bool` |  |

### C_ChatInfo.CancelEmote

**Versions:** all flavors `[FRETM]`

```lua
C_ChatInfo.CancelEmote()
```

### C_ChatInfo.DropCautionaryChatMessage

**Versions:** all flavors `[FRETM]`

```lua
C_ChatInfo.DropCautionaryChatMessage(confirmNumber)
```

| Argument | Type | Notes |
|---|---|---|
| `confirmNumber` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChannelInfoFromIdentifier

**Versions:** all flavors `[FRETM]`

```lua
info = C_ChatInfo.GetChannelInfoFromIdentifier(channelIdentifier)
```

| Argument | Type | Notes |
|---|---|---|
| `channelIdentifier` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`ChatChannelInfo?`](ChatConstants.md#chatchannelinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChannelRosterInfo

**Versions:** all flavors `[FRETM]`

```lua
name, owner, moderator, guid = C_ChatInfo.GetChannelRosterInfo(channelIndex, rosterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `channelIndex` | `luaIndex` |  |
| `rosterIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `owner` | `bool` |  |
| `moderator` | `bool` |  |
| `guid` | `WOWGUID` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChannelRuleset

**Versions:** Forever, Retail `[FR---]`

```lua
ruleset = C_ChatInfo.GetChannelRuleset(channelIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `channelIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `ruleset` | [`ChatChannelRuleset`](ChatConstants.md#chatchannelruleset) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChannelRulesetForChannelID

**Versions:** Forever, Retail `[FR---]`

```lua
ruleset = C_ChatInfo.GetChannelRulesetForChannelID(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `ruleset` | [`ChatChannelRuleset`](ChatConstants.md#chatchannelruleset) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChannelShortcut

**Versions:** all flavors `[FRETM]`

```lua
shortcut = C_ChatInfo.GetChannelShortcut(channelIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `channelIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `shortcut` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChannelShortcutForChannelID

**Versions:** all flavors `[FRETM]`

```lua
shortcut = C_ChatInfo.GetChannelShortcutForChannelID(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `shortcut` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChatLineSenderGUID

**Versions:** all flavors `[FRETM]`

```lua
guid = C_ChatInfo.GetChatLineSenderGUID(chatLine)
```

| Argument | Type | Notes |
|---|---|---|
| `chatLine` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChatLineSenderName

**Versions:** all flavors `[FRETM]`

```lua
name = C_ChatInfo.GetChatLineSenderName(chatLine)
```

| Argument | Type | Notes |
|---|---|---|
| `chatLine` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChatLineText

**Versions:** all flavors `[FRETM]`

```lua
text = C_ChatInfo.GetChatLineText(chatLine)
```

| Argument | Type | Notes |
|---|---|---|
| `chatLine` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChatTypeName

**Versions:** all flavors `[FRETM]`

```lua
name = C_ChatInfo.GetChatTypeName(typeID)
```

| Argument | Type | Notes |
|---|---|---|
| `typeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetClubStreamIDs

**Versions:** Forever, Retail `[FR---]`

```lua
ids = C_ChatInfo.GetClubStreamIDs(clubID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubID` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `ids` | `ClubStreamId[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetColorForChatType

**Versions:** Forever, Retail `[FR---]`

```lua
color = C_ChatInfo.GetColorForChatType(chatType)
```

| Argument | Type | Notes |
|---|---|---|
| `chatType` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `color` | `colorRGB (ColorMixin)?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetGeneralChannelID

**Versions:** Forever, Retail `[FR---]`

```lua
channelID = C_ChatInfo.GetGeneralChannelID()
```

| Return | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

### C_ChatInfo.GetGeneralChannelLocalID

**Versions:** Forever, Retail `[FR---]`

```lua
localID = C_ChatInfo.GetGeneralChannelLocalID()
```

| Return | Type | Notes |
|---|---|---|
| `localID` | `number?` |  |

### C_ChatInfo.GetMentorChannelID

**Versions:** Forever, Retail `[FR---]`

```lua
channelID = C_ChatInfo.GetMentorChannelID()
```

| Return | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

### C_ChatInfo.GetNumActiveChannels

**Versions:** all flavors `[FRETM]`

```lua
numChannels = C_ChatInfo.GetNumActiveChannels()
```

| Return | Type | Notes |
|---|---|---|
| `numChannels` | `number` |  |

### C_ChatInfo.GetNumReservedChatWindows

**Versions:** all flavors `[FRETM]`

```lua
numReserved = C_ChatInfo.GetNumReservedChatWindows()
```

| Return | Type | Notes |
|---|---|---|
| `numReserved` | `number` |  |

### C_ChatInfo.GetRegisteredAddonMessagePrefixes

**Versions:** all flavors `[FRETM]`

```lua
registeredPrefixes = C_ChatInfo.GetRegisteredAddonMessagePrefixes()
```

| Return | Type | Notes |
|---|---|---|
| `registeredPrefixes` | `cstring[]` |  |

### C_ChatInfo.InChatMessagingLockdown

**Versions:** all flavors `[FRETM]`

```lua
isRestricted = C_ChatInfo.InChatMessagingLockdown()
```

> Returns true if API security restrictions regarding chat messaging are in effect.

| Return | Type | Notes |
|---|---|---|
| `isRestricted` | `bool` |  |

### C_ChatInfo.IsAddonMessagePrefixRegistered

**Versions:** all flavors `[FRETM]`

```lua
isRegistered = C_ChatInfo.IsAddonMessagePrefixRegistered(prefix)
```

| Argument | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isRegistered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.IsChannelRegional

**Versions:** Forever, Retail `[FR---]`

```lua
isRegional = C_ChatInfo.IsChannelRegional(channelIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `channelIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isRegional` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.IsChannelRegionalForChannelID

**Versions:** Forever, Retail `[FR---]`

```lua
isRegional = C_ChatInfo.IsChannelRegionalForChannelID(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isRegional` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.IsChatLineCensored

**Versions:** all flavors `[FRETM]`

```lua
isCensored = C_ChatInfo.IsChatLineCensored(chatLine)
```

| Argument | Type | Notes |
|---|---|---|
| `chatLine` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isCensored` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.IsLoggingChat

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_ChatInfo.IsLoggingChat()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_ChatInfo.IsLoggingCombat

**Versions:** all flavors `[FRETM]`

```lua
enabled, advanced = C_ChatInfo.IsLoggingCombat()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |
| `advanced` | `bool` |  |

### C_ChatInfo.IsPartyChannelType

**Versions:** all flavors `[FRETM]`

```lua
isPartyChannelType = C_ChatInfo.IsPartyChannelType(channelType)
```

| Argument | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType`](ChatConstants.md#chatchanneltype) |  |

| Return | Type | Notes |
|---|---|---|
| `isPartyChannelType` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.IsRegionalServiceAvailable

**Versions:** Forever, Retail `[FR---]`

```lua
available = C_ChatInfo.IsRegionalServiceAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `available` | `bool` |  |

### C_ChatInfo.IsTimerunningPlayer

**Versions:** all flavors `[FRETM]`

```lua
isTimerunning = C_ChatInfo.IsTimerunningPlayer(playerGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isTimerunning` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ChatInfo.IsValidChatLine

**Versions:** all flavors `[FRETM]`

```lua
isValid = C_ChatInfo.IsValidChatLine(chatLine?)
```

| Argument | Type | Notes |
|---|---|---|
| `chatLine` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.IsValidCombatFilterName

**Versions:** all flavors `[FRETM]`

```lua
isApproved = C_ChatInfo.IsValidCombatFilterName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isApproved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.PerformEmote

**Versions:** all flavors `[FRETM]`

```lua
success = C_ChatInfo.PerformEmote(emoteName, targetName?, suppressMoveError)
```

| Argument | Type | Notes |
|---|---|---|
| `emoteName` | `cstring` |  |
| `targetName` | `cstring?` |  |
| `suppressMoveError` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.RegisterAddonMessagePrefix

**Versions:** all flavors `[FRETM]`

```lua
result = C_ChatInfo.RegisterAddonMessagePrefix(prefix)
```

> Registers interest in addon messages with this prefix, cannot be an empty string.

| Argument | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`RegisterAddonMessagePrefixResult`](ChatConstants.md#registeraddonmessageprefixresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.ReplaceIconAndGroupExpressions

**Versions:** all flavors `[FRETM]`

```lua
output = C_ChatInfo.ReplaceIconAndGroupExpressions(input, noIconReplacement?, noGroupReplacement?)
```

| Argument | Type | Notes |
|---|---|---|
| `input` | `string` |  |
| `noIconReplacement` | `bool?` | NeverSecret |
| `noGroupReplacement` | `bool?` | NeverSecret |

| Return | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ChatInfo.ReportServerLag

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_ChatInfo.ReportServerLag()
```

### C_ChatInfo.RequestCanLocalWhisperTarget

**Versions:** Forever, Retail `[FR---]`

```lua
C_ChatInfo.RequestCanLocalWhisperTarget(whisperTarget)
```

| Argument | Type | Notes |
|---|---|---|
| `whisperTarget` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.ResetDefaultZoneChannels

**Versions:** Forever, Retail `[FR---]`

```lua
C_ChatInfo.ResetDefaultZoneChannels()
```

### C_ChatInfo.SendAddonMessage

**Versions:** all flavors `[FRETM]`

```lua
result = C_ChatInfo.SendAddonMessage(prefix, message, chatType?, target?)
```

> Sends a text payload to other clients specified by chatChannel and target which are registered to listen for prefix.

| Argument | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `message` | `cstring` |  |
| `chatType` | `cstring?` | ChatType, defaults to SLASH_CMD_PARTY. |
| `target` | `cstring?` | Only applies for targeted channels |

| Return | Type | Notes |
|---|---|---|
| `result` | [`SendAddonMessageResult`](ChatConstants.md#sendaddonmessageresult) |  |

Flags: `SecretArguments=NotAllowed`

### C_ChatInfo.SendAddonMessageLogged

**Versions:** all flavors `[FRETM]`

```lua
result = C_ChatInfo.SendAddonMessageLogged(prefix, message, chatType?, target?)
```

> Sends a text payload to other clients specified by chatChannel and target which are registered to listen for prefix. Intended for plain text payloads; logged and throttled.

| Argument | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `message` | `cstring` |  |
| `chatType` | `cstring?` | ChatType, defaults to SLASH_CMD_PARTY. |
| `target` | `cstring?` | Only applies for targeted channels |

| Return | Type | Notes |
|---|---|---|
| `result` | [`SendAddonMessageResult?`](ChatConstants.md#sendaddonmessageresult) |  |

Flags: `SecretArguments=NotAllowed`

### C_ChatInfo.SendCautionaryChatMessage

**Versions:** all flavors `[FRETM]`

```lua
C_ChatInfo.SendCautionaryChatMessage(confirmNumber)
```

| Argument | Type | Notes |
|---|---|---|
| `confirmNumber` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.SendChatMessage

**Versions:** all flavors `[FRETM]`

```lua
C_ChatInfo.SendChatMessage(message, chatType?, languageID?, target?)
```

| Argument | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |
| `chatType` | `SendChatMessageType?` | Chat type string ('SAY', 'EMOTE', etc.). Defaults to 'SAY' if not specified. |
| `languageID` | `number?` | Language to send the message in. |
| `target` | `cstring?` | Name of the player to send a message to. Only applies to chat types that support targeted messages. |

Flags: `HasRestrictions`, `RestrictedForMacroChatMessages`, `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.SwapChatChannelsByChannelIndex

**Versions:** all flavors `[FRETM]`

```lua
C_ChatInfo.SwapChatChannelsByChannelIndex(firstChannelIndex, secondChannelIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `firstChannelIndex` | `luaIndex` |  |
| `secondChannelIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.UncensorChatLine

**Versions:** all flavors `[FRETM]`

```lua
C_ChatInfo.UncensorChatLine(chatLine)
```

| Argument | Type | Notes |
|---|---|---|
| `chatLine` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ALTERNATIVE_DEFAULT_LANGUAGE_CHANGED](#alternative_default_language_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_CHAT_MSG_ADDON](#bn_chat_msg_addon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CAN_LOCAL_WHISPER_TARGET_RESPONSE](#can_local_whisper_target_response) | ✓ | ✓ | · | · | · |
| [CAN_PLAYER_SPEAK_LANGUAGE_CHANGED](#can_player_speak_language_changed) | ✓ | ✓ | · | · | · |
| [CAUTIONARY_CHANNEL_MESSAGE](#cautionary_channel_message) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CAUTIONARY_CHAT_MESSAGE](#cautionary_chat_message) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHANNEL_COUNT_UPDATE](#channel_count_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHANNEL_FLAGS_UPDATED](#channel_flags_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHANNEL_INVITE_REQUEST](#channel_invite_request) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHANNEL_LEFT](#channel_left) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHANNEL_PASSWORD_REQUEST](#channel_password_request) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHANNEL_ROSTER_UPDATE](#channel_roster_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHANNEL_UI_UPDATE](#channel_ui_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_COMBAT_MSG_ARENA_POINTS_GAIN](#chat_combat_msg_arena_points_gain) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_LOGGING_CHANGED](#chat_logging_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_ACHIEVEMENT](#chat_msg_achievement) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_ADDON](#chat_msg_addon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_ADDON_LOGGED](#chat_msg_addon_logged) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_AFK](#chat_msg_afk) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_BG_SYSTEM_ALLIANCE](#chat_msg_bg_system_alliance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_BG_SYSTEM_HORDE](#chat_msg_bg_system_horde) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_BG_SYSTEM_NEUTRAL](#chat_msg_bg_system_neutral) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_BN](#chat_msg_bn) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_BN_INLINE_TOAST_ALERT](#chat_msg_bn_inline_toast_alert) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_BN_INLINE_TOAST_BROADCAST](#chat_msg_bn_inline_toast_broadcast) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_BN_INLINE_TOAST_BROADCAST_INFORM](#chat_msg_bn_inline_toast_broadcast_inform) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_BN_INLINE_TOAST_CONVERSATION](#chat_msg_bn_inline_toast_conversation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_BN_WHISPER](#chat_msg_bn_whisper) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_BN_WHISPER_INFORM](#chat_msg_bn_whisper_inform) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_BN_WHISPER_PLAYER_OFFLINE](#chat_msg_bn_whisper_player_offline) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_CHANNEL](#chat_msg_channel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_CHANNEL_JOIN](#chat_msg_channel_join) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_CHANNEL_LEAVE](#chat_msg_channel_leave) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_CHANNEL_LEAVE_PREVENTED](#chat_msg_channel_leave_prevented) | ✓ | ✓ | · | · | · |
| [CHAT_MSG_CHANNEL_LIST](#chat_msg_channel_list) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_CHANNEL_NOTICE](#chat_msg_channel_notice) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_CHANNEL_NOTICE_USER](#chat_msg_channel_notice_user) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_COLLECTED_APPEARANCE](#chat_msg_collected_appearance) | ✓ | ✓ | · | · | · |
| [CHAT_MSG_COMBAT_FACTION_CHANGE](#chat_msg_combat_faction_change) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_COMBAT_HONOR_GAIN](#chat_msg_combat_honor_gain) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_COMBAT_MISC_INFO](#chat_msg_combat_misc_info) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_COMBAT_XP_GAIN](#chat_msg_combat_xp_gain) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_COMMUNITIES_CHANNEL](#chat_msg_communities_channel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_CURRENCY](#chat_msg_currency) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_DND](#chat_msg_dnd) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_EMOTE](#chat_msg_emote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_FILTERED](#chat_msg_filtered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_GUILD](#chat_msg_guild) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_GUILD_ACHIEVEMENT](#chat_msg_guild_achievement) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_GUILD_DISCORD](#chat_msg_guild_discord) | ✓ | ✓ | · | · | · |
| [CHAT_MSG_GUILD_ITEM_LOOTED](#chat_msg_guild_item_looted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_IGNORED](#chat_msg_ignored) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_INSTANCE_CHAT](#chat_msg_instance_chat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_INSTANCE_CHAT_LEADER](#chat_msg_instance_chat_leader) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_LOOT](#chat_msg_loot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_MONEY](#chat_msg_money) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_MONSTER_EMOTE](#chat_msg_monster_emote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_MONSTER_PARTY](#chat_msg_monster_party) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_MONSTER_SAY](#chat_msg_monster_say) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_MONSTER_WHISPER](#chat_msg_monster_whisper) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_MONSTER_YELL](#chat_msg_monster_yell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_OFFICER](#chat_msg_officer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_OPENING](#chat_msg_opening) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_PARTY](#chat_msg_party) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_PARTY_LEADER](#chat_msg_party_leader) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_PET_BATTLE_COMBAT_LOG](#chat_msg_pet_battle_combat_log) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_PET_BATTLE_INFO](#chat_msg_pet_battle_info) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_PET_INFO](#chat_msg_pet_info) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_PING](#chat_msg_ping) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_RAID](#chat_msg_raid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_RAID_BOSS_EMOTE](#chat_msg_raid_boss_emote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_RAID_BOSS_WHISPER](#chat_msg_raid_boss_whisper) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_RAID_LEADER](#chat_msg_raid_leader) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_RAID_WARNING](#chat_msg_raid_warning) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_RESTRICTED](#chat_msg_restricted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_SAY](#chat_msg_say) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_SKILL](#chat_msg_skill) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_SYSTEM](#chat_msg_system) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_TARGETICONS](#chat_msg_targeticons) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_TEXT_EMOTE](#chat_msg_text_emote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_TRADESKILLS](#chat_msg_tradeskills) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_VOICE_TEXT](#chat_msg_voice_text) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_WHISPER](#chat_msg_whisper) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_WHISPER_INFORM](#chat_msg_whisper_inform) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_MSG_YELL](#chat_msg_yell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_REGIONAL_SEND_FAILED](#chat_regional_send_failed) | ✓ | ✓ | · | · | · |
| [CHAT_REGIONAL_STATUS_CHANGED](#chat_regional_status_changed) | ✓ | ✓ | · | · | · |
| [CHAT_SERVER_DISCONNECTED](#chat_server_disconnected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_SERVER_RECONNECTED](#chat_server_reconnected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLEAR_BOSS_EMOTES](#clear_boss_emotes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DAILY_RESET_INSTANCE_WELCOME](#daily_reset_instance_welcome) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_RESET_WARNING](#instance_reset_warning) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LANGUAGE_LIST_CHANGED](#language_list_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NOTIFY_CHAT_SUPPRESSED](#notify_chat_suppressed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_BOSS_EMOTE](#quest_boss_emote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RAID_BOSS_EMOTE](#raid_boss_emote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RAID_BOSS_WHISPER](#raid_boss_whisper) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RAID_INSTANCE_WELCOME](#raid_instance_welcome) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_CHAT_COLOR](#update_chat_color) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_CHAT_COLOR_NAME_BY_CLASS](#update_chat_color_name_by_class) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_CHAT_WINDOWS](#update_chat_windows) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_FLOATING_CHAT_WINDOWS](#update_floating_chat_windows) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ALTERNATIVE_DEFAULT_LANGUAGE_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BN_CHAT_MSG_ADDON

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `text` | `cstring` |  |
| `channel` | `cstring` |  |
| `senderID` | `number` |  |

Flags: `SynchronousEvent`

### CAN_LOCAL_WHISPER_TARGET_RESPONSE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `whisperTarget` | `WOWGUID` |  |
| `status` | [`ChatWhisperTargetStatus`](ChatConstants.md#chatwhispertargetstatus) |  |

Flags: `UniqueEvent`

### CAN_PLAYER_SPEAK_LANGUAGE_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `languageId` | `number` |  |
| `canSpeakLanguage` | `bool` |  |

Flags: `UniqueEvent`

### CAUTIONARY_CHANNEL_MESSAGE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `confirmNumber` | `number` |  |

Flags: `SynchronousEvent`

### CAUTIONARY_CHAT_MESSAGE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `chatLineID` | `number` |  |
| `confirmNumber` | `number` |  |

Flags: `SynchronousEvent`

### CHANNEL_COUNT_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `displayIndex` | `number` |  |
| `count` | `number` |  |

Flags: `SynchronousEvent`

### CHANNEL_FLAGS_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `displayIndex` | `number` |  |

Flags: `SynchronousEvent`

### CHANNEL_INVITE_REQUEST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `cstring` |  |
| `name` | `cstring` |  |

Flags: `SynchronousEvent`

### CHANNEL_LEFT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `chatChannelID` | `number` |  |
| `name` | `cstring` |  |

Flags: `SynchronousEvent`

### CHANNEL_PASSWORD_REQUEST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `cstring` |  |

Flags: `SynchronousEvent`

### CHANNEL_ROSTER_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `displayIndex` | `number` |  |
| `count` | `number` |  |

Flags: `SynchronousEvent`

### CHANNEL_UI_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CHAT_COMBAT_MSG_ARENA_POINTS_GAIN

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_LOGGING_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `whichLog` | `number` |  |
| `isEnabled` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_ACHIEVEMENT

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_ADDON

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `text` | `cstring` |  |
| `channel` | `cstring` |  |
| `sender` | `cstring` |  |
| `target` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `localID` | `number` |  |
| `name` | `cstring` |  |
| `instanceID` | `number` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_ADDON_LOGGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `text` | `cstring` |  |
| `channel` | `cstring` |  |
| `sender` | `cstring` |  |
| `target` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `localID` | `number` |  |
| `name` | `cstring` |  |
| `instanceID` | `number` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_AFK

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_BG_SYSTEM_ALLIANCE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_BG_SYSTEM_HORDE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_BG_SYSTEM_NEUTRAL

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_BN

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_BN_INLINE_TOAST_ALERT

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_BN_INLINE_TOAST_BROADCAST

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_BN_INLINE_TOAST_BROADCAST_INFORM

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_BN_INLINE_TOAST_CONVERSATION

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_BN_WHISPER

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_BN_WHISPER_INFORM

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_BN_WHISPER_PLAYER_OFFLINE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_CHANNEL

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_CHANNEL_JOIN

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_CHANNEL_LEAVE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_CHANNEL_LEAVE_PREVENTED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `channelName` | `cstring` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_CHANNEL_LIST

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_CHANNEL_NOTICE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_CHANNEL_NOTICE_USER

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_COLLECTED_APPEARANCE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

### CHAT_MSG_COMBAT_FACTION_CHANGE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_COMBAT_HONOR_GAIN

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_COMBAT_MISC_INFO

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_COMBAT_XP_GAIN

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_COMMUNITIES_CHANNEL

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_CURRENCY

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_DND

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_EMOTE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_FILTERED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_GUILD

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_GUILD_ACHIEVEMENT

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_GUILD_DISCORD

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

### CHAT_MSG_GUILD_ITEM_LOOTED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_IGNORED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_INSTANCE_CHAT

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_INSTANCE_CHAT_LEADER

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_LOOT

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_MONEY

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_MONSTER_EMOTE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_MONSTER_PARTY

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_MONSTER_SAY

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_MONSTER_WHISPER

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_MONSTER_YELL

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_OFFICER

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_OPENING

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_PARTY

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_PARTY_LEADER

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_PET_BATTLE_COMBAT_LOG

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_PET_BATTLE_INFO

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_PET_INFO

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_PING

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_RAID

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_RAID_BOSS_EMOTE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_RAID_BOSS_WHISPER

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_RAID_LEADER

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_RAID_WARNING

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_RESTRICTED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_SAY

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_SKILL

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_SYSTEM

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_TARGETICONS

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_TEXT_EMOTE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_TRADESKILLS

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_VOICE_TEXT

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_WHISPER

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_WHISPER_INFORM

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_MSG_YELL

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_REGIONAL_SEND_FAILED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### CHAT_REGIONAL_STATUS_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `isServiceAvailable` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_SERVER_DISCONNECTED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isInitialMessage` | `bool?` |  |

Flags: `SynchronousEvent`

### CHAT_SERVER_RECONNECTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CLEAR_BOSS_EMOTES

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### DAILY_RESET_INSTANCE_WELCOME

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `mapname` | `cstring` |  |
| `timeLeft` | `number` |  |

Flags: `SynchronousEvent`

### INSTANCE_RESET_WARNING

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `warningMessage` | `cstring` |  |
| `timeLeft` | `number` |  |

Flags: `SynchronousEvent`

### LANGUAGE_LIST_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### NOTIFY_CHAT_SUPPRESSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### QUEST_BOSS_EMOTE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `displayTime` | `number` |  |
| `enableBossEmoteWarningSound` | `bool` |  |

Flags: `SynchronousEvent`

### RAID_BOSS_EMOTE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `displayTime` | `number` |  |
| `enableBossEmoteWarningSound` | `bool` |  |

Flags: `SynchronousEvent`

### RAID_BOSS_WHISPER

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `displayTime` | `number` |  |
| `enableBossEmoteWarningSound` | `bool` |  |

Flags: `SynchronousEvent`

### RAID_INSTANCE_WELCOME

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `mapname` | `cstring` |  |
| `timeLeft` | `number` |  |
| `locked` | `number` |  |
| `extended` | `number` |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `mapname` | `cstring` |  |
| `daysLeft` | `number` |  |
| `hoursLeft` | `number` |  |
| `minutesLeft` | `number` |  |
| `locked` | `number` |  |

Flags: `SynchronousEvent`

### UPDATE_CHAT_COLOR

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `r` | `number` |  |
| `g` | `number` |  |
| `b` | `number` |  |

Flags: `SynchronousEvent`

### UPDATE_CHAT_COLOR_NAME_BY_CLASS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `colorNameByClass` | `bool` |  |

Flags: `SynchronousEvent`

### UPDATE_CHAT_WINDOWS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_FLOATING_CHAT_WINDOWS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ChatMessageEventParams

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | NeverSecret |
| `channelName` | `cstring` | NeverSecret |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | NeverSecret |
| `zoneChannelID` | `number` | NeverSecret |
| `channelIndex` | `number` | NeverSecret |
| `channelBaseName` | `cstring` | NeverSecret |
| `languageID` | `number` | NeverSecret |
| `lineID` | `number` | NeverSecret |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | NeverSecret |
| `isSubtitle` | `bool` | NeverSecret |
| `hideSenderInLetterbox` | `bool` | NeverSecret |
| `suppressRaidIcons` | `bool` | NeverSecret |
| `discordInfo` | [`DiscordChatInfo`](DiscordConstants.md#discordchatinfo) |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` |  |
| `channelName` | `cstring` |  |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `channelIndex` | `number` |  |
| `channelBaseName` | `cstring` |  |
| `languageID` | `number` |  |
| `lineID` | `number` |  |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` |  |
| `isSubtitle` | `bool` |  |
| `hideSenderInLetterbox` | `bool` |  |
| `suppressRaidIcons` | `bool` |  |

### SendChatMessageParams

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |
| `chatType` | `SendChatMessageType?` | Chat type string ('SAY', 'EMOTE', etc.). Defaults to 'SAY' if not specified. |
| `languageID` | `number?` | Language to send the message in. |
| `target` | `cstring?` | Name of the player to send a message to. Only applies to chat types that support targeted messages. |
