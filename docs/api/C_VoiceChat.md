# C_VoiceChat

- **Present in:** all flavors
- **Namespace:** `C_VoiceChat` (functions are called as `C_VoiceChat.Name(...)`)
- **Blizzard system name(s):** VoiceChat
- **Source file(s):** `VoiceChatDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ActivateChannel](#c_voicechatactivatechannel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ActivateChannelTranscription](#c_voicechatactivatechanneltranscription) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BeginLocalCapture](#c_voicechatbeginlocalcapture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanAccessSettings](#c_voicechatcanaccesssettings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanPlayerUseVoiceChat](#c_voicechatcanplayerusevoicechat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateChannel](#c_voicechatcreatechannel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeactivateChannel](#c_voicechatdeactivatechannel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeactivateChannelTranscription](#c_voicechatdeactivatechanneltranscription) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EndLocalCapture](#c_voicechatendlocalcapture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveChannelID](#c_voicechatgetactivechannelid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveChannelType](#c_voicechatgetactivechanneltype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveVoiceProviderID](#c_voicechatgetactivevoiceproviderid) | ✓ | · | · | · | · |
| [GetAvailableInputDevices](#c_voicechatgetavailableinputdevices) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAvailableOutputDevices](#c_voicechatgetavailableoutputdevices) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChannel](#c_voicechatgetchannel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChannelForChannelType](#c_voicechatgetchannelforchanneltype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChannelForCommunityStream](#c_voicechatgetchannelforcommunitystream) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCommunicationMode](#c_voicechatgetcommunicationmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentVoiceChatConnectionStatusCode](#c_voicechatgetcurrentvoicechatconnectionstatuscode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInputVolume](#c_voicechatgetinputvolume) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetJoinClubVoiceChannelError](#c_voicechatgetjoinclubvoicechannelerror) | ✓ | ✓ | · | · | · |
| [GetLocalPlayerActiveChannelMemberInfo](#c_voicechatgetlocalplayeractivechannelmemberinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLocalPlayerMemberID](#c_voicechatgetlocalplayermemberid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMasterVolumeScale](#c_voicechatgetmastervolumescale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMemberGUID](#c_voicechatgetmemberguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMemberID](#c_voicechatgetmemberid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMemberInfo](#c_voicechatgetmemberinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMemberName](#c_voicechatgetmembername) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMemberVolume](#c_voicechatgetmembervolume) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOutputVolume](#c_voicechatgetoutputvolume) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPTTButtonPressedState](#c_voicechatgetpttbuttonpressedstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetProcesses](#c_voicechatgetprocesses) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPushToTalkBinding](#c_voicechatgetpushtotalkbinding) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRemoteTtsVoices](#c_voicechatgetremotettsvoices) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTtsVoices](#c_voicechatgetttsvoices) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetVADSensitivity](#c_voicechatgetvadsensitivity) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsChannelJoinPending](#c_voicechatischanneljoinpending) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDeafened](#c_voicechatisdeafened) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEnabled](#c_voicechatisenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsLoggedIn](#c_voicechatisloggedin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsMemberLocalPlayer](#c_voicechatismemberlocalplayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsMemberMuted](#c_voicechatismembermuted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsMemberMutedForAll](#c_voicechatismembermutedforall) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsMemberSilenced](#c_voicechatismembersilenced) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsMuted](#c_voicechatismuted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsParentalDisabled](#c_voicechatisparentaldisabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsParentalMuted](#c_voicechatisparentalmuted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPlayerUsingVoice](#c_voicechatisplayerusingvoice) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSilenced](#c_voicechatissilenced) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpeakForMeActive](#c_voicechatisspeakformeactive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpeakForMeAllowed](#c_voicechatisspeakformeallowed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsTranscribing](#c_voicechatistranscribing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsTranscriptionAllowed](#c_voicechatistranscriptionallowed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsVoiceChatConnected](#c_voicechatisvoicechatconnected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LeaveChannel](#c_voicechatleavechannel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Login](#c_voicechatlogin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Logout](#c_voicechatlogout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MarkChannelsDiscovered](#c_voicechatmarkchannelsdiscovered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestJoinAndActivateCommunityStreamChannel](#c_voicechatrequestjoinandactivatecommunitystreamchannel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestJoinChannelByChannelType](#c_voicechatrequestjoinchannelbychanneltype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RestoreActiveVoiceProvider](#c_voicechatrestoreactivevoiceprovider) | ✓ | · | · | · | · |
| [SetActiveVoiceProvider](#c_voicechatsetactivevoiceprovider) | ✓ | · | · | · | · |
| [SetCommunicationMode](#c_voicechatsetcommunicationmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDeafened](#c_voicechatsetdeafened) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetInputDevice](#c_voicechatsetinputdevice) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetInputVolume](#c_voicechatsetinputvolume) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMasterVolumeScale](#c_voicechatsetmastervolumescale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMemberMuted](#c_voicechatsetmembermuted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMemberVolume](#c_voicechatsetmembervolume) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMuted](#c_voicechatsetmuted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOutputDevice](#c_voicechatsetoutputdevice) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOutputVolume](#c_voicechatsetoutputvolume) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPortraitTexture](#c_voicechatsetportraittexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPushToTalkBinding](#c_voicechatsetpushtotalkbinding) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetVADSensitivity](#c_voicechatsetvadsensitivity) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldDiscoverChannels](#c_voicechatshoulddiscoverchannels) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SpeakRemoteTextSample](#c_voicechatspeakremotetextsample) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SpeakText](#c_voicechatspeaktext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StopSpeakingText](#c_voicechatstopspeakingtext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ToggleDeafened](#c_voicechattoggledeafened) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ToggleMemberMuted](#c_voicechattogglemembermuted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ToggleMuted](#c_voicechattogglemuted) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_VoiceChat.ActivateChannel

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
C_VoiceChat.ActivateChannel(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
C_VoiceChat.ActivateChannel(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.ActivateChannelTranscription

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
C_VoiceChat.ActivateChannelTranscription(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
C_VoiceChat.ActivateChannelTranscription(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.BeginLocalCapture

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.BeginLocalCapture(listenToLocalUser)
```

| Argument | Type | Notes |
|---|---|---|
| `listenToLocalUser` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.CanAccessSettings

**Versions:** all flavors `[FRETM]`

```lua
canAccess = C_VoiceChat.CanAccessSettings()
```

| Return | Type | Notes |
|---|---|---|
| `canAccess` | `bool` |  |

### C_VoiceChat.CanPlayerUseVoiceChat

**Versions:** all flavors `[FRETM]`

```lua
canUseVoiceChat = C_VoiceChat.CanPlayerUseVoiceChat()
```

| Return | Type | Notes |
|---|---|---|
| `canUseVoiceChat` | `bool` |  |

### C_VoiceChat.CreateChannel

**Versions:** all flavors `[FRETM]`

```lua
status = C_VoiceChat.CreateChannel(channelDisplayName)
```

| Argument | Type | Notes |
|---|---|---|
| `channelDisplayName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](#voicechatstatuscode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.DeactivateChannel

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
C_VoiceChat.DeactivateChannel(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
C_VoiceChat.DeactivateChannel(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.DeactivateChannelTranscription

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
C_VoiceChat.DeactivateChannelTranscription(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
C_VoiceChat.DeactivateChannelTranscription(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.EndLocalCapture

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.EndLocalCapture()
```

### C_VoiceChat.GetActiveChannelID

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
channelID = C_VoiceChat.GetActiveChannelID()
```

| Return | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID?` |  |

**Signature in Retail, Era, TBC, MoP:**

```lua
channelID = C_VoiceChat.GetActiveChannelID()
```

| Return | Type | Notes |
|---|---|---|
| `channelID` | `number?` |  |

### C_VoiceChat.GetActiveChannelType

**Versions:** all flavors `[FRETM]`

```lua
channelType = C_VoiceChat.GetActiveChannelType()
```

| Return | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType?`](ChatConstants.md#chatchanneltype) |  |

### C_VoiceChat.GetActiveVoiceProviderID

**Versions:** Forever `[F----]`

```lua
activeVoiceProviderID = C_VoiceChat.GetActiveVoiceProviderID()
```

| Return | Type | Notes |
|---|---|---|
| `activeVoiceProviderID` | [`VoiceProviderID`](#voiceproviderid) |  |

### C_VoiceChat.GetAvailableInputDevices

**Versions:** all flavors `[FRETM]`

```lua
inputDevices = C_VoiceChat.GetAvailableInputDevices()
```

| Return | Type | Notes |
|---|---|---|
| `inputDevices` | [`VoiceAudioDevice[]?`](#voiceaudiodevice) |  |

### C_VoiceChat.GetAvailableOutputDevices

**Versions:** all flavors `[FRETM]`

```lua
outputDevices = C_VoiceChat.GetAvailableOutputDevices()
```

| Return | Type | Notes |
|---|---|---|
| `outputDevices` | [`VoiceAudioDevice[]?`](#voiceaudiodevice) |  |

### C_VoiceChat.GetChannel

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
channel = C_VoiceChat.GetChannel(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

| Return | Type | Notes |
|---|---|---|
| `channel` | [`VoiceChatChannel`](#voicechatchannel) |  |

Flags: `MayReturnNothing`, `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
channel = C_VoiceChat.GetChannel(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `channel` | [`VoiceChatChannel`](#voicechatchannel) |  |

Flags: `MayReturnNothing`, `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetChannelForChannelType

**Versions:** all flavors `[FRETM]`

```lua
channel = C_VoiceChat.GetChannelForChannelType(channelType)
```

| Argument | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType`](ChatConstants.md#chatchanneltype) |  |

| Return | Type | Notes |
|---|---|---|
| `channel` | [`VoiceChatChannel`](#voicechatchannel) |  |

Flags: `MayReturnNothing`, `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetChannelForCommunityStream

**Versions:** all flavors `[FRETM]`

```lua
channel = C_VoiceChat.GetChannelForCommunityStream(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

| Return | Type | Notes |
|---|---|---|
| `channel` | [`VoiceChatChannel`](#voicechatchannel) |  |

Flags: `MayReturnNothing`, `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetCommunicationMode

**Versions:** all flavors `[FRETM]`

```lua
communicationMode = C_VoiceChat.GetCommunicationMode()
```

| Return | Type | Notes |
|---|---|---|
| `communicationMode` | [`CommunicationMode?`](#communicationmode) |  |

### C_VoiceChat.GetCurrentVoiceChatConnectionStatusCode

**Versions:** all flavors `[FRETM]`

```lua
statusCode = C_VoiceChat.GetCurrentVoiceChatConnectionStatusCode()
```

| Return | Type | Notes |
|---|---|---|
| `statusCode` | [`VoiceChatStatusCode?`](#voicechatstatuscode) |  |

### C_VoiceChat.GetInputVolume

**Versions:** all flavors `[FRETM]`

```lua
volume = C_VoiceChat.GetInputVolume()
```

| Return | Type | Notes |
|---|---|---|
| `volume` | `number?` |  |

### C_VoiceChat.GetJoinClubVoiceChannelError

**Versions:** Forever, Retail `[FR---]`

```lua
errorReason = C_VoiceChat.GetJoinClubVoiceChannelError(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `errorReason` | [`VoiceChannelErrorReason?`](#voicechannelerrorreason) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetLocalPlayerActiveChannelMemberInfo

**Versions:** all flavors `[FRETM]`

```lua
memberInfo = C_VoiceChat.GetLocalPlayerActiveChannelMemberInfo()
```

| Return | Type | Notes |
|---|---|---|
| `memberInfo` | [`VoiceChatMember?`](#voicechatmember) |  |

### C_VoiceChat.GetLocalPlayerMemberID

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
memberID = C_VoiceChat.GetLocalPlayerMemberID(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

| Return | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
memberID = C_VoiceChat.GetLocalPlayerMemberID(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `memberID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetMasterVolumeScale

**Versions:** all flavors `[FRETM]`

```lua
scale = C_VoiceChat.GetMasterVolumeScale()
```

| Return | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

### C_VoiceChat.GetMemberGUID

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
memberGUID = C_VoiceChat.GetMemberGUID(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

| Return | Type | Notes |
|---|---|---|
| `memberGUID` | `WOWGUID` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
memberGUID = C_VoiceChat.GetMemberGUID(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `memberGUID` | `WOWGUID` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetMemberID

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
memberID = C_VoiceChat.GetMemberID(channelID, memberGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `memberGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID?` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
memberID = C_VoiceChat.GetMemberID(channelID, memberGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |
| `memberGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `memberID` | `number?` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetMemberInfo

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
memberInfo = C_VoiceChat.GetMemberInfo(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

| Return | Type | Notes |
|---|---|---|
| `memberInfo` | [`VoiceChatMember?`](#voicechatmember) |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
memberInfo = C_VoiceChat.GetMemberInfo(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `memberInfo` | [`VoiceChatMember?`](#voicechatmember) |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetMemberName

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
memberName = C_VoiceChat.GetMemberName(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

| Return | Type | Notes |
|---|---|---|
| `memberName` | `string?` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
memberName = C_VoiceChat.GetMemberName(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `memberName` | `string?` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetMemberVolume

**Versions:** all flavors `[FRETM]`

```lua
volume = C_VoiceChat.GetMemberVolume(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `volume` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetOutputVolume

**Versions:** all flavors `[FRETM]`

```lua
volume = C_VoiceChat.GetOutputVolume()
```

| Return | Type | Notes |
|---|---|---|
| `volume` | `number?` |  |

### C_VoiceChat.GetPTTButtonPressedState

**Versions:** all flavors `[FRETM]`

```lua
isPressed = C_VoiceChat.GetPTTButtonPressedState()
```

| Return | Type | Notes |
|---|---|---|
| `isPressed` | `bool?` |  |

### C_VoiceChat.GetProcesses

**Versions:** all flavors `[FRETM]`

```lua
processes = C_VoiceChat.GetProcesses()
```

| Return | Type | Notes |
|---|---|---|
| `processes` | [`VoiceChatProcess[]`](#voicechatprocess) |  |

Flags: `MayReturnNothing`

### C_VoiceChat.GetPushToTalkBinding

**Versions:** all flavors `[FRETM]`

```lua
keys = C_VoiceChat.GetPushToTalkBinding()
```

| Return | Type | Notes |
|---|---|---|
| `keys` | `string[]?` |  |

### C_VoiceChat.GetRemoteTtsVoices

**Versions:** all flavors `[FRETM]`

```lua
ttsVoices = C_VoiceChat.GetRemoteTtsVoices()
```

| Return | Type | Notes |
|---|---|---|
| `ttsVoices` | [`VoiceTtsVoiceType[]`](#voicettsvoicetype) |  |

### C_VoiceChat.GetTtsVoices

**Versions:** all flavors `[FRETM]`

```lua
ttsVoices = C_VoiceChat.GetTtsVoices()
```

| Return | Type | Notes |
|---|---|---|
| `ttsVoices` | [`VoiceTtsVoiceType[]`](#voicettsvoicetype) |  |

### C_VoiceChat.GetVADSensitivity

**Versions:** all flavors `[FRETM]`

```lua
sensitivity = C_VoiceChat.GetVADSensitivity()
```

| Return | Type | Notes |
|---|---|---|
| `sensitivity` | `number?` |  |

### C_VoiceChat.IsChannelJoinPending

**Versions:** all flavors `[FRETM]`

```lua
isPending = C_VoiceChat.IsChannelJoinPending(channelType, clubId?, streamId?)
```

| Argument | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType`](ChatConstants.md#chatchanneltype) |  |
| `clubId` | `ClubId?` |  |
| `streamId` | `ClubStreamId?` |  |

| Return | Type | Notes |
|---|---|---|
| `isPending` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.IsDeafened

**Versions:** all flavors `[FRETM]`

```lua
isDeafened = C_VoiceChat.IsDeafened()
```

| Return | Type | Notes |
|---|---|---|
| `isDeafened` | `bool?` |  |

### C_VoiceChat.IsEnabled

**Versions:** all flavors `[FRETM]`

```lua
isEnabled = C_VoiceChat.IsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_VoiceChat.IsLoggedIn

**Versions:** all flavors `[FRETM]`

```lua
isLoggedIn = C_VoiceChat.IsLoggedIn()
```

| Return | Type | Notes |
|---|---|---|
| `isLoggedIn` | `bool` |  |

### C_VoiceChat.IsMemberLocalPlayer

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
isLocalPlayer = C_VoiceChat.IsMemberLocalPlayer(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

| Return | Type | Notes |
|---|---|---|
| `isLocalPlayer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
isLocalPlayer = C_VoiceChat.IsMemberLocalPlayer(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isLocalPlayer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.IsMemberMuted

**Versions:** all flavors `[FRETM]`

```lua
mutedForMe = C_VoiceChat.IsMemberMuted(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `mutedForMe` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.IsMemberMutedForAll

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
mutedForAll = C_VoiceChat.IsMemberMutedForAll(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

| Return | Type | Notes |
|---|---|---|
| `mutedForAll` | `bool?` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
mutedForAll = C_VoiceChat.IsMemberMutedForAll(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `mutedForAll` | `bool?` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.IsMemberSilenced

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
silenced = C_VoiceChat.IsMemberSilenced(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

| Return | Type | Notes |
|---|---|---|
| `silenced` | `bool?` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
silenced = C_VoiceChat.IsMemberSilenced(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `silenced` | `bool?` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.IsMuted

**Versions:** all flavors `[FRETM]`

```lua
isMuted = C_VoiceChat.IsMuted()
```

| Return | Type | Notes |
|---|---|---|
| `isMuted` | `bool?` |  |

### C_VoiceChat.IsParentalDisabled

**Versions:** all flavors `[FRETM]`

```lua
isParentalDisabled = C_VoiceChat.IsParentalDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `isParentalDisabled` | `bool` |  |

### C_VoiceChat.IsParentalMuted

**Versions:** all flavors `[FRETM]`

```lua
isParentalMuted = C_VoiceChat.IsParentalMuted()
```

| Return | Type | Notes |
|---|---|---|
| `isParentalMuted` | `bool` |  |

### C_VoiceChat.IsPlayerUsingVoice

**Versions:** all flavors `[FRETM]`

```lua
isUsingVoice = C_VoiceChat.IsPlayerUsingVoice(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isUsingVoice` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.IsSilenced

**Versions:** all flavors `[FRETM]`

```lua
isSilenced = C_VoiceChat.IsSilenced()
```

| Return | Type | Notes |
|---|---|---|
| `isSilenced` | `bool?` |  |

### C_VoiceChat.IsSpeakForMeActive

**Versions:** all flavors `[FRETM]`

```lua
isActive = C_VoiceChat.IsSpeakForMeActive()
```

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### C_VoiceChat.IsSpeakForMeAllowed

**Versions:** all flavors `[FRETM]`

```lua
isAllowed = C_VoiceChat.IsSpeakForMeAllowed()
```

| Return | Type | Notes |
|---|---|---|
| `isAllowed` | `bool` |  |

### C_VoiceChat.IsTranscribing

**Versions:** all flavors `[FRETM]`

```lua
isTranscribing = C_VoiceChat.IsTranscribing()
```

| Return | Type | Notes |
|---|---|---|
| `isTranscribing` | `bool` |  |

### C_VoiceChat.IsTranscriptionAllowed

**Versions:** all flavors `[FRETM]`

```lua
isAllowed = C_VoiceChat.IsTranscriptionAllowed()
```

| Return | Type | Notes |
|---|---|---|
| `isAllowed` | `bool` |  |

### C_VoiceChat.IsVoiceChatConnected

**Versions:** all flavors `[FRETM]`

```lua
connected = C_VoiceChat.IsVoiceChatConnected()
```

| Return | Type | Notes |
|---|---|---|
| `connected` | `bool` |  |

### C_VoiceChat.LeaveChannel

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
C_VoiceChat.LeaveChannel(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
C_VoiceChat.LeaveChannel(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.Login

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
status = C_VoiceChat.Login(channelType?)
```

| Argument | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType?`](ChatConstants.md#chatchanneltype) |  |

| Return | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](#voicechatstatuscode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
status = C_VoiceChat.Login()
```

| Return | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](#voicechatstatuscode) |  |

### C_VoiceChat.Logout

**Versions:** all flavors `[FRETM]`

```lua
status = C_VoiceChat.Logout()
```

| Return | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](#voicechatstatuscode) |  |

### C_VoiceChat.MarkChannelsDiscovered

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.MarkChannelsDiscovered()
```

> Once the UI has enumerated all channels, use this to reset the channel discovery state, it will be updated again if appropriate

### C_VoiceChat.RequestJoinAndActivateCommunityStreamChannel

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.RequestJoinAndActivateCommunityStreamChannel(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.RequestJoinChannelByChannelType

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.RequestJoinChannelByChannelType(channelType, autoActivate?)
```

| Argument | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType`](ChatConstants.md#chatchanneltype) |  |
| `autoActivate` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.RestoreActiveVoiceProvider

**Versions:** Forever `[F----]`

```lua
changed = C_VoiceChat.RestoreActiveVoiceProvider()
```

> Changes the active voice provider to the party voice provider, or to the preferred voice provider when the party has none.

| Return | Type | Notes |
|---|---|---|
| `changed` | `bool` |  |

### C_VoiceChat.SetActiveVoiceProvider

**Versions:** Forever `[F----]`

```lua
success = C_VoiceChat.SetActiveVoiceProvider(voiceProviderID)
```

> Changes the active voice provider without changing the preferred voice provider.

| Argument | Type | Notes |
|---|---|---|
| `voiceProviderID` | [`VoiceProviderID`](#voiceproviderid) |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetCommunicationMode

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SetCommunicationMode(communicationMode)
```

| Argument | Type | Notes |
|---|---|---|
| `communicationMode` | [`CommunicationMode`](#communicationmode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetDeafened

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SetDeafened(isDeafened)
```

| Argument | Type | Notes |
|---|---|---|
| `isDeafened` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetInputDevice

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SetInputDevice(deviceID)
```

| Argument | Type | Notes |
|---|---|---|
| `deviceID` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetInputVolume

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SetInputVolume(volume)
```

| Argument | Type | Notes |
|---|---|---|
| `volume` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetMasterVolumeScale

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SetMasterVolumeScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetMemberMuted

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SetMemberMuted(playerLocation, muted)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |
| `muted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetMemberVolume

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SetMemberVolume(playerLocation, volume)
```

> Adjusts member volume across all channels

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |
| `volume` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetMuted

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SetMuted(isMuted)
```

| Argument | Type | Notes |
|---|---|---|
| `isMuted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetOutputDevice

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SetOutputDevice(deviceID)
```

| Argument | Type | Notes |
|---|---|---|
| `deviceID` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetOutputVolume

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SetOutputVolume(volume)
```

| Argument | Type | Notes |
|---|---|---|
| `volume` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetPortraitTexture

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
C_VoiceChat.SetPortraitTexture(textureObject, memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `textureObject` | `SimpleTexture` |  |
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
C_VoiceChat.SetPortraitTexture(textureObject, memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `textureObject` | `SimpleTexture` |  |
| `memberID` | `number` |  |
| `channelID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetPushToTalkBinding

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SetPushToTalkBinding(keys)
```

| Argument | Type | Notes |
|---|---|---|
| `keys` | `string[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetVADSensitivity

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SetVADSensitivity(sensitivity)
```

| Argument | Type | Notes |
|---|---|---|
| `sensitivity` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.ShouldDiscoverChannels

**Versions:** all flavors `[FRETM]`

```lua
shouldDiscoverChannels = C_VoiceChat.ShouldDiscoverChannels()
```

> Use this while loading to determine if the UI should attempt to rediscover the previously joined/active voice channels

| Return | Type | Notes |
|---|---|---|
| `shouldDiscoverChannels` | `bool` |  |

### C_VoiceChat.SpeakRemoteTextSample

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SpeakRemoteTextSample(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SpeakText

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.SpeakText(voiceID, text, rate, volume, overlap)
```

> SpeakText also supports XML TTS tags on Windows including bookmarks - see SAPI XML TTS Tutorial in Microsoft's online documentation for more information.

| Argument | Type | Notes |
|---|---|---|
| `voiceID` | `number` | NeverSecret |
| `text` | `cstring` | ConditionalSecret |
| `rate` | `number` | NeverSecret |
| `volume` | `number` | NeverSecret |
| `overlap` | `bool` | default `False`; NeverSecret |

Flags: `SecretArguments=AllowedWhenTainted`

### C_VoiceChat.StopSpeakingText

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.StopSpeakingText()
```

### C_VoiceChat.ToggleDeafened

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.ToggleDeafened()
```

### C_VoiceChat.ToggleMemberMuted

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.ToggleMemberMuted(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.ToggleMuted

**Versions:** all flavors `[FRETM]`

```lua
C_VoiceChat.ToggleMuted()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [VOICE_CHAT_ACTIVE_INPUT_DEVICE_UPDATED](#voice_chat_active_input_device_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_ACTIVE_OUTPUT_DEVICE_UPDATED](#voice_chat_active_output_device_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_ACTIVE_VOICE_PROVIDER_CHANGED](#voice_chat_active_voice_provider_changed) | ✓ | · | · | · | · |
| [VOICE_CHAT_AUDIO_CAPTURE_ENERGY](#voice_chat_audio_capture_energy) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_AUDIO_CAPTURE_STARTED](#voice_chat_audio_capture_started) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_AUDIO_CAPTURE_STOPPED](#voice_chat_audio_capture_stopped) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_ACTIVATED](#voice_chat_channel_activated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_DEACTIVATED](#voice_chat_channel_deactivated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_DISPLAY_NAME_CHANGED](#voice_chat_channel_display_name_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_JOINED](#voice_chat_channel_joined) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_MEMBER_ACTIVE_STATE_CHANGED](#voice_chat_channel_member_active_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_MEMBER_ADDED](#voice_chat_channel_member_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_MEMBER_ENERGY_CHANGED](#voice_chat_channel_member_energy_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_MEMBER_GUID_UPDATED](#voice_chat_channel_member_guid_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ALL_CHANGED](#voice_chat_channel_member_mute_for_all_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ME_CHANGED](#voice_chat_channel_member_mute_for_me_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_MEMBER_REMOVED](#voice_chat_channel_member_removed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_MEMBER_SILENCED_CHANGED](#voice_chat_channel_member_silenced_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_MEMBER_SPEAKING_STATE_CHANGED](#voice_chat_channel_member_speaking_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_MEMBER_STT_MESSAGE](#voice_chat_channel_member_stt_message) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_MEMBER_VOLUME_CHANGED](#voice_chat_channel_member_volume_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_MUTE_STATE_CHANGED](#voice_chat_channel_mute_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_PTT_CHANGED](#voice_chat_channel_ptt_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_REMOVED](#voice_chat_channel_removed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_TRANSCRIBING_CHANGED](#voice_chat_channel_transcribing_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_TRANSMIT_CHANGED](#voice_chat_channel_transmit_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CHANNEL_VOLUME_CHANGED](#voice_chat_channel_volume_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_COMMUNICATION_MODE_CHANGED](#voice_chat_communication_mode_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_CONNECTION_SUCCESS](#voice_chat_connection_success) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_DEAFENED_CHANGED](#voice_chat_deafened_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_DISCORD_SETTINGS_UPDATED](#voice_chat_discord_settings_updated) | ✓ | · | · | · | · |
| [VOICE_CHAT_ERROR](#voice_chat_error) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_INPUT_DEVICES_UPDATED](#voice_chat_input_devices_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_LOGIN](#voice_chat_login) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_LOGOUT](#voice_chat_logout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_MUTED_CHANGED](#voice_chat_muted_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_OUTPUT_DEVICES_UPDATED](#voice_chat_output_devices_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_PENDING_CHANNEL_JOIN_STATE](#voice_chat_pending_channel_join_state) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_PTT_BUTTON_PRESSED_STATE_CHANGED](#voice_chat_ptt_button_pressed_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_SILENCED_CHANGED](#voice_chat_silenced_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_SPEAK_FOR_ME_ACTIVE_STATUS_UPDATED](#voice_chat_speak_for_me_active_status_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_SPEAK_FOR_ME_FEATURE_STATUS_UPDATED](#voice_chat_speak_for_me_feature_status_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_TTS_PLAYBACK_BOOKMARK](#voice_chat_tts_playback_bookmark) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_TTS_PLAYBACK_FAILED](#voice_chat_tts_playback_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_TTS_PLAYBACK_FINISHED](#voice_chat_tts_playback_finished) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_TTS_PLAYBACK_STARTED](#voice_chat_tts_playback_started) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_TTS_SPEAK_TEXT_UPDATE](#voice_chat_tts_speak_text_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_TTS_VOICES_UPDATE](#voice_chat_tts_voices_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_VAD_SETTINGS_UPDATED](#voice_chat_vad_settings_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VOICE_CHAT_VOICE_PROVIDERS_AVAILABLE_CHANGED](#voice_chat_voice_providers_available_changed) | ✓ | · | · | · | · |
| [VOICE_CHAT_VOICE_PROVIDER_CHANGED](#voice_chat_voice_provider_changed) | ✓ | · | · | · | · |

### VOICE_CHAT_ACTIVE_INPUT_DEVICE_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VOICE_CHAT_ACTIVE_OUTPUT_DEVICE_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VOICE_CHAT_ACTIVE_VOICE_PROVIDER_CHANGED

**Versions:** Forever `[F----]`

| Payload | Type | Notes |
|---|---|---|
| `voiceProviderID` | [`VoiceProviderID`](#voiceproviderid) |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_AUDIO_CAPTURE_ENERGY

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isSpeaking` | `bool` |  |
| `energy` | `number` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_AUDIO_CAPTURE_STARTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VOICE_CHAT_AUDIO_CAPTURE_STOPPED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VOICE_CHAT_CHANNEL_ACTIVATED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SynchronousEvent`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_CHANNEL_DEACTIVATED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SynchronousEvent`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_CHANNEL_DISPLAY_NAME_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `channelDisplayName` | `cstring` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |
| `channelDisplayName` | `cstring` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### VOICE_CHAT_CHANNEL_JOINED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](#voicechatstatuscode) |  |
| `channelID` | `VoiceChatID` |  |
| `channelType` | [`ChatChannelType`](ChatConstants.md#chatchanneltype) |  |
| `clubId` | `ClubId?` |  |
| `streamId` | `ClubStreamId?` |  |

Flags: `SynchronousEvent`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](#voicechatstatuscode) |  |
| `channelID` | `number` |  |
| `channelType` | [`ChatChannelType`](ChatConstants.md#chatchanneltype) |  |
| `clubId` | `ClubId?` |  |
| `streamId` | `ClubStreamId?` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_CHANNEL_MEMBER_ACTIVE_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `isActive` | `bool` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |
| `isActive` | `bool` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### VOICE_CHAT_CHANNEL_MEMBER_ADDED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### VOICE_CHAT_CHANNEL_MEMBER_ENERGY_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `speakingEnergy` | `number` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |
| `speakingEnergy` | `number` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### VOICE_CHAT_CHANNEL_MEMBER_GUID_UPDATED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ALL_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `isMutedForAll` | `bool` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |
| `isMutedForAll` | `bool` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ME_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `isMutedForMe` | `bool` |  |

Flags: `SynchronousEvent`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |
| `isMutedForMe` | `bool` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_CHANNEL_MEMBER_REMOVED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### VOICE_CHAT_CHANNEL_MEMBER_SILENCED_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `isSilenced` | `bool` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |
| `isSilenced` | `bool` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### VOICE_CHAT_CHANNEL_MEMBER_SPEAKING_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `isSpeaking` | `bool` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |
| `isSpeaking` | `bool` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### VOICE_CHAT_CHANNEL_MEMBER_STT_MESSAGE

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `message` | `string` |  |
| `language` | `string` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |
| `message` | `string` |  |
| `language` | `string` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### VOICE_CHAT_CHANNEL_MEMBER_VOLUME_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `volume` | `number` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `number` |  |
| `channelID` | `number` |  |
| `volume` | `number` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### VOICE_CHAT_CHANNEL_MUTE_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `isMuted` | `bool` |  |

Flags: `SynchronousEvent`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |
| `isMuted` | `bool` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_CHANNEL_PTT_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `pushToTalkSetting` | `cstring` |  |

Flags: `SynchronousEvent`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |
| `pushToTalkSetting` | `cstring` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_CHANNEL_REMOVED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SynchronousEvent`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_CHANNEL_TRANSCRIBING_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `isTranscribing` | `bool` |  |

Flags: `SynchronousEvent`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |
| `isTranscribing` | `bool` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_CHANNEL_TRANSMIT_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `isTransmitting` | `bool` |  |

Flags: `SynchronousEvent`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |
| `isTransmitting` | `bool` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_CHANNEL_VOLUME_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `volume` | `number` |  |

Flags: `SynchronousEvent`

**Payload in Retail, Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |
| `volume` | `number` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_COMMUNICATION_MODE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `communicationMode` | [`CommunicationMode`](#communicationmode) |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_CONNECTION_SUCCESS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VOICE_CHAT_DEAFENED_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isDeafened` | `bool` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_DISCORD_SETTINGS_UPDATED

**Versions:** Forever `[F----]`

No payload.

Flags: `SynchronousEvent`

### VOICE_CHAT_ERROR

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `platformCode` | `number` |  |
| `statusCode` | [`VoiceChatStatusCode`](#voicechatstatuscode) |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_INPUT_DEVICES_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VOICE_CHAT_LOGIN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](#voicechatstatuscode) |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_LOGOUT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](#voicechatstatuscode) |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_MUTED_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isMuted` | `bool` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_OUTPUT_DEVICES_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VOICE_CHAT_PENDING_CHANNEL_JOIN_STATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType`](ChatConstants.md#chatchanneltype) |  |
| `clubId` | `ClubId?` |  |
| `streamId` | `ClubStreamId?` |  |
| `pendingJoin` | `bool` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_PTT_BUTTON_PRESSED_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isPressed` | `bool` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_SILENCED_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isSilenced` | `bool` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_SPEAK_FOR_ME_ACTIVE_STATUS_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VOICE_CHAT_SPEAK_FOR_ME_FEATURE_STATUS_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VOICE_CHAT_TTS_PLAYBACK_BOOKMARK

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `utteranceID` | `number` |  |
| `bookmarkName` | `cstring` | ConditionalSecret |

Flags: `SynchronousEvent`

### VOICE_CHAT_TTS_PLAYBACK_FAILED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `utteranceID` | `number` |  |
| `status` | [`VoiceTtsStatusCode`](#voicettsstatuscode) |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_TTS_PLAYBACK_FINISHED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `utteranceID` | `number` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_TTS_PLAYBACK_STARTED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `utteranceID` | `number` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_TTS_SPEAK_TEXT_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `status` | [`VoiceTtsStatusCode`](#voicettsstatuscode) |  |
| `utteranceID` | `number` |  |

Flags: `SynchronousEvent`

### VOICE_CHAT_TTS_VOICES_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VOICE_CHAT_VAD_SETTINGS_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VOICE_CHAT_VOICE_PROVIDERS_AVAILABLE_CHANGED

**Versions:** Forever `[F----]`

No payload.

Flags: `SynchronousEvent`

### VOICE_CHAT_VOICE_PROVIDER_CHANGED

**Versions:** Forever `[F----]`

| Payload | Type | Notes |
|---|---|---|
| `voiceProviderID` | [`VoiceProviderID`](#voiceproviderid) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CommunicationMode

Lua: `Enum.CommunicationMode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `PushToTalk` | 0 |
| `OpenMic` | 1 |

### VoiceAudioDevice

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `deviceID` | `string` |  |
| `displayName` | `string` |  |
| `isActive` | `bool` |  |
| `isSystemDefault` | `bool` |  |
| `isCommsDefault` | `bool` |  |

### VoiceChannelErrorReason

Lua: `Enum.VoiceChannelErrorReason`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Unknown` | 0 |
| `IsBattleNetChannel` | 1 |

### VoiceChatChannel

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `channelID` | `VoiceChatID` | NeverSecret |
| `channelType` | [`ChatChannelType`](ChatConstants.md#chatchanneltype) | NeverSecret |
| `clubId` | `ClubId` | NeverSecret |
| `streamId` | `ClubStreamId` | NeverSecret |
| `volume` | `number` | NeverSecret |
| `isActive` | `bool` | NeverSecret |
| `isMuted` | `bool` | NeverSecret |
| `isTransmitting` | `bool` | NeverSecret |
| `isTranscribing` | `bool` | NeverSecret |
| `members` | [`VoiceChatMember[]`](#voicechatmember) |  |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `channelID` | `number` | NeverSecret |
| `channelType` | [`ChatChannelType`](ChatConstants.md#chatchanneltype) | NeverSecret |
| `clubId` | `ClubId` | NeverSecret |
| `streamId` | `ClubStreamId` | NeverSecret |
| `volume` | `number` | NeverSecret |
| `isActive` | `bool` | NeverSecret |
| `isMuted` | `bool` | NeverSecret |
| `isTransmitting` | `bool` | NeverSecret |
| `isTranscribing` | `bool` | NeverSecret |
| `members` | [`VoiceChatMember[]`](#voicechatmember) |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `channelID` | `number` |  |
| `channelType` | [`ChatChannelType`](ChatConstants.md#chatchanneltype) |  |
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `volume` | `number` |  |
| `isActive` | `bool` |  |
| `isMuted` | `bool` |  |
| `isTransmitting` | `bool` |  |
| `isTranscribing` | `bool` |  |
| `members` | [`VoiceChatMember[]`](#voicechatmember) |  |

### VoiceChatMember

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `energy` | `number` |  |
| `memberID` | `VoiceChatID` |  |
| `isActive` | `bool` |  |
| `isSpeaking` | `bool` |  |
| `isMutedForAll` | `bool` |  |
| `isSilenced` | `bool` |  |

**In Retail, Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `energy` | `number` |  |
| `memberID` | `number` |  |
| `isActive` | `bool` |  |
| `isSpeaking` | `bool` |  |
| `isMutedForAll` | `bool` |  |
| `isSilenced` | `bool` |  |

### VoiceChatProcess

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `channels` | [`VoiceChatChannel[]`](#voicechatchannel) |  |

### VoiceChatStatusCode

Lua: `Enum.VoiceChatStatusCode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `Success` | 0 |
| `OperationPending` | 1 |
| `TooManyRequests` | 2 |
| `LoginProhibited` | 3 |
| `ClientNotInitialized` | 4 |
| `ClientNotLoggedIn` | 5 |
| `ClientAlreadyLoggedIn` | 6 |
| `ChannelNameTooShort` | 7 |
| `ChannelNameTooLong` | 8 |
| `ChannelAlreadyExists` | 9 |
| `AlreadyInChannel` | 10 |
| `TargetNotFound` | 11 |
| `Failure` | 12 |
| `ServiceLost` | 13 |
| `UnableToLaunchProxy` | 14 |
| `ProxyConnectionTimeOut` | 15 |
| `ProxyConnectionUnableToConnect` | 16 |
| `ProxyConnectionUnexpectedDisconnect` | 17 |
| `Disabled` | 18 |
| `UnsupportedChatChannelType` | 19 |
| `InvalidCommunityStream` | 20 |
| `PlayerSilenced` | 21 |
| `PlayerVoiceChatParentalDisabled` | 22 |
| `InvalidInputDevice` | 23 |
| `InvalidOutputDevice` | 24 |
| `PlayerVoiceChatAgeVerificationRestricted` | 25 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Success` | 0 |
| `OperationPending` | 1 |
| `TooManyRequests` | 2 |
| `LoginProhibited` | 3 |
| `ClientNotInitialized` | 4 |
| `ClientNotLoggedIn` | 5 |
| `ClientAlreadyLoggedIn` | 6 |
| `ChannelNameTooShort` | 7 |
| `ChannelNameTooLong` | 8 |
| `ChannelAlreadyExists` | 9 |
| `AlreadyInChannel` | 10 |
| `TargetNotFound` | 11 |
| `Failure` | 12 |
| `ServiceLost` | 13 |
| `UnableToLaunchProxy` | 14 |
| `ProxyConnectionTimeOut` | 15 |
| `ProxyConnectionUnableToConnect` | 16 |
| `ProxyConnectionUnexpectedDisconnect` | 17 |
| `Disabled` | 18 |
| `UnsupportedChatChannelType` | 19 |
| `InvalidCommunityStream` | 20 |
| `PlayerSilenced` | 21 |
| `PlayerVoiceChatParentalDisabled` | 22 |
| `InvalidInputDevice` | 23 |
| `InvalidOutputDevice` | 24 |

### VoiceProviderID

Lua: `Enum.VoiceProviderID`

*Enumeration* · **Versions:** Forever `[F----]`

| Name | Value |
|---|---|
| `Legacy` | 0 |
| `Discord` | 1 |

### VoiceTtsStatusCode

Lua: `Enum.VoiceTtsStatusCode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `InvalidEngineType` | 1 |
| `EngineAllocationFailed` | 2 |
| `NotSupported` | 3 |
| `MaxCharactersExceeded` | 4 |
| `UtteranceBelowMinimumDuration` | 5 |
| `InputTextEnqueued` | 6 |
| `SdkNotInitialized` | 7 |
| `DestinationQueueFull` | 8 |
| `EnqueueNotNecessary` | 9 |
| `UtteranceNotFound` | 10 |
| `ManagerNotFound` | 11 |
| `InvalidArgument` | 12 |
| `InternalError` | 13 |

### VoiceTtsVoiceType

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `voiceID` | `number` |  |
| `name` | `string` |  |
