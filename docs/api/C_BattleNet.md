# C_BattleNet

- **Present in:** all flavors
- **Namespace:** `C_BattleNet` (functions are called as `C_BattleNet.Name(...)`)
- **Blizzard system name(s):** BattleNet
- **Source file(s):** `BattleNetDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AreFriendTagsEnabled](#c_battlenetarefriendtagsenabled) | ✓ | ✓ | · | · | · |
| [AreHighResTexturesInstalled](#c_battlenetarehighrestexturesinstalled) | ✓ | · | ✓ | ✓ | ✓ |
| [AreRealIDFriendsEnabled](#c_battlenetarerealidfriendsenabled) | ✓ | · | ◦ | ◦ | ◦ |
| [AreTitleFriendCustomNamesEnabled](#c_battlenetaretitlefriendcustomnamesenabled) | ✓ | ✓ | · | · | · |
| [AreTitleFriendsEnabled](#c_battlenetaretitlefriendsenabled) | ✓ | ✓ | · | · | · |
| [BNCheckBattleTagInviteToRecentAlly](#c_battlenetbncheckbattletaginvitetorecentally) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BNCheckTitleFriendInviteToUnit](#c_battlenetbnchecktitlefriendinvitetounit) | ✓ | ✓ | · | · | · |
| [CanToggleHighResTexturesWithoutClientReload](#c_battlenetcantogglehighrestextureswithoutclientreload) | ✓ | ✓ | · | · | ✓ |
| [GetAccountInfoByGUID](#c_battlenetgetaccountinfobyguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAccountInfoByID](#c_battlenetgetaccountinfobyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCustomTitleFriendName](#c_battlenetgetcustomtitlefriendname) | ✓ | ✓ | · | · | · |
| [GetDefaultTitleWhisperTarget](#c_battlenetgetdefaulttitlewhispertarget) | ✓ | · | · | · | · |
| [GetFriendAccountInfo](#c_battlenetgetfriendaccountinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFriendGameAccountInfo](#c_battlenetgetfriendgameaccountinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFriendInviteInfo](#c_battlenetgetfriendinviteinfo) | ✓ | ✓ | · | · | · |
| [GetFriendLevelFromInviteText](#c_battlenetgetfriendlevelfrominvitetext) | ✓ | · | · | · | · |
| [GetFriendNumGameAccounts](#c_battlenetgetfriendnumgameaccounts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGameAccountInfoByGUID](#c_battlenetgetgameaccountinfobyguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGameAccountInfoByID](#c_battlenetgetgameaccountinfobyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InstallHighResTextures](#c_battlenetinstallhighrestextures) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InviteFriend](#c_battlenetinvitefriend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsBattleNetFriendsListEnabled](#c_battlenetisbattlenetfriendslistenabled) | ✓ | ✓ | · | · | · |
| [IsBattleNetFriendsListSupported](#c_battlenetisbattlenetfriendslistsupported) | ✓ | ✓ | · | · | · |
| [IsFriendTagSupportedForCurrentGameType](#c_battlenetisfriendtagsupportedforcurrentgametype) | ✓ | · | · | · | · |
| [IsGameAccountOnSameRealm](#c_battlenetisgameaccountonsamerealm) | ◦ | · | · | · | · |
| [SearchFriends](#c_battlenetsearchfriends) | ✓ | ✓ | · | · | · |
| [SendGameData](#c_battlenetsendgamedata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendTitleFriendInviteByName](#c_battlenetsendtitlefriendinvitebyname) | ✓ | ✓ | · | · | · |
| [SendVerifiedBattleNetFriendInvite](#c_battlenetsendverifiedbattlenetfriendinvite) | ✓ | ✓ | · | · | · |
| [SendWhisper](#c_battlenetsendwhisper) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAFK](#c_battlenetsetafk) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAppearOffline](#c_battlenetsetappearoffline) | ✓ | ✓ | · | · | · |
| [SetBlocked](#c_battlenetsetblocked) | ✓ | · | · | · | · |
| [SetCustomMessage](#c_battlenetsetcustommessage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCustomTitleFriendName](#c_battlenetsetcustomtitlefriendname) | ✓ | ✓ | · | · | · |
| [SetDND](#c_battlenetsetdnd) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFriendTags](#c_battlenetsetfriendtags) | ✓ | ✓ | · | · | · |

### C_BattleNet.AreFriendTagsEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
areFriendTagsEnabled = C_BattleNet.AreFriendTagsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `areFriendTagsEnabled` | `bool` |  |

### C_BattleNet.AreHighResTexturesInstalled

**Versions:** Forever, Era, TBC, MoP `[F-ETM]`

```lua
installed = C_BattleNet.AreHighResTexturesInstalled()
```

| Return | Type | Notes |
|---|---|---|
| `installed` | `bool` |  |

### C_BattleNet.AreRealIDFriendsEnabled

**Versions:** Forever (also listed in Blizzard's export for Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[F-etm]`

```lua
areRealIDFriendsEnabled = C_BattleNet.AreRealIDFriendsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `areRealIDFriendsEnabled` | `bool` |  |

### C_BattleNet.AreTitleFriendCustomNamesEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
areTitleFriendCustomNamesEnabled = C_BattleNet.AreTitleFriendCustomNamesEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `areTitleFriendCustomNamesEnabled` | `bool` |  |

### C_BattleNet.AreTitleFriendsEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
areTitleFriendsEnabled = C_BattleNet.AreTitleFriendsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `areTitleFriendsEnabled` | `bool` |  |

### C_BattleNet.BNCheckBattleTagInviteToRecentAlly

**Versions:** all flavors `[FRETM]`

```lua
C_BattleNet.BNCheckBattleTagInviteToRecentAlly(recentAllyGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `recentAllyGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.BNCheckTitleFriendInviteToUnit

**Versions:** Forever, Retail `[FR---]`

```lua
C_BattleNet.BNCheckTitleFriendInviteToUnit(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.CanToggleHighResTexturesWithoutClientReload

**Versions:** Forever, Retail, MoP `[FR--M]`

```lua
canToggle = C_BattleNet.CanToggleHighResTexturesWithoutClientReload()
```

| Return | Type | Notes |
|---|---|---|
| `canToggle` | `bool` |  |

### C_BattleNet.GetAccountInfoByGUID

**Versions:** all flavors `[FRETM]`

```lua
accountInfo = C_BattleNet.GetAccountInfoByGUID(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `accountInfo` | [`BNetAccountInfo?`](#bnetaccountinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetAccountInfoByID

**Versions:** all flavors `[FRETM]`

```lua
accountInfo = C_BattleNet.GetAccountInfoByID(id, wowAccountGUID?)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `wowAccountGUID` | `WOWGUID?` |  |

| Return | Type | Notes |
|---|---|---|
| `accountInfo` | [`BNetAccountInfo?`](#bnetaccountinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetCustomTitleFriendName

**Versions:** Forever, Retail `[FR---]`

```lua
customName = C_BattleNet.GetCustomTitleFriendName(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `customName` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetDefaultTitleWhisperTarget

**Versions:** Forever `[F----]`

```lua
whisperTarget = C_BattleNet.GetDefaultTitleWhisperTarget(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `whisperTarget` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetFriendAccountInfo

**Versions:** all flavors `[FRETM]`

```lua
accountInfo = C_BattleNet.GetFriendAccountInfo(friendIndex, wowAccountGUID?)
```

| Argument | Type | Notes |
|---|---|---|
| `friendIndex` | `luaIndex` |  |
| `wowAccountGUID` | `WOWGUID?` |  |

| Return | Type | Notes |
|---|---|---|
| `accountInfo` | [`BNetAccountInfo?`](#bnetaccountinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetFriendGameAccountInfo

**Versions:** all flavors `[FRETM]`

```lua
gameAccountInfo = C_BattleNet.GetFriendGameAccountInfo(friendIndex, accountIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `friendIndex` | `luaIndex` |  |
| `accountIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `gameAccountInfo` | [`BNetGameAccountInfo?`](#bnetgameaccountinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetFriendInviteInfo

**Versions:** Forever, Retail `[FR---]`

```lua
inviteInfo = C_BattleNet.GetFriendInviteInfo(inviteIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `inviteInfo` | [`BNetFriendInviteInfo?`](#bnetfriendinviteinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetFriendLevelFromInviteText

**Versions:** Forever `[F----]`

```lua
friendLevel = C_BattleNet.GetFriendLevelFromInviteText(inviteText)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteText` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `friendLevel` | [`BattleNetFriendLevel`](BattleNetShared.md#battlenetfriendlevel) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetFriendNumGameAccounts

**Versions:** all flavors `[FRETM]`

```lua
numGameAccounts = C_BattleNet.GetFriendNumGameAccounts(friendIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `friendIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `numGameAccounts` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetGameAccountInfoByGUID

**Versions:** all flavors `[FRETM]`

```lua
gameAccountInfo = C_BattleNet.GetGameAccountInfoByGUID(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `gameAccountInfo` | [`BNetGameAccountInfo?`](#bnetgameaccountinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetGameAccountInfoByID

**Versions:** all flavors `[FRETM]`

```lua
gameAccountInfo = C_BattleNet.GetGameAccountInfoByID(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `gameAccountInfo` | [`BNetGameAccountInfo?`](#bnetgameaccountinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.InstallHighResTextures

**Versions:** all flavors `[FRETM]`

```lua
C_BattleNet.InstallHighResTextures()
```

Flags: `HasRestrictions`

### C_BattleNet.InviteFriend

**Versions:** all flavors `[FRETM]`

```lua
C_BattleNet.InviteFriend(gameAccountID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameAccountID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.IsBattleNetFriendsListEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
isBattleNetFriendsListEnabled = C_BattleNet.IsBattleNetFriendsListEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isBattleNetFriendsListEnabled` | `bool` |  |

### C_BattleNet.IsBattleNetFriendsListSupported

**Versions:** Forever, Retail `[FR---]`

```lua
isBattleNetFriendsListSupported = C_BattleNet.IsBattleNetFriendsListSupported()
```

| Return | Type | Notes |
|---|---|---|
| `isBattleNetFriendsListSupported` | `bool` |  |

### C_BattleNet.IsFriendTagSupportedForCurrentGameType

**Versions:** Forever `[F----]`

```lua
isFriendTagSupportedForCurrentGameType = C_BattleNet.IsFriendTagSupportedForCurrentGameType(friendTag)
```

| Argument | Type | Notes |
|---|---|---|
| `friendTag` | [`BattleNetFriendTag`](BattleNetShared.md#battlenetfriendtag) |  |

| Return | Type | Notes |
|---|---|---|
| `isFriendTagSupportedForCurrentGameType` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.IsGameAccountOnSameRealm

**Versions:** none (also listed in Blizzard's export for Forever, but not found in that client's function dump, so treat it as unavailable there) `[f----]`

```lua
isOnSameRealm = C_BattleNet.IsGameAccountOnSameRealm(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isOnSameRealm` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SearchFriends

**Versions:** Forever, Retail `[FR---]`

```lua
friendsData = C_BattleNet.SearchFriends(searchInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `searchInfo` | [`AuroraFriendsSearchInfo`](#aurorafriendssearchinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `friendsData` | `luaIndex[]` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SendGameData

**Versions:** all flavors `[FRETM]`

```lua
result = C_BattleNet.SendGameData(gameAccountID, prefix, data)
```

| Argument | Type | Notes |
|---|---|---|
| `gameAccountID` | `number` |  |
| `prefix` | `stringView` |  |
| `data` | `stringView` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`SendAddonMessageResult`](ChatConstants.md#sendaddonmessageresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SendTitleFriendInviteByName

**Versions:** Forever, Retail `[FR---]`

```lua
C_BattleNet.SendTitleFriendInviteByName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SendVerifiedBattleNetFriendInvite

**Versions:** Forever, Retail `[FR---]`

```lua
C_BattleNet.SendVerifiedBattleNetFriendInvite()
```

### C_BattleNet.SendWhisper

**Versions:** all flavors `[FRETM]`

```lua
success = C_BattleNet.SendWhisper(bnetAccountID, text)
```

| Argument | Type | Notes |
|---|---|---|
| `bnetAccountID` | `number` |  |
| `text` | `stringView` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`, `RestrictedForMacroChatMessages`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetAFK

**Versions:** all flavors `[FRETM]`

```lua
C_BattleNet.SetAFK(isAFK)
```

| Argument | Type | Notes |
|---|---|---|
| `isAFK` | `bool` | default `True` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetAppearOffline

**Versions:** Forever, Retail `[FR---]`

```lua
C_BattleNet.SetAppearOffline(isAppearOffline)
```

| Argument | Type | Notes |
|---|---|---|
| `isAppearOffline` | `bool` | default `True` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetBlocked

**Versions:** Forever `[F----]`

```lua
C_BattleNet.SetBlocked(bnetAccountID, block)
```

| Argument | Type | Notes |
|---|---|---|
| `bnetAccountID` | `number` |  |
| `block` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetCustomMessage

**Versions:** all flavors `[FRETM]`

```lua
success = C_BattleNet.SetCustomMessage(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetCustomTitleFriendName

**Versions:** Forever, Retail `[FR---]`

```lua
C_BattleNet.SetCustomTitleFriendName(id, customName)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `customName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetDND

**Versions:** all flavors `[FRETM]`

```lua
C_BattleNet.SetDND(isDND)
```

| Argument | Type | Notes |
|---|---|---|
| `isDND` | `bool` | default `True` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetFriendTags

**Versions:** Forever, Retail `[FR---]`

```lua
C_BattleNet.SetFriendTags(id, friendTags)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `friendTags` | [`BattleNetFriendTag[]`](BattleNetShared.md#battlenetfriendtag) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### AuroraFriendsSearchInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `searchText` | `string` |  |
| `isOnline` | `bool` |  |
| `isOffline` | `bool` |  |
| `isDND` | `bool` |  |
| `isAFK` | `bool` |  |
| `isInQueue` | `bool` |  |
| `isAvailableForQueue` | `bool` |  |
| `tags` | [`BattleNetFriendTag[]`](BattleNetShared.md#battlenetfriendtag) |  |

### BNetAccountInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `bnetAccountID` | `number` |  |
| `accountName` | `string` |  |
| `battleTag` | `string` |  |
| `isFriend` | `bool` |  |
| `isBattleTagFriend` | `bool` |  |
| `friendLevel` | [`BattleNetFriendLevel?`](BattleNetShared.md#battlenetfriendlevel) |  |
| `lastOnlineTime` | `number` |  |
| `isAFK` | `bool` |  |
| `isDND` | `bool` |  |
| `isFavorite` | `bool` |  |
| `friendTags` | [`BattleNetFriendTag[]`](BattleNetShared.md#battlenetfriendtag) |  |
| `appearOffline` | `bool` |  |
| `customMessage` | `string` |  |
| `customMessageTime` | `number` |  |
| `note` | `string` |  |
| `rafLinkType` | [`RafLinkType`](RecruitAFriendShared.md#raflinktype) |  |
| `gameAccountInfo` | [`BNetGameAccountInfo`](#bnetgameaccountinfo) |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `bnetAccountID` | `number` |  |
| `accountName` | `string` |  |
| `battleTag` | `string` |  |
| `isFriend` | `bool` |  |
| `isBattleTagFriend` | `bool` |  |
| `lastOnlineTime` | `number` |  |
| `isAFK` | `bool` |  |
| `isDND` | `bool` |  |
| `isFavorite` | `bool` |  |
| `appearOffline` | `bool` |  |
| `customMessage` | `string` |  |
| `customMessageTime` | `number` |  |
| `note` | `string` |  |
| `rafLinkType` | [`RafLinkType`](RecruitAFriendShared.md#raflinktype) |  |
| `gameAccountInfo` | [`BNetGameAccountInfo`](#bnetgameaccountinfo) |  |

### BNetFriendInviteInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `inviteID` | `number` |  |
| `accountName` | `kstringAuroraName` |  |
| `creationTimestamp` | `number` |  |
| `friendLevel` | [`BattleNetFriendLevel?`](BattleNetShared.md#battlenetfriendlevel) |  |

### BNetGameAccountInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `gameAccountID` | `number` |  |
| `clientProgram` | `string` |  |
| `isOnline` | `bool` |  |
| `isGameBusy` | `bool` |  |
| `isGameAFK` | `bool` |  |
| `isAppearOffline` | `bool` |  |
| `wowProjectID` | `number?` |  |
| `characterName` | `string?` |  |
| `realmName` | `string?` |  |
| `realmDisplayName` | `string?` |  |
| `realmID` | `number?` |  |
| `hasRealmInfo` | `bool` |  |
| `factionName` | `string?` |  |
| `raceName` | `string?` |  |
| `classID` | `number?` |  |
| `className` | `string?` |  |
| `classFilename` | `cstring?` |  |
| `areaName` | `string?` |  |
| `characterLevel` | `number?` |  |
| `richPresence` | `string?` |  |
| `playerGuid` | `WOWGUID?` |  |
| `canSummon` | `bool` |  |
| `hasFocus` | `bool` |  |
| `regionID` | `number` |  |
| `isInCurrentRegion` | `bool` |  |
| `timerunningSeasonID` | `number?` |  |
| `subIcon` | `string?` |  |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `gameAccountID` | `number` |  |
| `clientProgram` | `string` |  |
| `isOnline` | `bool` |  |
| `isGameBusy` | `bool` |  |
| `isGameAFK` | `bool` |  |
| `isAppearOffline` | `bool` |  |
| `wowProjectID` | `number?` |  |
| `characterName` | `string?` |  |
| `realmName` | `string?` |  |
| `realmDisplayName` | `string?` |  |
| `realmID` | `number?` |  |
| `factionName` | `string?` |  |
| `raceName` | `string?` |  |
| `classID` | `number?` |  |
| `className` | `string?` |  |
| `classFilename` | `cstring?` |  |
| `areaName` | `string?` |  |
| `characterLevel` | `number?` |  |
| `richPresence` | `string?` |  |
| `playerGuid` | `WOWGUID?` |  |
| `canSummon` | `bool` |  |
| `hasFocus` | `bool` |  |
| `regionID` | `number` |  |
| `isInCurrentRegion` | `bool` |  |
| `timerunningSeasonID` | `number?` |  |
| `subIcon` | `string?` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `gameAccountID` | `number` |  |
| `clientProgram` | `string` |  |
| `isOnline` | `bool` |  |
| `isGameBusy` | `bool` |  |
| `isGameAFK` | `bool` |  |
| `wowProjectID` | `number?` |  |
| `characterName` | `string?` |  |
| `realmName` | `string?` |  |
| `realmDisplayName` | `string?` |  |
| `realmID` | `number?` |  |
| `factionName` | `string?` |  |
| `raceName` | `string?` |  |
| `classID` | `number?` |  |
| `className` | `string?` |  |
| `areaName` | `string?` |  |
| `characterLevel` | `number?` |  |
| `richPresence` | `string?` |  |
| `playerGuid` | `WOWGUID?` |  |
| `canSummon` | `bool` |  |
| `hasFocus` | `bool` |  |
| `regionID` | `number` |  |
| `isInCurrentRegion` | `bool` |  |
| `timerunningSeasonID` | `number?` |  |
