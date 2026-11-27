# C_BattleNet

- **Present in:** all flavors
- **Namespace:** `C_BattleNet` (functions are called as `C_BattleNet.Name(...)`)
- **Blizzard system name(s):** BattleNet
- **Source file(s):** `BattleNetDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AreFriendTagsEnabled](#c_battlenetarefriendtagsenabled) | ✓ | · | · | · |
| [AreHighResTexturesInstalled](#c_battlenetarehighrestexturesinstalled) | · | ✓ | ✓ | ✓ |
| [AreRealIDFriendsEnabled](#c_battlenetarerealidfriendsenabled) | · | ◦ | ◦ | ◦ |
| [AreTitleFriendCustomNamesEnabled](#c_battlenetaretitlefriendcustomnamesenabled) | ✓ | · | · | · |
| [AreTitleFriendsEnabled](#c_battlenetaretitlefriendsenabled) | ✓ | · | · | · |
| [BNCheckBattleTagInviteToRecentAlly](#c_battlenetbncheckbattletaginvitetorecentally) | ✓ | ✓ | ✓ | ✓ |
| [BNCheckTitleFriendInviteToUnit](#c_battlenetbnchecktitlefriendinvitetounit) | ✓ | · | · | · |
| [CanToggleHighResTexturesWithoutClientReload](#c_battlenetcantogglehighrestextureswithoutclientreload) | ✓ | · | · | ✓ |
| [GetAccountInfoByGUID](#c_battlenetgetaccountinfobyguid) | ✓ | ✓ | ✓ | ✓ |
| [GetAccountInfoByID](#c_battlenetgetaccountinfobyid) | ✓ | ✓ | ✓ | ✓ |
| [GetCustomTitleFriendName](#c_battlenetgetcustomtitlefriendname) | ✓ | · | · | · |
| [GetFriendAccountInfo](#c_battlenetgetfriendaccountinfo) | ✓ | ✓ | ✓ | ✓ |
| [GetFriendGameAccountInfo](#c_battlenetgetfriendgameaccountinfo) | ✓ | ✓ | ✓ | ✓ |
| [GetFriendInviteInfo](#c_battlenetgetfriendinviteinfo) | ✓ | · | · | · |
| [GetFriendNumGameAccounts](#c_battlenetgetfriendnumgameaccounts) | ✓ | ✓ | ✓ | ✓ |
| [GetGameAccountInfoByGUID](#c_battlenetgetgameaccountinfobyguid) | ✓ | ✓ | ✓ | ✓ |
| [GetGameAccountInfoByID](#c_battlenetgetgameaccountinfobyid) | ✓ | ✓ | ✓ | ✓ |
| [InstallHighResTextures](#c_battlenetinstallhighrestextures) | ✓ | ✓ | ✓ | ✓ |
| [InviteFriend](#c_battlenetinvitefriend) | ✓ | ✓ | ✓ | ✓ |
| [IsBattleNetFriendsListEnabled](#c_battlenetisbattlenetfriendslistenabled) | ✓ | · | · | · |
| [IsBattleNetFriendsListSupported](#c_battlenetisbattlenetfriendslistsupported) | ✓ | · | · | · |
| [SearchFriends](#c_battlenetsearchfriends) | ✓ | · | · | · |
| [SendGameData](#c_battlenetsendgamedata) | ✓ | ✓ | ✓ | ✓ |
| [SendTitleFriendInviteByName](#c_battlenetsendtitlefriendinvitebyname) | ✓ | · | · | · |
| [SendVerifiedBattleNetFriendInvite](#c_battlenetsendverifiedbattlenetfriendinvite) | ✓ | · | · | · |
| [SendWhisper](#c_battlenetsendwhisper) | ✓ | ✓ | ✓ | ✓ |
| [SetAFK](#c_battlenetsetafk) | ✓ | ✓ | ✓ | ✓ |
| [SetAppearOffline](#c_battlenetsetappearoffline) | ✓ | · | · | · |
| [SetCustomMessage](#c_battlenetsetcustommessage) | ✓ | ✓ | ✓ | ✓ |
| [SetCustomTitleFriendName](#c_battlenetsetcustomtitlefriendname) | ✓ | · | · | · |
| [SetDND](#c_battlenetsetdnd) | ✓ | ✓ | ✓ | ✓ |
| [SetFriendTags](#c_battlenetsetfriendtags) | ✓ | · | · | · |

### C_BattleNet.AreFriendTagsEnabled

**Versions:** Retail `[R---]`

```lua
areFriendTagsEnabled = C_BattleNet.AreFriendTagsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `areFriendTagsEnabled` | `bool` |  |

### C_BattleNet.AreHighResTexturesInstalled

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
installed = C_BattleNet.AreHighResTexturesInstalled()
```

| Return | Type | Notes |
|---|---|---|
| `installed` | `bool` |  |

### C_BattleNet.AreRealIDFriendsEnabled

**Versions:** none (also listed in Blizzard's export for Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[-etm]`

```lua
areRealIDFriendsEnabled = C_BattleNet.AreRealIDFriendsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `areRealIDFriendsEnabled` | `bool` |  |

### C_BattleNet.AreTitleFriendCustomNamesEnabled

**Versions:** Retail `[R---]`

```lua
areTitleFriendCustomNamesEnabled = C_BattleNet.AreTitleFriendCustomNamesEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `areTitleFriendCustomNamesEnabled` | `bool` |  |

### C_BattleNet.AreTitleFriendsEnabled

**Versions:** Retail `[R---]`

```lua
areTitleFriendsEnabled = C_BattleNet.AreTitleFriendsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `areTitleFriendsEnabled` | `bool` |  |

### C_BattleNet.BNCheckBattleTagInviteToRecentAlly

**Versions:** all flavors `[RETM]`

```lua
C_BattleNet.BNCheckBattleTagInviteToRecentAlly(recentAllyGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `recentAllyGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.BNCheckTitleFriendInviteToUnit

**Versions:** Retail `[R---]`

```lua
C_BattleNet.BNCheckTitleFriendInviteToUnit(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.CanToggleHighResTexturesWithoutClientReload

**Versions:** Retail, MoP `[R--M]`

```lua
canToggle = C_BattleNet.CanToggleHighResTexturesWithoutClientReload()
```

| Return | Type | Notes |
|---|---|---|
| `canToggle` | `bool` |  |

### C_BattleNet.GetAccountInfoByGUID

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** Retail `[R---]`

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

### C_BattleNet.GetFriendAccountInfo

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** Retail `[R---]`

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

### C_BattleNet.GetFriendNumGameAccounts

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
C_BattleNet.InstallHighResTextures()
```

Flags: `HasRestrictions`

### C_BattleNet.InviteFriend

**Versions:** all flavors `[RETM]`

```lua
C_BattleNet.InviteFriend(gameAccountID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameAccountID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.IsBattleNetFriendsListEnabled

**Versions:** Retail `[R---]`

```lua
isBattleNetFriendsListEnabled = C_BattleNet.IsBattleNetFriendsListEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isBattleNetFriendsListEnabled` | `bool` |  |

### C_BattleNet.IsBattleNetFriendsListSupported

**Versions:** Retail `[R---]`

```lua
isBattleNetFriendsListSupported = C_BattleNet.IsBattleNetFriendsListSupported()
```

| Return | Type | Notes |
|---|---|---|
| `isBattleNetFriendsListSupported` | `bool` |  |

### C_BattleNet.SearchFriends

**Versions:** Retail `[R---]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** Retail `[R---]`

```lua
C_BattleNet.SendTitleFriendInviteByName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SendVerifiedBattleNetFriendInvite

**Versions:** Retail `[R---]`

```lua
C_BattleNet.SendVerifiedBattleNetFriendInvite()
```

### C_BattleNet.SendWhisper

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
C_BattleNet.SetAFK(isAFK)
```

| Argument | Type | Notes |
|---|---|---|
| `isAFK` | `bool` | default `True` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetAppearOffline

**Versions:** Retail `[R---]`

```lua
C_BattleNet.SetAppearOffline(isAppearOffline)
```

| Argument | Type | Notes |
|---|---|---|
| `isAppearOffline` | `bool` | default `True` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetCustomMessage

**Versions:** all flavors `[RETM]`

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

**Versions:** Retail `[R---]`

```lua
C_BattleNet.SetCustomTitleFriendName(id, customName)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `customName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetDND

**Versions:** all flavors `[RETM]`

```lua
C_BattleNet.SetDND(isDND)
```

| Argument | Type | Notes |
|---|---|---|
| `isDND` | `bool` | default `True` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetFriendTags

**Versions:** Retail `[R---]`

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

*Structure* · **Versions:** Retail `[R---]`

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

*Structure* · **Versions:** all flavors `[RETM]`

**In Retail:**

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

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `inviteID` | `number` |  |
| `accountName` | `kstringAuroraName` |  |
| `creationTimestamp` | `number` |  |
| `friendLevel` | [`BattleNetFriendLevel?`](BattleNetShared.md#battlenetfriendlevel) |  |

### BNetGameAccountInfo

*Structure* · **Versions:** all flavors `[RETM]`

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
