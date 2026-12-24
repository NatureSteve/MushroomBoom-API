# C_PartyInfo

- **Present in:** all flavors
- **Namespace:** `C_PartyInfo` (functions are called as `C_PartyInfo.Name(...)`)
- **Blizzard system name(s):** PartyInfo, PartyInfoSystemStatus
- **Source file(s):** `PartyInfoDocumentation.lua`, `PartyInfoSystemStatusDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AllowedToDoPartyConversion](#c_partyinfoallowedtodopartyconversion) | ✓ | ✓ | · | · | · |
| [CanFormCrossFactionParties](#c_partyinfocanformcrossfactionparties) | ✓ | ✓ | · | · | · |
| [CanInvite](#c_partyinfocaninvite) | ✓ | ✓ | · | · | · |
| [CanPromoteToLeader](#c_partyinfocanpromotetoleader) | · | ✓ | · | · | · |
| [CanStartInstanceAbandonVote](#c_partyinfocanstartinstanceabandonvote) | ✓ | ✓ | · | · | · |
| [ChallengeModeRestrictionsActive](#c_partyinfochallengemoderestrictionsactive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConfirmConvertToRaid](#c_partyinfoconfirmconverttoraid) | ✓ | ✓ | · | · | · |
| [ConfirmInviteTravelPass](#c_partyinfoconfirminvitetravelpass) | ✓ | ✓ | · | · | · |
| [ConfirmInviteUnit](#c_partyinfoconfirminviteunit) | ✓ | ✓ | · | · | · |
| [ConfirmLeaveParty](#c_partyinfoconfirmleaveparty) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConfirmReadyCheck](#c_partyinfoconfirmreadycheck) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConfirmRequestInviteFromUnit](#c_partyinfoconfirmrequestinvitefromunit) | ✓ | ✓ | · | · | · |
| [ConvertToParty](#c_partyinfoconverttoparty) | ✓ | ✓ | · | · | · |
| [ConvertToRaid](#c_partyinfoconverttoraid) | ✓ | ✓ | · | · | · |
| [DelveTeleportOut](#c_partyinfodelveteleportout) | ✓ | ✓ | · | · | · |
| [DemoteAssistant](#c_partyinfodemoteassistant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoCountdown](#c_partyinfodocountdown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoReadyCheck](#c_partyinfodoreadycheck) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveCategories](#c_partyinfogetactivecategories) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAvailableLootMethods](#c_partyinfogetavailablelootmethods) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInstanceAbandonShutdownTime](#c_partyinfogetinstanceabandonshutdowntime) | ✓ | ✓ | · | · | · |
| [GetInstanceAbandonVoteCooldownTime](#c_partyinfogetinstanceabandonvotecooldowntime) | ✓ | ✓ | · | · | · |
| [GetInstanceAbandonVoteRequirements](#c_partyinfogetinstanceabandonvoterequirements) | ✓ | ✓ | · | · | · |
| [GetInstanceAbandonVoteResponse](#c_partyinfogetinstanceabandonvoteresponse) | ✓ | ✓ | · | · | · |
| [GetInstanceAbandonVoteTime](#c_partyinfogetinstanceabandonvotetime) | ✓ | ✓ | · | · | · |
| [GetInviteConfirmationInvalidQueues](#c_partyinfogetinviteconfirmationinvalidqueues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInviteReferralInfo](#c_partyinfogetinvitereferralinfo) | ✓ | ✓ | · | · | · |
| [GetLootMethod](#c_partyinfogetlootmethod) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLootMethodStyle](#c_partyinfogetlootmethodstyle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMinItemLevel](#c_partyinfogetminitemlevel) | ✓ | ✓ | · | · | · |
| [GetMinLevel](#c_partyinfogetminlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumInstanceAbandonGroupVoteResponses](#c_partyinfogetnuminstanceabandongroupvoteresponses) | ✓ | ✓ | · | · | · |
| [GetRestrictPings](#c_partyinfogetrestrictpings) | ✓ | ✓ | · | · | · |
| [InviteUnit](#c_partyinfoinviteunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsChallengeModeActive](#c_partyinfoischallengemodeactive) | ✓ | ✓ | · | · | · |
| [IsChallengeModeKeystoneOwner](#c_partyinfoischallengemodekeystoneowner) | ✓ | ✓ | · | · | · |
| [IsCrossFactionParty](#c_partyinfoiscrossfactionparty) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDelveComplete](#c_partyinfoisdelvecomplete) | ✓ | ✓ | · | · | · |
| [IsDelveInProgress](#c_partyinfoisdelveinprogress) | ✓ | ✓ | · | · | · |
| [IsGUIDInGroup](#c_partyinfoisguidingroup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsLootMethodAvailable](#c_partyinfoislootmethodavailable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPartyFull](#c_partyinfoispartyfull) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPartyInJailersTower](#c_partyinfoispartyinjailerstower) | ✓ | ✓ | · | · | · |
| [IsPartyWalkIn](#c_partyinfoispartywalkin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRaidListEnabled](#c_partyinfoisraidlistenabled) | ✓ | ✓ | · | · | · |
| [IsRaidListSupported](#c_partyinfoisraidlistsupported) | ✓ | ✓ | · | · | · |
| [LeaveParty](#c_partyinfoleaveparty) | ✓ | ✓ | · | · | · |
| [PromoteToAssistant](#c_partyinfopromotetoassistant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PromoteToLeader](#c_partyinfopromotetoleader) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestInviteFromUnit](#c_partyinforequestinvitefromunit) | ✓ | ✓ | · | · | · |
| [SetEveryoneIsAssistant](#c_partyinfoseteveryoneisassistant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetInstanceAbandonVoteResponse](#c_partyinfosetinstanceabandonvoteresponse) | ✓ | ✓ | · | · | · |
| [SetLootMethod](#c_partyinfosetlootmethod) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRestrictPings](#c_partyinfosetrestrictpings) | ✓ | ✓ | · | · | · |
| [StartInstanceAbandonVote](#c_partyinfostartinstanceabandonvote) | ✓ | ✓ | · | · | · |
| [UninviteUnit](#c_partyinfouninviteunit) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_PartyInfo.AllowedToDoPartyConversion

**Versions:** Forever, Retail `[FR---]`

```lua
allowed = C_PartyInfo.AllowedToDoPartyConversion(toRaid)
```

| Argument | Type | Notes |
|---|---|---|
| `toRaid` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.CanFormCrossFactionParties

**Versions:** Forever, Retail `[FR---]`

```lua
canFormCrossFactionParties = C_PartyInfo.CanFormCrossFactionParties()
```

| Return | Type | Notes |
|---|---|---|
| `canFormCrossFactionParties` | `bool` |  |

### C_PartyInfo.CanInvite

**Versions:** Forever, Retail `[FR---]`

```lua
allowedToInvite = C_PartyInfo.CanInvite()
```

| Return | Type | Notes |
|---|---|---|
| `allowedToInvite` | `bool` |  |

### C_PartyInfo.CanPromoteToLeader

**Versions:** Retail `[-R---]`

```lua
success = C_PartyInfo.CanPromoteToLeader()
```

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

### C_PartyInfo.CanStartInstanceAbandonVote

**Versions:** Forever, Retail `[FR---]`

```lua
canStart = C_PartyInfo.CanStartInstanceAbandonVote()
```

> Returns whether it's possible to start a vote at this time

| Return | Type | Notes |
|---|---|---|
| `canStart` | `bool` |  |

### C_PartyInfo.ChallengeModeRestrictionsActive

**Versions:** all flavors `[FRETM]`

```lua
restrictionsActive = C_PartyInfo.ChallengeModeRestrictionsActive()
```

| Return | Type | Notes |
|---|---|---|
| `restrictionsActive` | `bool` |  |

### C_PartyInfo.ConfirmConvertToRaid

**Versions:** Forever, Retail `[FR---]`

```lua
C_PartyInfo.ConfirmConvertToRaid()
```

> Immediately convert to raid with no regard for potentially destructive actions.

Flags: `HasRestrictions`

### C_PartyInfo.ConfirmInviteTravelPass

**Versions:** Forever, Retail `[FR---]`

```lua
C_PartyInfo.ConfirmInviteTravelPass(targetName, targetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |
| `targetGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.ConfirmInviteUnit

**Versions:** Forever, Retail `[FR---]`

```lua
C_PartyInfo.ConfirmInviteUnit(targetName)
```

> Immediately invites the named unit to a party, with no regard for potentially destructive actions.

| Argument | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |

Flags: `RequiresValidInviteTarget`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.ConfirmLeaveParty

**Versions:** all flavors `[FRETM]`

```lua
C_PartyInfo.ConfirmLeaveParty(category?)
```

> Immediately leave the party with no regard for potentially destructive actions

| Argument | Type | Notes |
|---|---|---|
| `category` | `luaIndex?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.ConfirmReadyCheck

**Versions:** all flavors `[FRETM]`

```lua
C_PartyInfo.ConfirmReadyCheck(isReady)
```

| Argument | Type | Notes |
|---|---|---|
| `isReady` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.ConfirmRequestInviteFromUnit

**Versions:** Forever, Retail `[FR---]`

```lua
C_PartyInfo.ConfirmRequestInviteFromUnit(targetName, tank?, healer?, dps?)
```

> Immediately request an invite into the target party, this is the confirmation function to call after RequestInviteFromUnit, or if you would like to skip the confirmation process.

| Argument | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |
| `tank` | `bool?` |  |
| `healer` | `bool?` |  |
| `dps` | `bool?` |  |

Flags: `RequiresValidInviteTarget`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.ConvertToParty

**Versions:** Forever, Retail `[FR---]`

```lua
C_PartyInfo.ConvertToParty()
```

Flags: `HasRestrictions`

### C_PartyInfo.ConvertToRaid

**Versions:** Forever, Retail `[FR---]`

```lua
C_PartyInfo.ConvertToRaid()
```

> Usually this will convert to raid immediately. In some cases (e.g. PartySync) the user will be prompted to confirm converting to raid, because it's potentially destructive.

Flags: `HasRestrictions`

### C_PartyInfo.DelveTeleportOut

**Versions:** Forever, Retail `[FR---]`

```lua
C_PartyInfo.DelveTeleportOut()
```

### C_PartyInfo.DemoteAssistant

**Versions:** all flavors `[FRETM]`

```lua
C_PartyInfo.DemoteAssistant(name, exactNameMatch?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `exactNameMatch` | `bool?` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.DoCountdown

**Versions:** all flavors `[FRETM]`

```lua
success = C_PartyInfo.DoCountdown(seconds)
```

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.DoReadyCheck

**Versions:** all flavors `[FRETM]`

```lua
C_PartyInfo.DoReadyCheck()
```

Flags: `HasRestrictions`

### C_PartyInfo.GetActiveCategories

**Versions:** all flavors `[FRETM]`

```lua
categories = C_PartyInfo.GetActiveCategories()
```

| Return | Type | Notes |
|---|---|---|
| `categories` | `number[]` |  |

Flags: `MayReturnNothing`

### C_PartyInfo.GetAvailableLootMethods

**Versions:** all flavors `[FRETM]`

```lua
methods = C_PartyInfo.GetAvailableLootMethods()
```

| Return | Type | Notes |
|---|---|---|
| `methods` | [`LootMethod[]`](LootConstants.md#lootmethod) |  |

### C_PartyInfo.GetInstanceAbandonShutdownTime

**Versions:** Forever, Retail `[FR---]`

```lua
durationSeconds, timeLeftSeconds = C_PartyInfo.GetInstanceAbandonShutdownTime()
```

> Returns the total duration of the shutdown time after a vote passes and how much time is left before it ends

| Return | Type | Notes |
|---|---|---|
| `durationSeconds` | `number` | default `0` |
| `timeLeftSeconds` | `number` | default `0` |

### C_PartyInfo.GetInstanceAbandonVoteCooldownTime

**Versions:** Forever, Retail `[FR---]`

```lua
durationSeconds, timeLeftSeconds = C_PartyInfo.GetInstanceAbandonVoteCooldownTime()
```

> Returns the total duration of the abandon vote cooldown and how much time is left before it ends

| Return | Type | Notes |
|---|---|---|
| `durationSeconds` | `number` | default `0` |
| `timeLeftSeconds` | `number` | default `0` |

Flags: `MayReturnNothing`

### C_PartyInfo.GetInstanceAbandonVoteRequirements

**Versions:** Forever, Retail `[FR---]`

```lua
votesRequired, keystoneOwnerVoteWeight = C_PartyInfo.GetInstanceAbandonVoteRequirements()
```

> Returns values controlling the vote

| Return | Type | Notes |
|---|---|---|
| `votesRequired` | `number` | default `0` |
| `keystoneOwnerVoteWeight` | `number` | default `0` |

### C_PartyInfo.GetInstanceAbandonVoteResponse

**Versions:** Forever, Retail `[FR---]`

```lua
response = C_PartyInfo.GetInstanceAbandonVoteResponse()
```

> Returns how the player voted, nil for not yet

| Return | Type | Notes |
|---|---|---|
| `response` | `bool?` |  |

### C_PartyInfo.GetInstanceAbandonVoteTime

**Versions:** Forever, Retail `[FR---]`

```lua
durationSeconds, timeLeftSeconds = C_PartyInfo.GetInstanceAbandonVoteTime()
```

> Returns the total duration of the vote and how much time is left before it ends

| Return | Type | Notes |
|---|---|---|
| `durationSeconds` | `number` | default `0` |
| `timeLeftSeconds` | `number` | default `0` |

### C_PartyInfo.GetInviteConfirmationInvalidQueues

**Versions:** all flavors `[FRETM]`

```lua
invalidQueues = C_PartyInfo.GetInviteConfirmationInvalidQueues(inviteGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `invalidQueues` | [`QueueSpecificInfo[]`](QueueSpecific.md#queuespecificinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.GetInviteReferralInfo

**Versions:** Forever, Retail `[FR---]`

```lua
outReferredByGuid, outReferredByName, outRelationType, outIsQuickJoin, outClubId = C_PartyInfo.GetInviteReferralInfo(inviteGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `outReferredByGuid` | `WOWGUID` |  |
| `outReferredByName` | `cstring` |  |
| `outRelationType` | [`PartyRequestJoinRelation`](PartyConstants.md#partyrequestjoinrelation) |  |
| `outIsQuickJoin` | `bool` |  |
| `outClubId` | `ClubId` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.GetLootMethod

**Versions:** all flavors `[FRETM]`

```lua
method, masterLootPartyID, masterLooterRaidID = C_PartyInfo.GetLootMethod()
```

| Return | Type | Notes |
|---|---|---|
| `method` | [`LootMethod`](LootConstants.md#lootmethod) |  |
| `masterLootPartyID` | `number?` |  |
| `masterLooterRaidID` | `number?` |  |

### C_PartyInfo.GetLootMethodStyle

**Versions:** all flavors `[FRETM]`

```lua
methodStyle = C_PartyInfo.GetLootMethodStyle()
```

| Return | Type | Notes |
|---|---|---|
| `methodStyle` | [`LootMethodStyles`](LootConstants.md#lootmethodstyles) |  |

### C_PartyInfo.GetMinItemLevel

**Versions:** Forever, Retail `[FR---]`

```lua
minItemLevel, playerNameWithLowestItemLevel = C_PartyInfo.GetMinItemLevel(avgItemLevelCategory)
```

| Argument | Type | Notes |
|---|---|---|
| `avgItemLevelCategory` | [`AvgItemLevelCategories`](PartyConstants.md#avgitemlevelcategories) | The active party is always used |

| Return | Type | Notes |
|---|---|---|
| `minItemLevel` | `number` |  |
| `playerNameWithLowestItemLevel` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.GetMinLevel

**Versions:** all flavors `[FRETM]`

```lua
minLevel = C_PartyInfo.GetMinLevel(category?)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | `luaIndex?` | If not provided, the active party is used |

| Return | Type | Notes |
|---|---|---|
| `minLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.GetNumInstanceAbandonGroupVoteResponses

**Versions:** Forever, Retail `[FR---]`

```lua
count = C_PartyInfo.GetNumInstanceAbandonGroupVoteResponses()
```

> Returns how many players have voted either way

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

### C_PartyInfo.GetRestrictPings

**Versions:** Forever, Retail `[FR---]`

```lua
restrictTo = C_PartyInfo.GetRestrictPings()
```

| Return | Type | Notes |
|---|---|---|
| `restrictTo` | [`RestrictPingsTo`](PartyConstants.md#restrictpingsto) |  |

### C_PartyInfo.InviteUnit

**Versions:** all flavors `[FRETM]`

```lua
C_PartyInfo.InviteUnit(targetName)
```

> Attempt to invite the named unit to a party, requires confirmation in some cases (e.g. the party will convert to a raid, or if there is a party sync in progress).

| Argument | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |

Flags: `RequiresValidInviteTarget`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.IsChallengeModeActive

**Versions:** Forever, Retail `[FR---]`

```lua
active = C_PartyInfo.IsChallengeModeActive()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_PartyInfo.IsChallengeModeKeystoneOwner

**Versions:** Forever, Retail `[FR---]`

```lua
isKeystoneOwner = C_PartyInfo.IsChallengeModeKeystoneOwner()
```

| Return | Type | Notes |
|---|---|---|
| `isKeystoneOwner` | `bool` |  |

### C_PartyInfo.IsCrossFactionParty

**Versions:** all flavors `[FRETM]`

```lua
isCrossFactionParty = C_PartyInfo.IsCrossFactionParty(category?)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | `luaIndex?` | If not provided, the active party is used |

| Return | Type | Notes |
|---|---|---|
| `isCrossFactionParty` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.IsDelveComplete

**Versions:** Forever, Retail `[FR---]`

```lua
isDelveComplete = C_PartyInfo.IsDelveComplete()
```

| Return | Type | Notes |
|---|---|---|
| `isDelveComplete` | `bool` |  |

### C_PartyInfo.IsDelveInProgress

**Versions:** Forever, Retail `[FR---]`

```lua
isDelveComplete = C_PartyInfo.IsDelveInProgress()
```

| Return | Type | Notes |
|---|---|---|
| `isDelveComplete` | `bool` |  |

### C_PartyInfo.IsGUIDInGroup

**Versions:** all flavors `[FRETM]`

```lua
isInGroup = C_PartyInfo.IsGUIDInGroup(guid, category?)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `category` | `luaIndex?` | If not provided, the active party is used |

| Return | Type | Notes |
|---|---|---|
| `isInGroup` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.IsLootMethodAvailable

**Versions:** all flavors `[FRETM]`

```lua
available = C_PartyInfo.IsLootMethodAvailable(method)
```

| Argument | Type | Notes |
|---|---|---|
| `method` | [`LootMethod`](LootConstants.md#lootmethod) |  |

| Return | Type | Notes |
|---|---|---|
| `available` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.IsPartyFull

**Versions:** all flavors `[FRETM]`

```lua
isFull = C_PartyInfo.IsPartyFull(category?)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | `luaIndex?` | If not provided, the active party is used |

| Return | Type | Notes |
|---|---|---|
| `isFull` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.IsPartyInJailersTower

**Versions:** Forever, Retail `[FR---]`

```lua
isPartyInJailersTower = C_PartyInfo.IsPartyInJailersTower()
```

| Return | Type | Notes |
|---|---|---|
| `isPartyInJailersTower` | `bool` |  |

### C_PartyInfo.IsPartyWalkIn

**Versions:** all flavors `[FRETM]`

```lua
isPartyWalkIn = C_PartyInfo.IsPartyWalkIn()
```

| Return | Type | Notes |
|---|---|---|
| `isPartyWalkIn` | `bool` |  |

### C_PartyInfo.IsRaidListEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
isRaidListEnabled = C_PartyInfo.IsRaidListEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isRaidListEnabled` | `bool` |  |

### C_PartyInfo.IsRaidListSupported

**Versions:** Forever, Retail `[FR---]`

```lua
isRaidListSupported = C_PartyInfo.IsRaidListSupported()
```

| Return | Type | Notes |
|---|---|---|
| `isRaidListSupported` | `bool` |  |

### C_PartyInfo.LeaveParty

**Versions:** Forever, Retail `[FR---]`

```lua
C_PartyInfo.LeaveParty(category?)
```

> Usually this will leave the party immediately. In some cases (e.g. PartySync) the user will be prompted to confirm leaving the party, because it's potentially destructive

| Argument | Type | Notes |
|---|---|---|
| `category` | `luaIndex?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.PromoteToAssistant

**Versions:** all flavors `[FRETM]`

```lua
C_PartyInfo.PromoteToAssistant(name, exactNameMatch?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `exactNameMatch` | `bool?` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.PromoteToLeader

**Versions:** all flavors `[FRETM]`

```lua
C_PartyInfo.PromoteToLeader(name, exactNameMatch?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `exactNameMatch` | `bool?` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.RequestInviteFromUnit

**Versions:** Forever, Retail `[FR---]`

```lua
C_PartyInfo.RequestInviteFromUnit(targetName, tank?, healer?, dps?)
```

> Attempt to request an invite into the target party, requires confirmation in some cases (e.g. there is a party sync in progress).

| Argument | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |
| `tank` | `bool?` |  |
| `healer` | `bool?` |  |
| `dps` | `bool?` |  |

Flags: `RequiresValidInviteTarget`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.SetEveryoneIsAssistant

**Versions:** all flavors `[FRETM]`

```lua
updated = C_PartyInfo.SetEveryoneIsAssistant(isAssistant)
```

| Argument | Type | Notes |
|---|---|---|
| `isAssistant` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `updated` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.SetInstanceAbandonVoteResponse

**Versions:** Forever, Retail `[FR---]`

```lua
C_PartyInfo.SetInstanceAbandonVoteResponse(response)
```

> Vote on whether to abandon instance, true for yes, false for no

| Argument | Type | Notes |
|---|---|---|
| `response` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.SetLootMethod

**Versions:** all flavors `[FRETM]`

```lua
success = C_PartyInfo.SetLootMethod(method, lootMaster?)
```

| Argument | Type | Notes |
|---|---|---|
| `method` | [`LootMethod`](LootConstants.md#lootmethod) |  |
| `lootMaster` | `string?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.SetRestrictPings

**Versions:** Forever, Retail `[FR---]`

```lua
C_PartyInfo.SetRestrictPings(restrictTo)
```

| Argument | Type | Notes |
|---|---|---|
| `restrictTo` | [`RestrictPingsTo`](PartyConstants.md#restrictpingsto) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.StartInstanceAbandonVote

**Versions:** Forever, Retail `[FR---]`

```lua
C_PartyInfo.StartInstanceAbandonVote()
```

> Start the vote

Flags: `HasRestrictions`

### C_PartyInfo.UninviteUnit

**Versions:** all flavors `[FRETM]`

```lua
C_PartyInfo.UninviteUnit(name, reason?, exactNameMatch?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `reason` | `cstring?` |  |
| `exactNameMatch` | `bool?` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BNET_REQUEST_INVITE_CONFIRMATION](#bnet_request_invite_confirmation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONVERT_TO_RAID_CONFIRMATION](#convert_to_raid_confirmation) | ✓ | ✓ | · | · | · |
| [ENTERED_DIFFERENT_INSTANCE_FROM_PARTY](#entered_different_instance_from_party) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GROUP_FORMED](#group_formed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GROUP_INVITE_CONFIRMATION](#group_invite_confirmation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GROUP_JOINED](#group_joined) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GROUP_LEFT](#group_left) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GROUP_ROSTER_UPDATE](#group_roster_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_ABANDON_VOTE_FINISHED](#instance_abandon_vote_finished) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_ABANDON_VOTE_STARTED](#instance_abandon_vote_started) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_ABANDON_VOTE_UPDATED](#instance_abandon_vote_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_BOOT_START](#instance_boot_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_BOOT_STOP](#instance_boot_stop) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_GROUP_SIZE_CHANGED](#instance_group_size_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INVITE_TO_PARTY_CONFIRMATION](#invite_to_party_confirmation) | ✓ | ✓ | · | · | · |
| [INVITE_TRAVEL_PASS_CONFIRMATION](#invite_travel_pass_confirmation) | ✓ | ✓ | · | · | · |
| [LEAVE_PARTY_CONFIRMATION](#leave_party_confirmation) | ✓ | ✓ | · | · | · |
| [PARTY_INVITE_CANCEL](#party_invite_cancel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PARTY_INVITE_REQUEST](#party_invite_request) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PARTY_LEADER_CHANGED](#party_leader_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PARTY_LFG_RESTRICTED](#party_lfg_restricted) | ✓ | ✓ | · | · | · |
| [PARTY_LOOT_METHOD_CHANGED](#party_loot_method_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PARTY_MEMBER_DISABLE](#party_member_disable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PARTY_MEMBER_ENABLE](#party_member_enable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_DIFFICULTY_CHANGED](#player_difficulty_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_ROLES_ASSIGNED](#player_roles_assigned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RAID_ROSTER_UPDATE](#raid_roster_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [READY_CHECK](#ready_check) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [READY_CHECK_CONFIRM](#ready_check_confirm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [READY_CHECK_FINISHED](#ready_check_finished) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [REQUEST_INVITE_CONFIRMATION](#request_invite_confirmation) | ✓ | ✓ | · | · | · |
| [SOCIAL_UI_RAID_LIST_SYSTEM_STATUS_UPDATED](#social_ui_raid_list_system_status_updated) | ✓ | ✓ | · | · | · |
| [VOTE_KICK_REASON_NEEDED](#vote_kick_reason_needed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### BNET_REQUEST_INVITE_CONFIRMATION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `gameAccountID` | `number` |  |
| `questSessionActive` | `bool` |  |
| `tank` | `bool` |  |
| `healer` | `bool` |  |
| `dps` | `bool` |  |

Flags: `SynchronousEvent`

### CONVERT_TO_RAID_CONFIRMATION

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### ENTERED_DIFFERENT_INSTANCE_FROM_PARTY

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GROUP_FORMED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `category` | `number` |  |
| `partyGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### GROUP_INVITE_CONFIRMATION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GROUP_JOINED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `category` | `number` |  |
| `partyGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### GROUP_LEFT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `category` | `number` |  |
| `partyGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### GROUP_ROSTER_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### INSTANCE_ABANDON_VOTE_FINISHED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `votePassed` | `bool` |  |

Flags: `SynchronousEvent`

### INSTANCE_ABANDON_VOTE_STARTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### INSTANCE_ABANDON_VOTE_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### INSTANCE_BOOT_START

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### INSTANCE_BOOT_STOP

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### INSTANCE_GROUP_SIZE_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### INVITE_TO_PARTY_CONFIRMATION

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |
| `willConvertToRaid` | `bool` |  |
| `questSessionActive` | `bool` |  |

Flags: `SynchronousEvent`

### INVITE_TRAVEL_PASS_CONFIRMATION

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |
| `targetGUID` | `WOWGUID` |  |
| `willConvertToRaid` | `bool` |  |
| `questSessionActive` | `bool` |  |

Flags: `SynchronousEvent`

### LEAVE_PARTY_CONFIRMATION

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `reason` | [`LeavePartyConfirmReason`](#leavepartyconfirmreason) |  |

Flags: `SynchronousEvent`

### PARTY_INVITE_CANCEL

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PARTY_INVITE_REQUEST

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `isTank` | `bool` |  |
| `isHealer` | `bool` |  |
| `isDamage` | `bool` |  |
| `isNativeRealm` | `bool` |  |
| `isCrossShard` | `bool` |  |
| `allowMultipleRoles` | `bool` |  |
| `inviterGUID` | `WOWGUID` |  |
| `questSessionActive` | `bool` |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `isTank` | `bool` |  |
| `isHealer` | `bool` |  |
| `isDamage` | `bool` |  |
| `isNativeRealm` | `bool` |  |
| `allowMultipleRoles` | `bool` |  |
| `inviterGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### PARTY_LEADER_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### PARTY_LFG_RESTRICTED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PARTY_LOOT_METHOD_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### PARTY_MEMBER_DISABLE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### PARTY_MEMBER_ENABLE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### PLAYER_DIFFICULTY_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_ROLES_ASSIGNED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### RAID_ROSTER_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### READY_CHECK

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `initiatorName` | `cstring` |  |
| `readyCheckTimeLeft` | `time_t` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### READY_CHECK_CONFIRM

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `isReady` | `bool` |  |

Flags: `SynchronousEvent`

### READY_CHECK_FINISHED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `preempted` | `bool` |  |

Flags: `SynchronousEvent`

### REQUEST_INVITE_CONFIRMATION

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |
| `partyLevelLink` | `number` |  |
| `questSessionActive` | `bool` |  |
| `tank` | `bool?` |  |
| `healer` | `bool?` |  |
| `dps` | `bool?` |  |

Flags: `SynchronousEvent`

### SOCIAL_UI_RAID_LIST_SYSTEM_STATUS_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### VOTE_KICK_REASON_NEEDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `resultGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### LeavePartyConfirmReason

Lua: `Enum.LeavePartyConfirmReason`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `QuestSync` | 0 |
| `RestrictedChallengeMode` | 1 |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RequiresValidInviteTarget` | Precondition | ReturnNothing | ✓ | ✓ | · | · | · |
