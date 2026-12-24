# C_ClubFinder

- **Present in:** all flavors
- **Namespace:** `C_ClubFinder` (functions are called as `C_ClubFinder.Name(...)`)
- **Blizzard system name(s):** ClubFinderInfo
- **Source file(s):** `ClubFinderDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ApplicantAcceptClubInvite](#c_clubfinderapplicantacceptclubinvite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ApplicantDeclineClubInvite](#c_clubfinderapplicantdeclineclubinvite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CancelMembershipRequest](#c_clubfindercancelmembershiprequest) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CheckAllPlayerApplicantSettings](#c_clubfindercheckallplayerapplicantsettings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearAllFinderCache](#c_clubfinderclearallfindercache) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearClubApplicantsCache](#c_clubfinderclearclubapplicantscache) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearClubFinderPostingsCache](#c_clubfinderclearclubfinderpostingscache) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesPlayerBelongToClubFromClubGUID](#c_clubfinderdoesplayerbelongtoclubfromclubguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClubFinderDisableReason](#c_clubfindergetclubfinderdisablereason) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClubRecruitmentSettings](#c_clubfindergetclubrecruitmentsettings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClubTypeFromFinderGUID](#c_clubfindergetclubtypefromfinderguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFocusIndexFromFlag](#c_clubfindergetfocusindexfromflag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerApplicantLocaleFlags](#c_clubfindergetplayerapplicantlocaleflags) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerApplicantSettings](#c_clubfindergetplayerapplicantsettings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerClubApplicationStatus](#c_clubfindergetplayerclubapplicationstatus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerSettingsFocusFlagsSelectedCount](#c_clubfindergetplayersettingsfocusflagsselectedcount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPostingIDFromClubFinderGUID](#c_clubfindergetpostingidfromclubfinderguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRecruitingClubInfoFromClubID](#c_clubfindergetrecruitingclubinfofromclubid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRecruitingClubInfoFromFinderGUID](#c_clubfindergetrecruitingclubinfofromfinderguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStatusOfPostingFromClubId](#c_clubfindergetstatusofpostingfromclubid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTotalMatchingCommunityListSize](#c_clubfindergettotalmatchingcommunitylistsize) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTotalMatchingGuildListSize](#c_clubfindergettotalmatchingguildlistsize) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasAlreadyAppliedToLinkedPosting](#c_clubfinderhasalreadyappliedtolinkedposting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasPostingBeenDelisted](#c_clubfinderhaspostingbeendelisted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsCommunityFinderEnabled](#c_clubfinderiscommunityfinderenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEnabled](#c_clubfinderisenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsListingEnabledFromFlags](#c_clubfinderislistingenabledfromflags) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPostingBanned](#c_clubfinderispostingbanned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValidSearchString](#c_clubfinderisvalidsearchstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LookupClubPostingFromClubFinderGUID](#c_clubfinderlookupclubpostingfromclubfinderguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerGetClubInvitationList](#c_clubfinderplayergetclubinvitationlist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerRequestPendingClubsList](#c_clubfinderplayerrequestpendingclubslist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerReturnPendingCommunitiesList](#c_clubfinderplayerreturnpendingcommunitieslist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerReturnPendingGuildsList](#c_clubfinderplayerreturnpendingguildslist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PostClub](#c_clubfinderpostclub) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestApplicantList](#c_clubfinderrequestapplicantlist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestClubsList](#c_clubfinderrequestclubslist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestMembershipToClub](#c_clubfinderrequestmembershiptoclub) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestNextCommunityPage](#c_clubfinderrequestnextcommunitypage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestNextGuildPage](#c_clubfinderrequestnextguildpage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestPostingInformationFromClubId](#c_clubfinderrequestpostinginformationfromclubid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestSubscribedClubPostingIDs](#c_clubfinderrequestsubscribedclubpostingids) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetClubPostingMapCache](#c_clubfinderresetclubpostingmapcache) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RespondToApplicant](#c_clubfinderrespondtoapplicant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReturnClubApplicantList](#c_clubfinderreturnclubapplicantlist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReturnMatchingCommunityList](#c_clubfinderreturnmatchingcommunitylist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReturnMatchingGuildList](#c_clubfinderreturnmatchingguildlist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReturnPendingClubApplicantList](#c_clubfinderreturnpendingclubapplicantlist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendChatWhisper](#c_clubfindersendchatwhisper) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAllRecruitmentSettings](#c_clubfindersetallrecruitmentsettings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPlayerApplicantLocaleFlags](#c_clubfindersetplayerapplicantlocaleflags) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPlayerApplicantSettings](#c_clubfindersetplayerapplicantsettings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRecruitmentLocale](#c_clubfindersetrecruitmentlocale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRecruitmentSettings](#c_clubfindersetrecruitmentsettings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldShowClubFinder](#c_clubfindershouldshowclubfinder) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_ClubFinder.ApplicantAcceptClubInvite

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.ApplicantAcceptClubInvite(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_ClubFinder.ApplicantDeclineClubInvite

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.ApplicantDeclineClubInvite(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_ClubFinder.CancelMembershipRequest

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.CancelMembershipRequest(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_ClubFinder.CheckAllPlayerApplicantSettings

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.CheckAllPlayerApplicantSettings()
```

### C_ClubFinder.ClearAllFinderCache

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.ClearAllFinderCache()
```

### C_ClubFinder.ClearClubApplicantsCache

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.ClearClubApplicantsCache()
```

### C_ClubFinder.ClearClubFinderPostingsCache

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.ClearClubFinderPostingsCache()
```

### C_ClubFinder.DoesPlayerBelongToClubFromClubGUID

**Versions:** all flavors `[FRETM]`

```lua
belongsToClub = C_ClubFinder.DoesPlayerBelongToClubFromClubGUID(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `belongsToClub` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetClubFinderDisableReason

**Versions:** all flavors `[FRETM]`

```lua
disableReason = C_ClubFinder.GetClubFinderDisableReason()
```

| Return | Type | Notes |
|---|---|---|
| `disableReason` | [`ClubFinderDisableReason?`](#clubfinderdisablereason) |  |

### C_ClubFinder.GetClubRecruitmentSettings

**Versions:** all flavors `[FRETM]`

```lua
settings = C_ClubFinder.GetClubRecruitmentSettings()
```

| Return | Type | Notes |
|---|---|---|
| `settings` | [`ClubSettingsInfo`](#clubsettingsinfo) |  |

### C_ClubFinder.GetClubTypeFromFinderGUID

**Versions:** all flavors `[FRETM]`

```lua
clubType = C_ClubFinder.GetClubTypeFromFinderGUID(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `clubType` | [`ClubFinderRequestType`](#clubfinderrequesttype) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetFocusIndexFromFlag

**Versions:** all flavors `[FRETM]`

```lua
index = C_ClubFinder.GetFocusIndexFromFlag(flags)
```

| Argument | Type | Notes |
|---|---|---|
| `flags` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetPlayerApplicantLocaleFlags

**Versions:** all flavors `[FRETM]`

```lua
localeFlags = C_ClubFinder.GetPlayerApplicantLocaleFlags()
```

| Return | Type | Notes |
|---|---|---|
| `localeFlags` | `number` |  |

### C_ClubFinder.GetPlayerApplicantSettings

**Versions:** all flavors `[FRETM]`

```lua
settings = C_ClubFinder.GetPlayerApplicantSettings()
```

| Return | Type | Notes |
|---|---|---|
| `settings` | [`ClubSettingsInfo`](#clubsettingsinfo) |  |

### C_ClubFinder.GetPlayerClubApplicationStatus

**Versions:** all flavors `[FRETM]`

```lua
clubStatus = C_ClubFinder.GetPlayerClubApplicationStatus(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `clubStatus` | [`PlayerClubRequestStatus`](#playerclubrequeststatus) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetPlayerSettingsFocusFlagsSelectedCount

**Versions:** all flavors `[FRETM]`

```lua
focusCount = C_ClubFinder.GetPlayerSettingsFocusFlagsSelectedCount()
```

| Return | Type | Notes |
|---|---|---|
| `focusCount` | `number` |  |

### C_ClubFinder.GetPostingIDFromClubFinderGUID

**Versions:** all flavors `[FRETM]`

```lua
postingID = C_ClubFinder.GetPostingIDFromClubFinderGUID(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `postingID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetRecruitingClubInfoFromClubID

**Versions:** all flavors `[FRETM]`

```lua
clubInfo = C_ClubFinder.GetRecruitingClubInfoFromClubID(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `clubInfo` | [`RecruitingClubInfo?`](#recruitingclubinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetRecruitingClubInfoFromFinderGUID

**Versions:** all flavors `[FRETM]`

```lua
clubInfo = C_ClubFinder.GetRecruitingClubInfoFromFinderGUID(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `clubInfo` | [`RecruitingClubInfo`](#recruitingclubinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetStatusOfPostingFromClubId

**Versions:** all flavors `[FRETM]`

```lua
postingFlags = C_ClubFinder.GetStatusOfPostingFromClubId(postingID)
```

| Argument | Type | Notes |
|---|---|---|
| `postingID` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `postingFlags` | [`ClubFinderClubPostingStatusFlags[]`](#clubfinderclubpostingstatusflags) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetTotalMatchingCommunityListSize

**Versions:** all flavors `[FRETM]`

```lua
totalSize = C_ClubFinder.GetTotalMatchingCommunityListSize()
```

| Return | Type | Notes |
|---|---|---|
| `totalSize` | `number` |  |

### C_ClubFinder.GetTotalMatchingGuildListSize

**Versions:** all flavors `[FRETM]`

```lua
totalSize = C_ClubFinder.GetTotalMatchingGuildListSize()
```

| Return | Type | Notes |
|---|---|---|
| `totalSize` | `number` |  |

### C_ClubFinder.HasAlreadyAppliedToLinkedPosting

**Versions:** all flavors `[FRETM]`

```lua
hasAlreadyApplied = C_ClubFinder.HasAlreadyAppliedToLinkedPosting(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `hasAlreadyApplied` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.HasPostingBeenDelisted

**Versions:** all flavors `[FRETM]`

```lua
postingDelisted = C_ClubFinder.HasPostingBeenDelisted(postingID)
```

| Argument | Type | Notes |
|---|---|---|
| `postingID` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `postingDelisted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.IsCommunityFinderEnabled

**Versions:** all flavors `[FRETM]`

```lua
isEnabled = C_ClubFinder.IsCommunityFinderEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_ClubFinder.IsEnabled

**Versions:** all flavors `[FRETM]`

```lua
isEnabled = C_ClubFinder.IsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_ClubFinder.IsListingEnabledFromFlags

**Versions:** all flavors `[FRETM]`

```lua
isListed = C_ClubFinder.IsListingEnabledFromFlags(flags)
```

| Argument | Type | Notes |
|---|---|---|
| `flags` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isListed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.IsPostingBanned

**Versions:** all flavors `[FRETM]`

```lua
postingBanned = C_ClubFinder.IsPostingBanned(postingID)
```

| Argument | Type | Notes |
|---|---|---|
| `postingID` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `postingBanned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.IsValidSearchString

**Versions:** all flavors `[FRETM]`

```lua
isApproved = C_ClubFinder.IsValidSearchString(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isApproved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.LookupClubPostingFromClubFinderGUID

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.LookupClubPostingFromClubFinderGUID(clubFinderGUID, isLinkedPosting)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `isLinkedPosting` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.PlayerGetClubInvitationList

**Versions:** all flavors `[FRETM]`

```lua
inviteList = C_ClubFinder.PlayerGetClubInvitationList()
```

| Return | Type | Notes |
|---|---|---|
| `inviteList` | [`RecruitingClubInfo[]`](#recruitingclubinfo) |  |

Flags: `MayReturnNothing`

### C_ClubFinder.PlayerRequestPendingClubsList

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.PlayerRequestPendingClubsList(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](#clubfinderrequesttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.PlayerReturnPendingCommunitiesList

**Versions:** all flavors `[FRETM]`

```lua
info = C_ClubFinder.PlayerReturnPendingCommunitiesList()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`RecruitingClubInfo[]`](#recruitingclubinfo) |  |

### C_ClubFinder.PlayerReturnPendingGuildsList

**Versions:** all flavors `[FRETM]`

```lua
info = C_ClubFinder.PlayerReturnPendingGuildsList()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`RecruitingClubInfo[]`](#recruitingclubinfo) |  |

### C_ClubFinder.PostClub

**Versions:** all flavors `[FRETM]`

```lua
succesful = C_ClubFinder.PostClub(clubId, itemLevelRequirement, name, description, avatarId, specs, type, crossFaction)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `itemLevelRequirement` | `number` |  |
| `name` | `string` |  |
| `description` | `string` |  |
| `avatarId` | `number` |  |
| `specs` | `number[]` |  |
| `type` | [`ClubFinderRequestType`](#clubfinderrequesttype) |  |
| `crossFaction` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `succesful` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_ClubFinder.RequestApplicantList

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.RequestApplicantList(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](#clubfinderrequesttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.RequestClubsList

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.RequestClubsList(guildListRequested, searchString, specIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `guildListRequested` | `bool` |  |
| `searchString` | `string` |  |
| `specIDs` | `number[]` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_ClubFinder.RequestMembershipToClub

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.RequestMembershipToClub(clubFinderGUID, comment, specIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `comment` | `string` |  |
| `specIDs` | `number[]` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_ClubFinder.RequestNextCommunityPage

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.RequestNextCommunityPage(startingIndex, pageSize)
```

| Argument | Type | Notes |
|---|---|---|
| `startingIndex` | `number` |  |
| `pageSize` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.RequestNextGuildPage

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.RequestNextGuildPage(startingIndex, pageSize)
```

| Argument | Type | Notes |
|---|---|---|
| `startingIndex` | `number` |  |
| `pageSize` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.RequestPostingInformationFromClubId

**Versions:** all flavors `[FRETM]`

```lua
success = C_ClubFinder.RequestPostingInformationFromClubId(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.RequestSubscribedClubPostingIDs

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.RequestSubscribedClubPostingIDs()
```

### C_ClubFinder.ResetClubPostingMapCache

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.ResetClubPostingMapCache()
```

### C_ClubFinder.RespondToApplicant

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.RespondToApplicant(clubFinderGUID, playerGUID, shouldAccept, requestType, playerName, forceAccept, reported?)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `playerGUID` | `WOWGUID` |  |
| `shouldAccept` | `bool` |  |
| `requestType` | [`ClubFinderRequestType`](#clubfinderrequesttype) |  |
| `playerName` | `string` |  |
| `forceAccept` | `bool` |  |
| `reported` | `bool?` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_ClubFinder.ReturnClubApplicantList

**Versions:** all flavors `[FRETM]`

```lua
info = C_ClubFinder.ReturnClubApplicantList(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`ClubFinderApplicantInfo[]`](#clubfinderapplicantinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.ReturnMatchingCommunityList

**Versions:** all flavors `[FRETM]`

```lua
recruitingClubs = C_ClubFinder.ReturnMatchingCommunityList()
```

| Return | Type | Notes |
|---|---|---|
| `recruitingClubs` | [`RecruitingClubInfo[]`](#recruitingclubinfo) |  |

### C_ClubFinder.ReturnMatchingGuildList

**Versions:** all flavors `[FRETM]`

```lua
recruitingClubs = C_ClubFinder.ReturnMatchingGuildList()
```

| Return | Type | Notes |
|---|---|---|
| `recruitingClubs` | [`RecruitingClubInfo[]`](#recruitingclubinfo) |  |

### C_ClubFinder.ReturnPendingClubApplicantList

**Versions:** all flavors `[FRETM]`

```lua
info = C_ClubFinder.ReturnPendingClubApplicantList(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`ClubFinderApplicantInfo[]`](#clubfinderapplicantinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.SendChatWhisper

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.SendChatWhisper(clubFinderGUID, playerGUID, applicantType, name)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `playerGUID` | `WOWGUID` |  |
| `applicantType` | [`ClubFinderRequestType`](#clubfinderrequesttype) |  |
| `name` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.SetAllRecruitmentSettings

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.SetAllRecruitmentSettings(value)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.SetPlayerApplicantLocaleFlags

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.SetPlayerApplicantLocaleFlags(localeFlags)
```

| Argument | Type | Notes |
|---|---|---|
| `localeFlags` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.SetPlayerApplicantSettings

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.SetPlayerApplicantSettings(index, checked)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.SetRecruitmentLocale

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.SetRecruitmentLocale(locale)
```

| Argument | Type | Notes |
|---|---|---|
| `locale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.SetRecruitmentSettings

**Versions:** all flavors `[FRETM]`

```lua
C_ClubFinder.SetRecruitmentSettings(index, checked)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.ShouldShowClubFinder

**Versions:** all flavors `[FRETM]`

```lua
shouldShow = C_ClubFinder.ShouldShowClubFinder()
```

| Return | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CLUB_FINDER_APPLICANT_INVITE_RECIEVED](#club_finder_applicant_invite_recieved) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_APPLICATIONS_UPDATED](#club_finder_applications_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_CAN_WHISPER_APPLICANT](#club_finder_can_whisper_applicant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_CLUB_LIST_RETURNED](#club_finder_club_list_returned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_CLUB_REPORTED](#club_finder_club_reported) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_COMMUNITY_OFFLINE_JOIN](#club_finder_community_offline_join) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_ENABLED_OR_DISABLED](#club_finder_enabled_or_disabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_GUILD_REALM_NAME_UPDATED](#club_finder_guild_realm_name_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_LINKED_CLUB_RETURNED](#club_finder_linked_club_returned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_MEMBERSHIP_LIST_CHANGED](#club_finder_membership_list_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_PLAYER_PENDING_LIST_RECIEVED](#club_finder_player_pending_list_recieved) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_POST_UPDATED](#club_finder_post_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_RECRUITMENT_POST_RETURNED](#club_finder_recruitment_post_returned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_RECRUITS_UPDATED](#club_finder_recruits_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLUB_FINDER_RECRUIT_LIST_CHANGED](#club_finder_recruit_list_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CLUB_FINDER_APPLICANT_INVITE_RECIEVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubFinderGUIDs` | `WOWGUID[]` |  |

Flags: `SynchronousEvent`

### CLUB_FINDER_APPLICATIONS_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](#clubfinderrequesttype) |  |
| `clubFinderGUIDs` | `WOWGUID[]` |  |

Flags: `SynchronousEvent`

### CLUB_FINDER_CAN_WHISPER_APPLICANT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `applicant` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### CLUB_FINDER_CLUB_LIST_RETURNED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](#clubfinderrequesttype) |  |

> Signals when we recieve club data that can be used
Flags: `SynchronousEvent`

### CLUB_FINDER_CLUB_REPORTED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](#clubfinderrequesttype) |  |
| `clubFinderGUID` | `WOWGUID` |  |

> Sends an update to the UI about a reported guild or community.
Flags: `SynchronousEvent`

### CLUB_FINDER_COMMUNITY_OFFLINE_JOIN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

> Signals to the UI that you (the player) have joined a community offline.
Flags: `SynchronousEvent`

### CLUB_FINDER_ENABLED_OR_DISABLED

**Versions:** all flavors `[FRETM]`

No payload.

> Sends an update to the UI that the club finder feature has been enabled or disabled.
Flags: `SynchronousEvent`

### CLUB_FINDER_GUILD_REALM_NAME_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `realmName` | `string` |  |

> Sends an update to the UI if the realm name of a guild was found asynchronously.
Flags: `SynchronousEvent`

### CLUB_FINDER_LINKED_CLUB_RETURNED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubInfo` | [`RecruitingClubInfo`](#recruitingclubinfo) |  |

> When a player clicks a club link, this returns that information back about the club they clicked on
Flags: `SynchronousEvent`

### CLUB_FINDER_MEMBERSHIP_LIST_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CLUB_FINDER_PLAYER_PENDING_LIST_RECIEVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](#clubfinderrequesttype) |  |

Flags: `SynchronousEvent`

### CLUB_FINDER_POST_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clubFinderGUIDs` | `WOWGUID[]` |  |

Flags: `SynchronousEvent`

### CLUB_FINDER_RECRUITMENT_POST_RETURNED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](#clubfinderrequesttype) |  |

> Signals when our recruitment post we just requested is returned back to us
Flags: `SynchronousEvent`

### CLUB_FINDER_RECRUITS_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](#clubfinderrequesttype) |  |

> Signals when we recieve the recruits list
Flags: `SynchronousEvent`

### CLUB_FINDER_RECRUIT_LIST_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ClubFinderApplicantInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `playerGUID` | `WOWGUID` |  |
| `closed` | `number` |  |
| `name` | `string` |  |
| `message` | `string` |  |
| `level` | `number` |  |
| `classID` | `number` |  |
| `ilvl` | `number` |  |
| `specIds` | `number[]` |  |
| `requestStatus` | [`PlayerClubRequestStatus`](#playerclubrequeststatus) |  |
| `lookupSuccess` | `bool` |  |
| `lastUpdatedTime` | `BigInteger` |  |
| `faction` | `number` |  |

### ClubFinderApplicationUpdateType

Lua: `Enum.ClubFinderApplicationUpdateType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `AcceptInvite` | 1 |
| `DeclineInvite` | 2 |
| `Cancel` | 3 |

### ClubFinderClubPostingStatusFlags

Lua: `Enum.ClubFinderClubPostingStatusFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `NeedsCacheUpdate` | 1 |
| `ForceDescriptionChange` | 2 |
| `ForceNameChange` | 3 |
| `UnderReview` | 4 |
| `Banned` | 5 |
| `FakePost` | 6 |
| `PendingDelete` | 7 |
| `PostDelisted` | 8 |

### ClubFinderDisableReason

Lua: `Enum.ClubFinderDisableReason`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Muted` | 0 |
| `Silenced` | 1 |
| `VeteranTrial` | 2 |

### ClubFinderPostingReportType

Lua: `Enum.ClubFinderPostingReportType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `PostersName` | 0 |
| `ClubName` | 1 |
| `PostingDescription` | 2 |
| `ApplicantsName` | 3 |
| `JoinNote` | 4 |

### ClubFinderRequestType

Lua: `Enum.ClubFinderRequestType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Guild` | 1 |
| `Community` | 2 |
| `All` | 3 |

### ClubFinderSettingFlags

Lua: `Enum.ClubFinderSettingFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Dungeons` | 1 |
| `Raids` | 2 |
| `PvP` | 3 |
| `RP` | 4 |
| `Social` | 5 |
| `Small` | 6 |
| `Medium` | 7 |
| `Large` | 8 |
| `Tank` | 9 |
| `Healer` | 10 |
| `Damage` | 11 |
| `EnableListing` | 12 |
| `MaxLevelOnly` | 13 |
| `AutoAccept` | 14 |
| `FactionHorde` | 15 |
| `FactionAlliance` | 16 |
| `FactionNeutral` | 17 |
| `SortRelevance` | 18 |
| `SortMemberCount` | 19 |
| `SortNewest` | 20 |
| `LanguageReserved1` | 21 |
| `LanguageReserved2` | 22 |
| `LanguageReserved3` | 23 |
| `LanguageReserved4` | 24 |
| `LanguageReserved5` | 25 |

### ClubSettingsInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `playStyleDungeon` | `bool` |  |
| `playStyleRaids` | `bool` |  |
| `playStylePvp` | `bool` |  |
| `playStyleRP` | `bool` |  |
| `playStyleSocial` | `bool` |  |
| `roleTank` | `bool` |  |
| `roleHealer` | `bool` |  |
| `roleDps` | `bool` |  |
| `sizeSmall` | `bool` |  |
| `sizeMedium` | `bool` |  |
| `sizeLarge` | `bool` |  |
| `maxLevelOnly` | `bool` |  |
| `enableListing` | `bool` |  |
| `sortRelevance` | `bool` |  |
| `sortMembers` | `bool` |  |
| `sortNewest` | `bool` |  |
| `autoAccept` | `bool` |  |
| `crossFaction` | `bool` |  |

### PlayerClubRequestStatus

Lua: `Enum.PlayerClubRequestStatus`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Pending` | 1 |
| `AutoApproved` | 2 |
| `Declined` | 3 |
| `Approved` | 4 |
| `Joined` | 5 |
| `JoinedAnother` | 6 |
| `Canceled` | 7 |

### RecruitingClubInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `numActiveMembers` | `number` |  |
| `name` | `string` |  |
| `comment` | `string` |  |
| `guildLeader` | `string` |  |
| `isGuild` | `bool` |  |
| `emblemInfo` | `number` |  |
| `tabardInfo` | [`GuildTabardInfo?`](GuildInfoShared.md#guildtabardinfo) |  |
| `recruitingSpecIds` | `number[]` |  |
| `recruitmentFlags` | `number` |  |
| `localeSet` | `bool` |  |
| `recruitmentLocale` | `number` |  |
| `minILvl` | `number` |  |
| `cached` | `number` |  |
| `cacheRequested` | `number` |  |
| `lastPosterGUID` | `WOWGUID` |  |
| `clubId` | `ClubId` |  |
| `lastUpdatedTime` | `BigInteger` |  |
| `isCrossFaction` | `bool` |  |
| `realmName` | `string?` |  |
