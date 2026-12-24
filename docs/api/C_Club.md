# C_Club

- **Present in:** all flavors
- **Namespace:** `C_Club` (functions are called as `C_Club.Name(...)`)
- **Blizzard system name(s):** Club
- **Source file(s):** `ClubDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AcceptInvitation](#c_clubacceptinvitation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AddClubStreamChatChannel](#c_clubaddclubstreamchatchannel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AdvanceStreamViewMarker](#c_clubadvancestreamviewmarker) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AreMembersReady](#c_clubaremembersready) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AssignMemberRole](#c_clubassignmemberrole) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanResolvePlayerLocationFromClubMessageData](#c_clubcanresolveplayerlocationfromclubmessagedata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearAutoAdvanceStreamViewMarker](#c_clubclearautoadvancestreamviewmarker) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearClubPresenceSubscription](#c_clubclearclubpresencesubscription) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CompareBattleNetDisplayName](#c_clubcomparebattlenetdisplayname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateClub](#c_clubcreateclub) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateStream](#c_clubcreatestream) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateTicket](#c_clubcreateticket) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeclineInvitation](#c_clubdeclineinvitation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DestroyClub](#c_clubdestroyclub) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DestroyMessage](#c_clubdestroymessage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DestroyStream](#c_clubdestroystream) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DestroyTicket](#c_clubdestroyticket) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesAnyCommunityHaveUnreadMessages](#c_clubdoesanycommunityhaveunreadmessages) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesCommunityHaveMembersOfTheOppositeFaction](#c_clubdoescommunityhavemembersoftheoppositefaction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EditClub](#c_clubeditclub) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EditMessage](#c_clubeditmessage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EditStream](#c_clubeditstream) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Flush](#c_clubflush) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FocusCommunityStreams](#c_clubfocuscommunitystreams) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FocusMembers](#c_clubfocusmembers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FocusStream](#c_clubfocusstream) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAssignableRoles](#c_clubgetassignableroles) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAvatarIdList](#c_clubgetavataridlist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClubCapacity](#c_clubgetclubcapacity) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClubInfo](#c_clubgetclubinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClubLimits](#c_clubgetclublimits) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClubMembers](#c_clubgetclubmembers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClubPrivileges](#c_clubgetclubprivileges) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClubStreamNotificationSettings](#c_clubgetclubstreamnotificationsettings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCommunityNameResultText](#c_clubgetcommunitynameresulttext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGuildClubId](#c_clubgetguildclubid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInfoFromLastCommunityChatLine](#c_clubgetinfofromlastcommunitychatline) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInvitationCandidates](#c_clubgetinvitationcandidates) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInvitationInfo](#c_clubgetinvitationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInvitationsForClub](#c_clubgetinvitationsforclub) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInvitationsForSelf](#c_clubgetinvitationsforself) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLastTicketResponse](#c_clubgetlastticketresponse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMemberInfo](#c_clubgetmemberinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMemberInfoForSelf](#c_clubgetmemberinfoforself) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMessageInfo](#c_clubgetmessageinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMessageRanges](#c_clubgetmessageranges) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMessagesBefore](#c_clubgetmessagesbefore) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMessagesInRange](#c_clubgetmessagesinrange) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStreamInfo](#c_clubgetstreaminfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStreamViewMarker](#c_clubgetstreamviewmarker) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStreams](#c_clubgetstreams) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSubscribedClubs](#c_clubgetsubscribedclubs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTickets](#c_clubgettickets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAccountMuted](#c_clubisaccountmuted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsBeginningOfStream](#c_clubisbeginningofstream) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEnabled](#c_clubisenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRestricted](#c_clubisrestricted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSubscribedToStream](#c_clubissubscribedtostream) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [KickMember](#c_clubkickmember) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LeaveClub](#c_clubleaveclub) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RedeemTicket](#c_clubredeemticket) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestInvitationsForClub](#c_clubrequestinvitationsforclub) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestMoreMessagesBefore](#c_clubrequestmoremessagesbefore) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestTicket](#c_clubrequestticket) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestTickets](#c_clubrequesttickets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RevokeInvitation](#c_clubrevokeinvitation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendBattleTagFriendRequest](#c_clubsendbattletagfriendrequest) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendCharacterInvitation](#c_clubsendcharacterinvitation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendInvitation](#c_clubsendinvitation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendMessage](#c_clubsendmessage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendTitleFriendRequest](#c_clubsendtitlefriendrequest) | ✓ | ✓ | · | · | · |
| [SetAutoAdvanceStreamViewMarker](#c_clubsetautoadvancestreamviewmarker) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAvatarTexture](#c_clubsetavatartexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetClubMemberNote](#c_clubsetclubmembernote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetClubPresenceSubscription](#c_clubsetclubpresencesubscription) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetClubStreamNotificationSettings](#c_clubsetclubstreamnotificationsettings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCommunityID](#c_clubsetcommunityid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFavorite](#c_clubsetfavorite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSocialQueueingEnabled](#c_clubsetsocialqueueingenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldAllowClubType](#c_clubshouldallowclubtype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnfocusAllStreams](#c_clubunfocusallstreams) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnfocusMembers](#c_clubunfocusmembers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnfocusStream](#c_clubunfocusstream) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ValidateText](#c_clubvalidatetext) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_Club.AcceptInvitation

**Versions:** all flavors `[FRETM]`

```lua
C_Club.AcceptInvitation(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.AddClubStreamChatChannel

**Versions:** all flavors `[FRETM]`

```lua
C_Club.AddClubStreamChatChannel(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.AdvanceStreamViewMarker

**Versions:** all flavors `[FRETM]`

```lua
C_Club.AdvanceStreamViewMarker(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.AreMembersReady

**Versions:** all flavors `[FRETM]`

```lua
membersReady = C_Club.AreMembersReady(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `membersReady` | `bool` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.AssignMemberRole

**Versions:** all flavors `[FRETM]`

```lua
C_Club.AssignMemberRole(clubId, memberId, roleId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |
| `roleId` | [`ClubRoleIdentifier`](ClubShared.md#clubroleidentifier) |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.CanResolvePlayerLocationFromClubMessageData

**Versions:** all flavors `[FRETM]`

```lua
canResolve = C_Club.CanResolvePlayerLocationFromClubMessageData(clubId, streamId, epoch, position)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `epoch` | `BigUInteger` |  |
| `position` | `BigUInteger` |  |

| Return | Type | Notes |
|---|---|---|
| `canResolve` | `bool` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.ClearAutoAdvanceStreamViewMarker

**Versions:** all flavors `[FRETM]`

```lua
C_Club.ClearAutoAdvanceStreamViewMarker()
```

Flags: `RequiresClubsInitialized`

### C_Club.ClearClubPresenceSubscription

**Versions:** all flavors `[FRETM]`

```lua
C_Club.ClearClubPresenceSubscription()
```

Flags: `RequiresClubsInitialized`

### C_Club.CompareBattleNetDisplayName

**Versions:** all flavors `[FRETM]`

```lua
comparison = C_Club.CompareBattleNetDisplayName(clubId, lhsMemberId, rhsMemberId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `lhsMemberId` | `number` |  |
| `rhsMemberId` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `comparison` | `number` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.CreateClub

**Versions:** all flavors `[FRETM]`

```lua
C_Club.CreateClub(name, shortName?, description, clubType, avatarId, isCrossFaction?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `shortName` | `string?` |  |
| `description` | `string` |  |
| `clubType` | [`ClubType`](#clubtype) | Valid types are BattleNet or Character |
| `avatarId` | `number` |  |
| `isCrossFaction` | `bool?` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.CreateStream

**Versions:** all flavors `[FRETM]`

```lua
C_Club.CreateStream(clubId, name, subject, leadersAndModeratorsOnly)
```

> Check the canCreateStream privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `name` | `string` |  |
| `subject` | `string` |  |
| `leadersAndModeratorsOnly` | `bool` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.CreateTicket

**Versions:** all flavors `[FRETM]`

```lua
C_Club.CreateTicket(clubId, allowedRedeemCount?, duration?, defaultStreamId?, isCrossFaction?)
```

> Check canCreateTicket privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `allowedRedeemCount` | `number?` | Number of uses. nil means unlimited |
| `duration` | `number?` | Duration in seconds. nil never expires |
| `defaultStreamId` | `ClubStreamId?` |  |
| `isCrossFaction` | `bool?` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.DeclineInvitation

**Versions:** all flavors `[FRETM]`

```lua
C_Club.DeclineInvitation(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.DestroyClub

**Versions:** all flavors `[FRETM]`

```lua
C_Club.DestroyClub(clubId)
```

> Check the canDestroy privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.DestroyMessage

**Versions:** all flavors `[FRETM]`

```lua
C_Club.DestroyMessage(clubId, streamId, messageId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.DestroyStream

**Versions:** all flavors `[FRETM]`

```lua
C_Club.DestroyStream(clubId, streamId)
```

> Check canDestroyStream privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.DestroyTicket

**Versions:** all flavors `[FRETM]`

```lua
C_Club.DestroyTicket(clubId, ticketId)
```

> Check canDestroyTicket privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `ticketId` | `string` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.DoesAnyCommunityHaveUnreadMessages

**Versions:** all flavors `[FRETM]`

```lua
hasUnreadMessages = C_Club.DoesAnyCommunityHaveUnreadMessages()
```

| Return | Type | Notes |
|---|---|---|
| `hasUnreadMessages` | `bool` |  |

Flags: `RequiresClubsInitialized`

### C_Club.DoesCommunityHaveMembersOfTheOppositeFaction

**Versions:** all flavors `[FRETM]`

```lua
hasMembersOfOppositeFaction = C_Club.DoesCommunityHaveMembersOfTheOppositeFaction(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `hasMembersOfOppositeFaction` | `bool` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.EditClub

**Versions:** all flavors `[FRETM]`

```lua
C_Club.EditClub(clubId, name?, shortName?, description?, avatarId?, broadcast?, crossFaction?)
```

> nil arguments will not change existing club data

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `name` | `string?` |  |
| `shortName` | `string?` |  |
| `description` | `string?` |  |
| `avatarId` | `number?` |  |
| `broadcast` | `string?` |  |
| `crossFaction` | `bool?` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.EditMessage

**Versions:** all flavors `[FRETM]`

```lua
C_Club.EditMessage(clubId, streamId, messageId, message)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |
| `message` | `string` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_Club.EditStream

**Versions:** all flavors `[FRETM]`

```lua
C_Club.EditStream(clubId, streamId, name?, subject?, leadersAndModeratorsOnly?)
```

> Check the canSetStreamName, canSetStreamSubject, canSetStreamAccess privileges. nil arguments will not change existing stream data.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `name` | `string?` |  |
| `subject` | `string?` |  |
| `leadersAndModeratorsOnly` | `bool?` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.Flush

**Versions:** all flavors `[FRETM]`

```lua
C_Club.Flush()
```

Flags: `RequiresClubsInitialized`

### C_Club.FocusCommunityStreams

**Versions:** all flavors `[FRETM]`

```lua
C_Club.FocusCommunityStreams()
```

Flags: `RequiresClubsInitialized`

### C_Club.FocusMembers

**Versions:** all flavors `[FRETM]`

```lua
C_Club.FocusMembers(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.FocusStream

**Versions:** all flavors `[FRETM]`

```lua
focused = C_Club.FocusStream(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

| Return | Type | Notes |
|---|---|---|
| `focused` | `bool` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetAssignableRoles

**Versions:** all flavors `[FRETM]`

```lua
assignableRoles = C_Club.GetAssignableRoles(clubId, memberId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

| Return | Type | Notes |
|---|---|---|
| `assignableRoles` | [`ClubRoleIdentifier[]`](ClubShared.md#clubroleidentifier) |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetAvatarIdList

**Versions:** all flavors `[FRETM]`

```lua
avatarIds = C_Club.GetAvatarIdList(clubType)
```

> listen for AVATAR_LIST_UPDATED event. This can happen if we haven't downloaded the battle.net avatar list yet

| Argument | Type | Notes |
|---|---|---|
| `clubType` | [`ClubType`](#clubtype) |  |

| Return | Type | Notes |
|---|---|---|
| `avatarIds` | `number[]?` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetClubCapacity

**Versions:** all flavors `[FRETM]`

```lua
capacity = C_Club.GetClubCapacity()
```

| Return | Type | Notes |
|---|---|---|
| `capacity` | `number` |  |

Flags: `RequiresClubsInitialized`

### C_Club.GetClubInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Club.GetClubInfo(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`ClubInfo?`](#clubinfo) |  |

Flags: `SecretInChatMessagingLockdown`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetClubLimits

**Versions:** all flavors `[FRETM]`

```lua
clubLimits = C_Club.GetClubLimits(clubType)
```

| Argument | Type | Notes |
|---|---|---|
| `clubType` | [`ClubType`](#clubtype) |  |

| Return | Type | Notes |
|---|---|---|
| `clubLimits` | [`ClubLimits`](#clublimits) |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetClubMembers

**Versions:** all flavors `[FRETM]`

```lua
members = C_Club.GetClubMembers(clubId, streamId?)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId?` |  |

| Return | Type | Notes |
|---|---|---|
| `members` | `ClubMemberOpaqueId[]` |  |

Flags: `SecretInChatMessagingLockdown`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetClubPrivileges

**Versions:** all flavors `[FRETM]`

```lua
privilegeInfo = C_Club.GetClubPrivileges(clubId)
```

> The privileges for the logged in user for this club

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `privilegeInfo` | [`ClubPrivilegeInfo`](#clubprivilegeinfo) |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetClubStreamNotificationSettings

**Versions:** all flavors `[FRETM]`

```lua
settings = C_Club.GetClubStreamNotificationSettings(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `settings` | [`ClubStreamNotificationSetting[]`](#clubstreamnotificationsetting) |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetCommunityNameResultText

**Versions:** all flavors `[FRETM]`

```lua
errorCode = C_Club.GetCommunityNameResultText(result)
```

| Argument | Type | Notes |
|---|---|---|
| `result` | [`ValidateNameResult`](ValidateNameConstants.md#validatenameresult) |  |

| Return | Type | Notes |
|---|---|---|
| `errorCode` | `cstring?` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetGuildClubId

**Versions:** all flavors `[FRETM]`

```lua
guildClubId = C_Club.GetGuildClubId()
```

| Return | Type | Notes |
|---|---|---|
| `guildClubId` | `ClubId?` |  |

Flags: `RequiresClubsInitialized`

### C_Club.GetInfoFromLastCommunityChatLine

**Versions:** all flavors `[FRETM]`

```lua
messageInfo, clubId, streamId, clubType = C_Club.GetInfoFromLastCommunityChatLine()
```

| Return | Type | Notes |
|---|---|---|
| `messageInfo` | [`ClubMessageInfo`](#clubmessageinfo) |  |
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `clubType` | [`ClubType`](#clubtype) |  |

Flags: `MayReturnNothing`, `SecretInChatMessagingLockdown`, `RequiresClubsInitialized`

### C_Club.GetInvitationCandidates

**Versions:** all flavors `[FRETM]`

```lua
candidates = C_Club.GetInvitationCandidates(filter?, maxResults?, cursorPosition?, allowFullMatch?, clubId)
```

> Returns a list of players that you can send a request to a Battle.net club. Returns an empty list for Character based clubs

| Argument | Type | Notes |
|---|---|---|
| `filter` | `string?` |  |
| `maxResults` | `number?` |  |
| `cursorPosition` | `number?` |  |
| `allowFullMatch` | `bool?` |  |
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `candidates` | [`ClubInvitationCandidateInfo[]`](#clubinvitationcandidateinfo) |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetInvitationInfo

**Versions:** all flavors `[FRETM]`

```lua
invitation = C_Club.GetInvitationInfo(clubId)
```

> Get info about a specific club the active player has been invited to.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `invitation` | [`ClubSelfInvitationInfo?`](#clubselfinvitationinfo) |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetInvitationsForClub

**Versions:** all flavors `[FRETM]`

```lua
invitations = C_Club.GetInvitationsForClub(clubId)
```

> Get the pending invitations for this club. Call RequestInvitationsForClub() to retrieve invitations from server.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `invitations` | [`ClubInvitationInfo[]`](#clubinvitationinfo) |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetInvitationsForSelf

**Versions:** all flavors `[FRETM]`

```lua
invitations = C_Club.GetInvitationsForSelf()
```

> These are the clubs the active player has been invited to.

| Return | Type | Notes |
|---|---|---|
| `invitations` | [`ClubSelfInvitationInfo[]`](#clubselfinvitationinfo) |  |

Flags: `RequiresClubsInitialized`

### C_Club.GetLastTicketResponse

**Versions:** all flavors `[FRETM]`

```lua
error, info, showError = C_Club.GetLastTicketResponse(ticket)
```

| Argument | Type | Notes |
|---|---|---|
| `ticket` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `error` | [`ClubErrorType`](#cluberrortype) |  |
| `info` | [`ClubInfo?`](#clubinfo) |  |
| `showError` | `bool` |  |

Flags: `MayReturnNothing`, `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.GetMemberInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Club.GetMemberInfo(clubId, memberId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`ClubMemberInfo?`](#clubmemberinfo) |  |

Flags: `SecretInChatMessagingLockdown`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetMemberInfoForSelf

**Versions:** all flavors `[FRETM]`

```lua
info = C_Club.GetMemberInfoForSelf(clubId)
```

> Info for the logged in user for this club

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`ClubMemberInfo?`](#clubmemberinfo) |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetMessageInfo

**Versions:** all flavors `[FRETM]`

```lua
message = C_Club.GetMessageInfo(clubId, streamId, messageId)
```

> Get info about a particular message.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |

| Return | Type | Notes |
|---|---|---|
| `message` | [`ClubMessageInfo?`](#clubmessageinfo) |  |

Flags: `SecretInChatMessagingLockdown`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetMessageRanges

**Versions:** all flavors `[FRETM]`

```lua
ranges = C_Club.GetMessageRanges(clubId, streamId)
```

> Get the ranges of the messages currently downloaded.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

| Return | Type | Notes |
|---|---|---|
| `ranges` | [`ClubMessageRange[]`](#clubmessagerange) |  |

Flags: `SecretInChatMessagingLockdown`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetMessagesBefore

**Versions:** all flavors `[FRETM]`

```lua
messages = C_Club.GetMessagesBefore(clubId, streamId, newest, count)
```

> Get downloaded messages before (and including) the specified messageId limited by count. These are filtered by ignored players

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `newest` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |
| `count` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `messages` | [`ClubMessageInfo[]`](#clubmessageinfo) |  |

Flags: `SecretInChatMessagingLockdown`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetMessagesInRange

**Versions:** all flavors `[FRETM]`

```lua
messages = C_Club.GetMessagesInRange(clubId, streamId, oldest, newest)
```

> Get downloaded messages in the given range. These are filtered by ignored players

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `oldest` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |
| `newest` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |

| Return | Type | Notes |
|---|---|---|
| `messages` | [`ClubMessageInfo[]`](#clubmessageinfo) |  |

Flags: `SecretInChatMessagingLockdown`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetStreamInfo

**Versions:** all flavors `[FRETM]`

```lua
streamInfo = C_Club.GetStreamInfo(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

| Return | Type | Notes |
|---|---|---|
| `streamInfo` | [`ClubStreamInfo?`](#clubstreaminfo) |  |

Flags: `SecretInChatMessagingLockdown`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetStreamViewMarker

**Versions:** all flavors `[FRETM]`

```lua
lastReadTime = C_Club.GetStreamViewMarker(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

| Return | Type | Notes |
|---|---|---|
| `lastReadTime` | `BigUInteger?` | nil if stream view is at current |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetStreams

**Versions:** all flavors `[FRETM]`

```lua
streams = C_Club.GetStreams(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `streams` | [`ClubStreamInfo[]`](#clubstreaminfo) |  |

Flags: `SecretInChatMessagingLockdown`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.GetSubscribedClubs

**Versions:** all flavors `[FRETM]`

```lua
clubs = C_Club.GetSubscribedClubs()
```

| Return | Type | Notes |
|---|---|---|
| `clubs` | [`ClubInfo[]`](#clubinfo) |  |

Flags: `SecretInChatMessagingLockdown`, `RequiresClubsInitialized`

### C_Club.GetTickets

**Versions:** all flavors `[FRETM]`

```lua
tickets = C_Club.GetTickets(clubId)
```

> Get the existing tickets for this club. Call RequestTickets() to retrieve tickets from server.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `tickets` | [`ClubTicketInfo[]`](#clubticketinfo) |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.IsAccountMuted

**Versions:** all flavors `[FRETM]`

```lua
accountMuted = C_Club.IsAccountMuted(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `accountMuted` | `bool` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.IsBeginningOfStream

**Versions:** all flavors `[FRETM]`

```lua
isBeginningOfStream = C_Club.IsBeginningOfStream(clubId, streamId, messageId)
```

> Returns whether the given message is the first message in the stream, taking into account ignored messages

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |

| Return | Type | Notes |
|---|---|---|
| `isBeginningOfStream` | `bool` |  |

Flags: `SecretInChatMessagingLockdown`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.IsEnabled

**Versions:** all flavors `[FRETM]`

```lua
clubsEnabled = C_Club.IsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `clubsEnabled` | `bool` |  |

Flags: `RequiresClubsInitialized`

### C_Club.IsRestricted

**Versions:** all flavors `[FRETM]`

```lua
restrictionReason = C_Club.IsRestricted()
```

| Return | Type | Notes |
|---|---|---|
| `restrictionReason` | [`ClubRestrictionReason`](#clubrestrictionreason) |  |

Flags: `RequiresClubsInitialized`

### C_Club.IsSubscribedToStream

**Versions:** all flavors `[FRETM]`

```lua
subscribed = C_Club.IsSubscribedToStream(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

| Return | Type | Notes |
|---|---|---|
| `subscribed` | `bool` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.KickMember

**Versions:** all flavors `[FRETM]`

```lua
C_Club.KickMember(clubId, memberId)
```

> Check kickableRoleIds privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.LeaveClub

**Versions:** all flavors `[FRETM]`

```lua
C_Club.LeaveClub(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.RedeemTicket

**Versions:** all flavors `[FRETM]`

```lua
C_Club.RedeemTicket(ticketId)
```

| Argument | Type | Notes |
|---|---|---|
| `ticketId` | `string` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.RequestInvitationsForClub

**Versions:** all flavors `[FRETM]`

```lua
C_Club.RequestInvitationsForClub(clubId)
```

> Request invitations for this club from server. Check canGetInvitation privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.RequestMoreMessagesBefore

**Versions:** all flavors `[FRETM]`

```lua
alreadyHasMessages = C_Club.RequestMoreMessagesBefore(clubId, streamId, messageId?, count?)
```

> Call this when the user scrolls near the top of the message view, and more need to be displayed. The history will be downloaded backwards (newest to oldest).

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier?`](#clubmessageidentifier) |  |
| `count` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `alreadyHasMessages` | `bool` |  |

Flags: `SecretInChatMessagingLockdown`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.RequestTicket

**Versions:** all flavors `[FRETM]`

```lua
C_Club.RequestTicket(ticketId)
```

| Argument | Type | Notes |
|---|---|---|
| `ticketId` | `string` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.RequestTickets

**Versions:** all flavors `[FRETM]`

```lua
C_Club.RequestTickets(clubId)
```

> Request tickets from server. Check canGetTicket privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.RevokeInvitation

**Versions:** all flavors `[FRETM]`

```lua
C_Club.RevokeInvitation(clubId, memberId)
```

> Check canRevokeOwnInvitation or canRevokeOtherInvitation

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.SendBattleTagFriendRequest

**Versions:** all flavors `[FRETM]`

```lua
C_Club.SendBattleTagFriendRequest(guildClubId, memberId)
```

| Argument | Type | Notes |
|---|---|---|
| `guildClubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.SendCharacterInvitation

**Versions:** all flavors `[FRETM]`

```lua
C_Club.SendCharacterInvitation(clubId, character)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `character` | `string` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.SendInvitation

**Versions:** all flavors `[FRETM]`

```lua
C_Club.SendInvitation(clubId, memberId)
```

> Check the canSendInvitation privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.SendMessage

**Versions:** all flavors `[FRETM]`

```lua
C_Club.SendMessage(clubId, streamId, message)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `message` | `string` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_Club.SendTitleFriendRequest

**Versions:** Forever, Retail `[FR---]`

```lua
C_Club.SendTitleFriendRequest(guildClubId, memberId)
```

| Argument | Type | Notes |
|---|---|---|
| `guildClubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_Club.SetAutoAdvanceStreamViewMarker

**Versions:** all flavors `[FRETM]`

```lua
C_Club.SetAutoAdvanceStreamViewMarker(clubId, streamId)
```

> Only one stream can be set for auto-advance at a time. Focused streams will have their view times advanced automatically.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.SetAvatarTexture

**Versions:** all flavors `[FRETM]`

```lua
C_Club.SetAvatarTexture(texture, avatarId, clubType)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `avatarId` | `number` |  |
| `clubType` | [`ClubType`](#clubtype) |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_Club.SetClubMemberNote

**Versions:** all flavors `[FRETM]`

```lua
C_Club.SetClubMemberNote(clubId, memberId, note)
```

> Check the canSetOwnMemberNote and canSetOtherMemberNote privileges.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |
| `note` | `string` |  |

Flags: `HasRestrictions`, `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Club.SetClubPresenceSubscription

**Versions:** all flavors `[FRETM]`

```lua
C_Club.SetClubPresenceSubscription(clubId)
```

> You can only be subscribed to 0 or 1 clubs for presence.  Subscribing to a new club automatically unsuscribes you to existing subscription.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.SetClubStreamNotificationSettings

**Versions:** all flavors `[FRETM]`

```lua
C_Club.SetClubStreamNotificationSettings(clubId, settings)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `settings` | [`ClubStreamNotificationSetting[]`](#clubstreamnotificationsetting) |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.SetCommunityID

**Versions:** all flavors `[FRETM]`

```lua
C_Club.SetCommunityID(communityID)
```

| Argument | Type | Notes |
|---|---|---|
| `communityID` | `BigUInteger` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.SetFavorite

**Versions:** all flavors `[FRETM]`

```lua
C_Club.SetFavorite(clubId, isFavorite)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `isFavorite` | `bool` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.SetSocialQueueingEnabled

**Versions:** all flavors `[FRETM]`

```lua
C_Club.SetSocialQueueingEnabled(clubId, enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `enabled` | `bool` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.ShouldAllowClubType

**Versions:** all flavors `[FRETM]`

```lua
clubTypeIsAllowed = C_Club.ShouldAllowClubType(clubType)
```

| Argument | Type | Notes |
|---|---|---|
| `clubType` | [`ClubType`](#clubtype) |  |

| Return | Type | Notes |
|---|---|---|
| `clubTypeIsAllowed` | `bool` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.UnfocusAllStreams

**Versions:** all flavors `[FRETM]`

```lua
C_Club.UnfocusAllStreams(unsubscribe)
```

| Argument | Type | Notes |
|---|---|---|
| `unsubscribe` | `bool` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.UnfocusMembers

**Versions:** all flavors `[FRETM]`

```lua
C_Club.UnfocusMembers(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.UnfocusStream

**Versions:** all flavors `[FRETM]`

```lua
C_Club.UnfocusStream(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

### C_Club.ValidateText

**Versions:** all flavors `[FRETM]`

```lua
result = C_Club.ValidateText(clubType, text, clubFieldType)
```

| Argument | Type | Notes |
|---|---|---|
| `clubType` | [`ClubType`](#clubtype) |  |
| `text` | `string` |  |
| `clubFieldType` | [`ClubFieldType`](#clubfieldtype) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`ValidateNameResult`](ValidateNameConstants.md#validatenameresult) |  |

Flags: `RequiresClubsInitialized`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AVATAR_LIST_UPDATED](#avatar_list_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_ADDED](#club_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_ERROR](#club_error) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_INVITATIONS_RECEIVED_FOR_CLUB](#club_invitations_received_for_club) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_INVITATION_ADDED_FOR_SELF](#club_invitation_added_for_self) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_INVITATION_REMOVED_FOR_SELF](#club_invitation_removed_for_self) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_MEMBERS_UPDATED](#club_members_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_MEMBER_ADDED](#club_member_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_MEMBER_PRESENCE_UPDATED](#club_member_presence_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_MEMBER_REMOVED](#club_member_removed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_MEMBER_ROLE_UPDATED](#club_member_role_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_MEMBER_UPDATED](#club_member_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_MESSAGE_ADDED](#club_message_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_MESSAGE_HISTORY_RECEIVED](#club_message_history_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_MESSAGE_UPDATED](#club_message_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_REMOVED](#club_removed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_REMOVED_MESSAGE](#club_removed_message) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_SELF_MEMBER_ROLE_UPDATED](#club_self_member_role_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_STREAMS_LOADED](#club_streams_loaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_STREAM_ADDED](#club_stream_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_STREAM_REMOVED](#club_stream_removed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_STREAM_SUBSCRIBED](#club_stream_subscribed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_STREAM_UNSUBSCRIBED](#club_stream_unsubscribed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_STREAM_UPDATED](#club_stream_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_TICKETS_RECEIVED](#club_tickets_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_TICKET_CREATED](#club_ticket_created) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_TICKET_RECEIVED](#club_ticket_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_UPDATED](#club_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INITIAL_CLUBS_LOADED](#initial_clubs_loaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [STREAM_VIEW_MARKER_UPDATED](#stream_view_marker_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AVATAR_LIST_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubType` | [`ClubType`](#clubtype) |  |

Flags: `SynchronousEvent`

### CLUB_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `SynchronousEvent`

### CLUB_ERROR

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `action` | [`ClubActionType`](#clubactiontype) |  |
| `error` | [`ClubErrorType`](#cluberrortype) |  |
| `clubType` | [`ClubType`](#clubtype) |  |

Flags: `SynchronousEvent`

### CLUB_INVITATIONS_RECEIVED_FOR_CLUB

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `SynchronousEvent`

### CLUB_INVITATION_ADDED_FOR_SELF

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `invitation` | [`ClubSelfInvitationInfo`](#clubselfinvitationinfo) |  |

Flags: `SynchronousEvent`

### CLUB_INVITATION_REMOVED_FOR_SELF

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `invitationId` | `ClubInvitationId` |  |

Flags: `SynchronousEvent`

### CLUB_MEMBERS_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `UniqueEvent`

### CLUB_MEMBER_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `SynchronousEvent`

### CLUB_MEMBER_PRESENCE_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |
| `presence` | [`ClubMemberPresence`](#clubmemberpresence) |  |

Flags: `SynchronousEvent`

### CLUB_MEMBER_REMOVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `SynchronousEvent`

### CLUB_MEMBER_ROLE_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |
| `roleId` | `number` |  |

Flags: `SynchronousEvent`

### CLUB_MEMBER_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `SynchronousEvent`

### CLUB_MESSAGE_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |

Flags: `SynchronousEvent`

### CLUB_MESSAGE_HISTORY_RECEIVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `downloadedRange` | [`ClubMessageRange`](#clubmessagerange) | Range of history messages received. |
| `contiguousRange` | [`ClubMessageRange`](#clubmessagerange) | Range of contiguous messages that the received messages are in. |

Flags: `SynchronousEvent`

### CLUB_MESSAGE_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |

Flags: `SynchronousEvent`

### CLUB_REMOVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `SynchronousEvent`

### CLUB_REMOVED_MESSAGE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubName` | `string` |  |
| `clubRemovedReason` | [`ClubRemovedReason`](#clubremovedreason) |  |

Flags: `SynchronousEvent`

### CLUB_SELF_MEMBER_ROLE_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `roleId` | `number` |  |

Flags: `SynchronousEvent`

### CLUB_STREAMS_LOADED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `SynchronousEvent`

### CLUB_STREAM_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### CLUB_STREAM_REMOVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### CLUB_STREAM_SUBSCRIBED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `SynchronousEvent`

### CLUB_STREAM_UNSUBSCRIBED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `SynchronousEvent`

### CLUB_STREAM_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### CLUB_TICKETS_RECEIVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `SynchronousEvent`

### CLUB_TICKET_CREATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `ticketInfo` | [`ClubTicketInfo`](#clubticketinfo) |  |

Flags: `SynchronousEvent`

### CLUB_TICKET_RECEIVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `ticket` | `string` |  |

Flags: `SynchronousEvent`

### CLUB_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `SynchronousEvent`

### INITIAL_CLUBS_LOADED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### STREAM_VIEW_MARKER_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `lastReadTime` | `BigUInteger?` | nil if stream view is at current |

Flags: `SynchronousEvent`, `UniqueEvent`

## Types (enums, structures, constants)

### ClubActionType

Lua: `Enum.ClubActionType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `ErrorClubActionSubscribe` | 0 |
| `ErrorClubActionCreate` | 1 |
| `ErrorClubActionEdit` | 2 |
| `ErrorClubActionDestroy` | 3 |
| `ErrorClubActionLeave` | 4 |
| `ErrorClubActionCreateTicket` | 5 |
| `ErrorClubActionDestroyTicket` | 6 |
| `ErrorClubActionRedeemTicket` | 7 |
| `ErrorClubActionGetTicket` | 8 |
| `ErrorClubActionGetTickets` | 9 |
| `ErrorClubActionGetBans` | 10 |
| `ErrorClubActionGetInvitations` | 11 |
| `ErrorClubActionRevokeInvitation` | 12 |
| `ErrorClubActionAcceptInvitation` | 13 |
| `ErrorClubActionDeclineInvitation` | 14 |
| `ErrorClubActionCreateStream` | 15 |
| `ErrorClubActionEditStream` | 16 |
| `ErrorClubActionDestroyStream` | 17 |
| `ErrorClubActionInviteMember` | 18 |
| `ErrorClubActionEditMember` | 19 |
| `ErrorClubActionEditMemberNote` | 20 |
| `ErrorClubActionKickMember` | 21 |
| `ErrorClubActionAddBan` | 22 |
| `ErrorClubActionRemoveBan` | 23 |
| `ErrorClubActionCreateMessage` | 24 |
| `ErrorClubActionEditMessage` | 25 |
| `ErrorClubActionDestroyMessage` | 26 |

### ClubErrorType

Lua: `Enum.ClubErrorType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `ErrorCommunitiesNone` | 0 |
| `ErrorCommunitiesUnknown` | 1 |
| `ErrorCommunitiesNeutralFaction` | 2 |
| `ErrorCommunitiesUnknownRealm` | 3 |
| `ErrorCommunitiesBadTarget` | 4 |
| `ErrorCommunitiesWrongFaction` | 5 |
| `ErrorCommunitiesRestricted` | 6 |
| `ErrorCommunitiesIgnored` | 7 |
| `ErrorCommunitiesGuild` | 8 |
| `ErrorCommunitiesWrongRegion` | 9 |
| `ErrorCommunitiesUnknownTicket` | 10 |
| `ErrorCommunitiesMissingShortName` | 11 |
| `ErrorCommunitiesProfanity` | 12 |
| `ErrorCommunitiesTrial` | 13 |
| `ErrorCommunitiesVeteranTrial` | 14 |
| `ErrorCommunitiesChatMute` | 15 |
| `ErrorClubFull` | 16 |
| `ErrorClubNoClub` | 17 |
| `ErrorClubNotMember` | 18 |
| `ErrorClubAlreadyMember` | 19 |
| `ErrorClubNoSuchMember` | 20 |
| `ErrorClubNoSuchInvitation` | 21 |
| `ErrorClubInvitationAlreadyExists` | 22 |
| `ErrorClubInvalidRoleID` | 23 |
| `ErrorClubInsufficientPrivileges` | 24 |
| `ErrorClubTooManyClubsJoined` | 25 |
| `ErrorClubVoiceFull` | 26 |
| `ErrorClubStreamNoStream` | 27 |
| `ErrorClubStreamInvalidName` | 28 |
| `ErrorClubStreamCountAtMin` | 29 |
| `ErrorClubStreamCountAtMax` | 30 |
| `ErrorClubMemberHasRequiredRole` | 31 |
| `ErrorClubSentInvitationCountAtMax` | 32 |
| `ErrorClubReceivedInvitationCountAtMax` | 33 |
| `ErrorClubTargetIsBanned` | 34 |
| `ErrorClubBanAlreadyExists` | 35 |
| `ErrorClubBanCountAtMax` | 36 |
| `ErrorClubTicketCountAtMax` | 37 |
| `ErrorClubTicketNoSuchTicket` | 38 |
| `ErrorClubTicketHasConsumedAllowedRedeemCount` | 39 |
| `ErrorClubDoesntAllowCrossFaction` | 40 |
| `ErrorClubEditHasCrossFactionMembers` | 41 |

### ClubFieldType

Lua: `Enum.ClubFieldType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `ClubName` | 0 |
| `ClubShortName` | 1 |
| `ClubDescription` | 2 |
| `ClubBroadcast` | 3 |
| `ClubStreamName` | 4 |
| `ClubStreamSubject` | 5 |
| `NumTypes` | 6 |

### ClubInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` | NeverSecret |
| `name` | `string` |  |
| `shortName` | `string?` |  |
| `description` | `string` |  |
| `broadcast` | `string` |  |
| `clubType` | [`ClubType`](#clubtype) | NeverSecret |
| `avatarId` | `number` |  |
| `memberCount` | `number?` | NeverSecret |
| `favoriteTimeStamp` | `BigUInteger?` |  |
| `joinTime` | `BigUInteger?` |  |
| `socialQueueingEnabled` | `bool?` |  |
| `crossFaction` | `bool?` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `name` | `string` |  |
| `shortName` | `string?` |  |
| `description` | `string` |  |
| `broadcast` | `string` |  |
| `clubType` | [`ClubType`](#clubtype) |  |
| `avatarId` | `number` |  |
| `memberCount` | `number?` |  |
| `favoriteTimeStamp` | `BigUInteger?` |  |
| `joinTime` | `BigUInteger?` |  |
| `socialQueueingEnabled` | `bool?` |  |
| `crossFaction` | `bool?` |  |

### ClubInvitationCandidateInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `memberId` | `ClubMemberOpaqueId` |  |
| `name` | `string` |  |
| `priority` | `luaIndex` |  |
| `status` | [`ClubInvitationCandidateStatus`](#clubinvitationcandidatestatus) |  |

### ClubInvitationCandidateStatus

Lua: `Enum.ClubInvitationCandidateStatus`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Available` | 0 |
| `InvitePending` | 1 |
| `AlreadyMember` | 2 |

### ClubInvitationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `invitationId` | `ClubInvitationId` |  |
| `isMyInvitation` | `bool` |  |
| `invitee` | [`ClubMemberInfo`](#clubmemberinfo) |  |

### ClubLimits

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `maximumNumberOfStreams` | `number` |  |

### ClubMemberInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `isSelf` | `bool` | NeverSecret |
| `memberId` | `ClubMemberOpaqueId` |  |
| `name` | `string?` | name may be encoded as a Kstring |
| `role` | [`ClubRoleIdentifier?`](ClubShared.md#clubroleidentifier) |  |
| `presence` | [`ClubMemberPresence`](#clubmemberpresence) |  |
| `clubType` | [`ClubType?`](#clubtype) |  |
| `guid` | `WOWGUID?` |  |
| `bnetAccountId` | `number?` |  |
| `memberNote` | `string?` |  |
| `officerNote` | `string?` |  |
| `classID` | `number?` |  |
| `race` | `number?` |  |
| `level` | `number?` |  |
| `zone` | `string?` |  |
| `achievementPoints` | `number?` |  |
| `profession1ID` | `number?` |  |
| `profession1Rank` | `number?` |  |
| `profession1Name` | `string?` |  |
| `profession2ID` | `number?` |  |
| `profession2Rank` | `number?` |  |
| `profession2Name` | `string?` |  |
| `lastOnlineYear` | `number?` |  |
| `lastOnlineMonth` | `number?` |  |
| `lastOnlineDay` | `number?` |  |
| `lastOnlineHour` | `number?` |  |
| `guildRank` | `string?` |  |
| `guildRankOrder` | `luaIndex?` |  |
| `isRemoteChat` | `bool?` |  |
| `overallDungeonScore` | `number?` |  |
| `faction` | [`PvPFaction?`](PvPFactionConstants.md#pvpfaction) | NeverSecret |
| `timerunningSeasonID` | `number?` |  |
| `discordInfo` | [`DiscordChatInfo?`](DiscordConstants.md#discordchatinfo) |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `isSelf` | `bool` |  |
| `memberId` | `ClubMemberOpaqueId` |  |
| `name` | `string?` | name may be encoded as a Kstring |
| `role` | [`ClubRoleIdentifier?`](ClubShared.md#clubroleidentifier) |  |
| `presence` | [`ClubMemberPresence`](#clubmemberpresence) |  |
| `clubType` | [`ClubType?`](#clubtype) |  |
| `guid` | `WOWGUID?` |  |
| `bnetAccountId` | `number?` |  |
| `memberNote` | `string?` |  |
| `officerNote` | `string?` |  |
| `classID` | `number?` |  |
| `race` | `number?` |  |
| `level` | `number?` |  |
| `zone` | `string?` |  |
| `achievementPoints` | `number?` |  |
| `profession1ID` | `number?` |  |
| `profession1Rank` | `number?` |  |
| `profession1Name` | `string?` |  |
| `profession2ID` | `number?` |  |
| `profession2Rank` | `number?` |  |
| `profession2Name` | `string?` |  |
| `lastOnlineYear` | `number?` |  |
| `lastOnlineMonth` | `number?` |  |
| `lastOnlineDay` | `number?` |  |
| `lastOnlineHour` | `number?` |  |
| `guildRank` | `string?` |  |
| `guildRankOrder` | `luaIndex?` |  |
| `isRemoteChat` | `bool?` |  |
| `overallDungeonScore` | `number?` |  |
| `faction` | [`PvPFaction?`](PvPFactionConstants.md#pvpfaction) |  |
| `timerunningSeasonID` | `number?` |  |

### ClubMemberPresence

Lua: `Enum.ClubMemberPresence`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Unknown` | 0 |
| `Online` | 1 |
| `OnlineMobile` | 2 |
| `Offline` | 3 |
| `Away` | 4 |
| `Busy` | 5 |

### ClubMessageIdentifier

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `epoch` | `BigUInteger` | number of microseconds since the UNIX epoch. |
| `position` | `BigUInteger` | sort order for messages at the same time |

### ClubMessageInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `messageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |
| `content` | `kstringClubMessage` |  |
| `author` | [`ClubMemberInfo`](#clubmemberinfo) |  |
| `destroyer` | [`ClubMemberInfo?`](#clubmemberinfo) | May be nil even if the message has been destroyed |
| `destroyed` | `bool` |  |
| `edited` | `bool` |  |

### ClubMessageRange

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `oldestMessageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |
| `newestMessageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |

### ClubPrivilegeInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `canDestroy` | `bool` |  |
| `canSetAttribute` | `bool` |  |
| `canSetName` | `bool` |  |
| `canSetDescription` | `bool` |  |
| `canSetAvatar` | `bool` |  |
| `canSetBroadcast` | `bool` |  |
| `canSetPrivacyLevel` | `bool` |  |
| `canSetOwnMemberAttribute` | `bool` |  |
| `canSetOtherMemberAttribute` | `bool` |  |
| `canSetOwnMemberNote` | `bool` |  |
| `canSetOtherMemberNote` | `bool` |  |
| `canSetOwnVoiceState` | `bool` |  |
| `canSetOwnPresenceLevel` | `bool` |  |
| `canUseVoice` | `bool` |  |
| `canVoiceMuteMemberForAll` | `bool` |  |
| `canGetInvitation` | `bool` |  |
| `canSendInvitation` | `bool` |  |
| `canSendGuestInvitation` | `bool` |  |
| `canRevokeOwnInvitation` | `bool` |  |
| `canRevokeOtherInvitation` | `bool` |  |
| `canGetBan` | `bool` |  |
| `canGetSuggestion` | `bool` |  |
| `canSuggestMember` | `bool` |  |
| `canGetTicket` | `bool` |  |
| `canCreateTicket` | `bool` |  |
| `canDestroyTicket` | `bool` |  |
| `canAddBan` | `bool` |  |
| `canRemoveBan` | `bool` |  |
| `canCreateStream` | `bool` |  |
| `canDestroyStream` | `bool` |  |
| `canSetStreamPosition` | `bool` |  |
| `canSetStreamAttribute` | `bool` |  |
| `canSetStreamName` | `bool` |  |
| `canSetStreamSubject` | `bool` |  |
| `canSetStreamAccess` | `bool` |  |
| `canSetStreamVoiceLevel` | `bool` |  |
| `canCreateMessage` | `bool` |  |
| `canDestroyOwnMessage` | `bool` |  |
| `canDestroyOtherMessage` | `bool` |  |
| `canEditOwnMessage` | `bool` |  |
| `canPinMessage` | `bool` |  |
| `kickableRoleIds` | `number[]` | Roles that can be kicked and banned |

### ClubRemovedReason

Lua: `Enum.ClubRemovedReason`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Banned` | 1 |
| `Removed` | 2 |
| `ClubDestroyed` | 3 |

### ClubRestrictionReason

Lua: `Enum.ClubRestrictionReason`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Unavailable` | 1 |

### ClubRoleInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `roleId` | `number` |  |
| `name` | `string` |  |
| `required` | `bool` | At least one user must be in this role |
| `unique` | `bool` | At most one user can be in this role |

### ClubSelfInvitationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `invitationId` | `ClubInvitationId` |  |
| `club` | [`ClubInfo`](#clubinfo) |  |
| `inviter` | [`ClubMemberInfo`](#clubmemberinfo) |  |
| `leaders` | [`ClubMemberInfo[]`](#clubmemberinfo) |  |

### ClubStreamInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `streamId` | `ClubStreamId` |  |
| `name` | `string` |  |
| `subject` | `string` |  |
| `leadersAndModeratorsOnly` | `bool` |  |
| `streamType` | [`ClubStreamType`](#clubstreamtype) | NeverSecret |
| `creationTime` | `BigUInteger` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `streamId` | `ClubStreamId` |  |
| `name` | `string` |  |
| `subject` | `string` |  |
| `leadersAndModeratorsOnly` | `bool` |  |
| `streamType` | [`ClubStreamType`](#clubstreamtype) |  |
| `creationTime` | `BigUInteger` |  |

### ClubStreamNotificationFilter

Lua: `Enum.ClubStreamNotificationFilter`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Mention` | 1 |
| `All` | 2 |

### ClubStreamNotificationSetting

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `streamId` | `ClubStreamId` |  |
| `filter` | [`ClubStreamNotificationFilter`](#clubstreamnotificationfilter) |  |

### ClubStreamType

Lua: `Enum.ClubStreamType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `General` | 0 |
| `Guild` | 1 |
| `Officer` | 2 |
| `Discord` | 3 |
| `Other` | 4 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `General` | 0 |
| `Guild` | 1 |
| `Officer` | 2 |
| `Other` | 3 |

### ClubTicketInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ticketId` | `string` |  |
| `allowedRedeemCount` | `number` |  |
| `currentRedeemCount` | `number` |  |
| `creationTime` | `BigUInteger` | Creation time in microseconds since the UNIX epoch. |
| `expirationTime` | `BigUInteger` | Expiration time in microseconds since the UNIX epoch. |
| `defaultStreamId` | `ClubStreamId?` |  |
| `creator` | [`ClubMemberInfo`](#clubmemberinfo) |  |

### ClubType

Lua: `Enum.ClubType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `BattleNet` | 0 |
| `Character` | 1 |
| `Guild` | 2 |
| `Other` | 3 |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RequiresClubsInitialized` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ | ✓ |
