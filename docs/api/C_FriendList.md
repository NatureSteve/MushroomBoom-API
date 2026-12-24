# C_FriendList

- **Present in:** all flavors
- **Namespace:** `C_FriendList` (functions are called as `C_FriendList.Name(...)`)
- **Blizzard system name(s):** FriendList
- **Source file(s):** `FriendListDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddFriend](#c_friendlistaddfriend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AddIgnore](#c_friendlistaddignore) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AddOrDelIgnore](#c_friendlistaddordelignore) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AddOrRemoveFriend](#c_friendlistaddorremovefriend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DelIgnore](#c_friendlistdelignore) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DelIgnoreByIndex](#c_friendlistdelignorebyindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFriendInfo](#c_friendlistgetfriendinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFriendInfoByIndex](#c_friendlistgetfriendinfobyindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIgnoreName](#c_friendlistgetignorename) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumFriends](#c_friendlistgetnumfriends) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumIgnores](#c_friendlistgetnumignores) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumOnlineFriends](#c_friendlistgetnumonlinefriends) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumWhoResults](#c_friendlistgetnumwhoresults) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSelectedFriend](#c_friendlistgetselectedfriend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSelectedIgnore](#c_friendlistgetselectedignore) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetWhoInfo](#c_friendlistgetwhoinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetWhoRaceFilters](#c_friendlistgetwhoracefilters) | ✓ | ✓ | · | · | · |
| [IsFriend](#c_friendlistisfriend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsIgnored](#c_friendlistisignored) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsIgnoredByGuid](#c_friendlistisignoredbyguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsLegacyFriendSystemEnabled](#c_friendlistislegacyfriendsystemenabled) | ✓ | ✓ | · | · | · |
| [IsOnIgnoredList](#c_friendlistisonignoredlist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveFriend](#c_friendlistremovefriend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveFriendByIndex](#c_friendlistremovefriendbyindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendWho](#c_friendlistsendwho) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFriendNotes](#c_friendlistsetfriendnotes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFriendNotesByIndex](#c_friendlistsetfriendnotesbyindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSelectedFriend](#c_friendlistsetselectedfriend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSelectedIgnore](#c_friendlistsetselectedignore) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetWhoToUi](#c_friendlistsetwhotoui) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShowFriends](#c_friendlistshowfriends) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SortWho](#c_friendlistsortwho) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_FriendList.AddFriend

**Versions:** all flavors `[FRETM]`

```lua
C_FriendList.AddFriend(name, notes?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `notes` | `cstring?` |  |

Flags: `HasRestrictions`, `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.AddIgnore

**Versions:** all flavors `[FRETM]`

```lua
added = C_FriendList.AddIgnore(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `added` | `bool` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.AddOrDelIgnore

**Versions:** all flavors `[FRETM]`

```lua
C_FriendList.AddOrDelIgnore(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.AddOrRemoveFriend

**Versions:** all flavors `[FRETM]`

```lua
C_FriendList.AddOrRemoveFriend(name, notes)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `notes` | `cstring` |  |

Flags: `HasRestrictions`, `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.DelIgnore

**Versions:** all flavors `[FRETM]`

```lua
removed = C_FriendList.DelIgnore(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `removed` | `bool` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.DelIgnoreByIndex

**Versions:** all flavors `[FRETM]`

```lua
C_FriendList.DelIgnoreByIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.GetFriendInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_FriendList.GetFriendInfo(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`FriendInfo`](#friendinfo) |  |

Flags: `MayReturnNothing`, `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.GetFriendInfoByIndex

**Versions:** all flavors `[FRETM]`

```lua
info = C_FriendList.GetFriendInfoByIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`FriendInfo`](#friendinfo) |  |

Flags: `MayReturnNothing`, `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.GetIgnoreName

**Versions:** all flavors `[FRETM]`

```lua
name = C_FriendList.GetIgnoreName(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string?` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.GetNumFriends

**Versions:** all flavors `[FRETM]`

```lua
numFriends = C_FriendList.GetNumFriends()
```

| Return | Type | Notes |
|---|---|---|
| `numFriends` | `number` |  |

Flags: `RequiresFriendList`

### C_FriendList.GetNumIgnores

**Versions:** all flavors `[FRETM]`

```lua
numIgnores = C_FriendList.GetNumIgnores()
```

| Return | Type | Notes |
|---|---|---|
| `numIgnores` | `number` |  |

Flags: `RequiresFriendList`

### C_FriendList.GetNumOnlineFriends

**Versions:** all flavors `[FRETM]`

```lua
numOnline = C_FriendList.GetNumOnlineFriends()
```

| Return | Type | Notes |
|---|---|---|
| `numOnline` | `number` |  |

Flags: `RequiresFriendList`

### C_FriendList.GetNumWhoResults

**Versions:** all flavors `[FRETM]`

```lua
numWhos, totalNumWhos = C_FriendList.GetNumWhoResults()
```

| Return | Type | Notes |
|---|---|---|
| `numWhos` | `number` |  |
| `totalNumWhos` | `number` |  |

Flags: `RequiresFriendList`

### C_FriendList.GetSelectedFriend

**Versions:** all flavors `[FRETM]`

```lua
index = C_FriendList.GetSelectedFriend()
```

| Return | Type | Notes |
|---|---|---|
| `index` | `luaIndex?` |  |

Flags: `RequiresFriendList`

### C_FriendList.GetSelectedIgnore

**Versions:** all flavors `[FRETM]`

```lua
index = C_FriendList.GetSelectedIgnore()
```

| Return | Type | Notes |
|---|---|---|
| `index` | `luaIndex?` |  |

Flags: `RequiresFriendList`

### C_FriendList.GetWhoInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_FriendList.GetWhoInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`WhoInfo`](#whoinfo) |  |

Flags: `MayReturnNothing`, `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.GetWhoRaceFilters

**Versions:** Forever, Retail `[FR---]`

```lua
filters = C_FriendList.GetWhoRaceFilters()
```

| Return | Type | Notes |
|---|---|---|
| `filters` | [`WhoFilter[]`](#whofilter) |  |

Flags: `RequiresFriendList`

### C_FriendList.IsFriend

**Versions:** all flavors `[FRETM]`

```lua
isFriend = C_FriendList.IsFriend(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isFriend` | `bool` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.IsIgnored

**Versions:** all flavors `[FRETM]`

```lua
isIgnored = C_FriendList.IsIgnored(token)
```

| Argument | Type | Notes |
|---|---|---|
| `token` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isIgnored` | `bool` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.IsIgnoredByGuid

**Versions:** all flavors `[FRETM]`

```lua
isIgnored = C_FriendList.IsIgnoredByGuid(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isIgnored` | `bool` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.IsLegacyFriendSystemEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
isLegacyFriendSystemEnabled = C_FriendList.IsLegacyFriendSystemEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isLegacyFriendSystemEnabled` | `bool` |  |

Flags: `RequiresFriendList`

### C_FriendList.IsOnIgnoredList

**Versions:** all flavors `[FRETM]`

```lua
isIgnored = C_FriendList.IsOnIgnoredList(token)
```

| Argument | Type | Notes |
|---|---|---|
| `token` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isIgnored` | `bool` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.RemoveFriend

**Versions:** all flavors `[FRETM]`

```lua
removed = C_FriendList.RemoveFriend(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `removed` | `bool` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.RemoveFriendByIndex

**Versions:** all flavors `[FRETM]`

```lua
C_FriendList.RemoveFriendByIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.SendWho

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
C_FriendList.SendWho(filter, origin?, filters?)
```

| Argument | Type | Notes |
|---|---|---|
| `filter` | `cstring` |  |
| `origin` | `number?` |  |
| `filters` | [`SendWhoFilters?`](#sendwhofilters) |  |

Flags: `HasRestrictions`, `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
C_FriendList.SendWho(filter, origin?)
```

| Argument | Type | Notes |
|---|---|---|
| `filter` | `cstring` |  |
| `origin` | `number?` |  |

Flags: `HasRestrictions`, `RequiresFriendList`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_FriendList.SetFriendNotes

**Versions:** all flavors `[FRETM]`

```lua
found = C_FriendList.SetFriendNotes(name, notes)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `notes` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `found` | `bool` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.SetFriendNotesByIndex

**Versions:** all flavors `[FRETM]`

```lua
C_FriendList.SetFriendNotesByIndex(index, notes)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `notes` | `cstring` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.SetSelectedFriend

**Versions:** all flavors `[FRETM]`

```lua
C_FriendList.SetSelectedFriend(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.SetSelectedIgnore

**Versions:** all flavors `[FRETM]`

```lua
C_FriendList.SetSelectedIgnore(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.SetWhoToUi

**Versions:** all flavors `[FRETM]`

```lua
C_FriendList.SetWhoToUi(whoToUi)
```

| Argument | Type | Notes |
|---|---|---|
| `whoToUi` | `bool` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

### C_FriendList.ShowFriends

**Versions:** all flavors `[FRETM]`

```lua
C_FriendList.ShowFriends()
```

Flags: `RequiresFriendList`

### C_FriendList.SortWho

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
C_FriendList.SortWho(sorting, ascending?)
```

| Argument | Type | Notes |
|---|---|---|
| `sorting` | `cstring` |  |
| `ascending` | `bool?` |  |

Flags: `RequiresFriendList`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
C_FriendList.SortWho(sorting)
```

| Argument | Type | Notes |
|---|---|---|
| `sorting` | `cstring` |  |

Flags: `RequiresFriendList`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BATTLETAG_INVITE_SHOW](#battletag_invite_show) | · | · | ✓ | ✓ | ✓ |
| [BATTLE_NET_FRIEND_TAG_ENABLED_STATUS_UPDATED](#battle_net_friend_tag_enabled_status_updated) | ✓ | ✓ | · | · | · |
| [BATTLE_NET_TITLE_FRIEND_CUSTOM_NAME_ENABLED_STATUS_UPDATED](#battle_net_title_friend_custom_name_enabled_status_updated) | ✓ | ✓ | · | · | · |
| [BN_BLOCK_FAILED_TOO_MANY](#bn_block_failed_too_many) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_BLOCK_LIST_UPDATED](#bn_block_list_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_CHAT_WHISPER_UNDELIVERABLE](#bn_chat_whisper_undeliverable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_CONNECTED](#bn_connected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_CUSTOM_MESSAGE_CHANGED](#bn_custom_message_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_CUSTOM_MESSAGE_LOADED](#bn_custom_message_loaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_DISCONNECTED](#bn_disconnected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_FRIEND_ACCOUNT_OFFLINE](#bn_friend_account_offline) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_FRIEND_ACCOUNT_ONLINE](#bn_friend_account_online) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_FRIEND_INFO_CHANGED](#bn_friend_info_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_FRIEND_INVITE_ADDED](#bn_friend_invite_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_FRIEND_INVITE_LIST_INITIALIZED](#bn_friend_invite_list_initialized) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_FRIEND_INVITE_REMOVED](#bn_friend_invite_removed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_FRIEND_LIST_SIZE_CHANGED](#bn_friend_list_size_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_INFO_CHANGED](#bn_info_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BN_REQUEST_FOF_SUCCEEDED](#bn_request_fof_succeeded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONFIRM_BATTLE_NET_FRIEND_INVITE_SHOW](#confirm_battle_net_friend_invite_show) | ✓ | ✓ | · | · | · |
| [FRIENDLIST_UPDATE](#friendlist_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IGNORELIST_UPDATE](#ignorelist_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LEGACY_FRIEND_SYSTEM_STATUS_UPDATED](#legacy_friend_system_status_updated) | ✓ | ✓ | · | · | · |
| [MUTELIST_UPDATE](#mutelist_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEW_MATCHMAKING_PARTY_INVITE](#new_matchmaking_party_invite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [REJECTED_MATCHMAKING_PARTY_INVITE](#rejected_matchmaking_party_invite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SOCIAL_UI_FRIENDS_LIST_SYSTEM_STATUS_UPDATED](#social_ui_friends_list_system_status_updated) | ✓ | ✓ | · | · | · |
| [WHO_LIST_UPDATE](#who_list_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### BATTLETAG_INVITE_SHOW

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SynchronousEvent`

### BATTLE_NET_FRIEND_TAG_ENABLED_STATUS_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### BATTLE_NET_TITLE_FRIEND_CUSTOM_NAME_ENABLED_STATUS_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### BN_BLOCK_FAILED_TOO_MANY

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `blockType` | `cstring` |  |

Flags: `SynchronousEvent`

### BN_BLOCK_LIST_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BN_CHAT_WHISPER_UNDELIVERABLE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `senderID` | `number` |  |

Flags: `SynchronousEvent`

### BN_CONNECTED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `suppressNotification` | `bool` | default `False` |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

No payload.

Flags: `SynchronousEvent`

### BN_CUSTOM_MESSAGE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `id` | `number?` |  |

Flags: `SynchronousEvent`

### BN_CUSTOM_MESSAGE_LOADED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BN_DISCONNECTED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `result` | `bool` |  |
| `suppressNotification` | `bool` | default `False` |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SynchronousEvent`

### BN_FRIEND_ACCOUNT_OFFLINE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `friendId` | `number` |  |
| `isCompanionApp` | `bool` | default `False` |

Flags: `SynchronousEvent`

### BN_FRIEND_ACCOUNT_ONLINE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `friendId` | `number` |  |
| `isCompanionApp` | `bool` | default `False` |

Flags: `SynchronousEvent`

### BN_FRIEND_INFO_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `friendIndex` | `luaIndex?` |  |

Flags: `SynchronousEvent`

### BN_FRIEND_INVITE_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `accountID` | `number` |  |

Flags: `SynchronousEvent`

### BN_FRIEND_INVITE_LIST_INITIALIZED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `listSize` | `number` |  |

Flags: `SynchronousEvent`

### BN_FRIEND_INVITE_REMOVED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BN_FRIEND_LIST_SIZE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `accountID` | `number?` |  |

Flags: `SynchronousEvent`

### BN_INFO_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BN_REQUEST_FOF_SUCCEEDED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CONFIRM_BATTLE_NET_FRIEND_INVITE_SHOW

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `friendLevel` | [`BattleNetFriendLevel`](BattleNetShared.md#battlenetfriendlevel) |  |

Flags: `SynchronousEvent`

### FRIENDLIST_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### IGNORELIST_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LEGACY_FRIEND_SYSTEM_STATUS_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### MUTELIST_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### NEW_MATCHMAKING_PARTY_INVITE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### REJECTED_MATCHMAKING_PARTY_INVITE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SynchronousEvent`

### SOCIAL_UI_FRIENDS_LIST_SYSTEM_STATUS_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### WHO_LIST_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### FriendInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `connected` | `bool` |  |
| `name` | `string` |  |
| `className` | `string?` |  |
| `area` | `string?` |  |
| `notes` | `string?` |  |
| `guid` | `WOWGUID` |  |
| `level` | `number` |  |
| `dnd` | `bool` |  |
| `afk` | `bool` |  |
| `rafLinkType` | [`RafLinkType`](RecruitAFriendShared.md#raflinktype) |  |

### SendWhoFilters

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `classIDs` | `number[]` |  |
| `raceIDs` | `number[]` |  |
| `uiMapIDs` | `number[]` |  |

### WhoFilter

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `ID` | `number` |  |

### WhoInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `fullName` | `string` |  |
| `fullGuildName` | `string` |  |
| `level` | `number` |  |
| `raceStr` | `string` |  |
| `classStr` | `string` |  |
| `area` | `string` |  |
| `filename` | `string?` |  |
| `gender` | `number` |  |
| `timerunningSeasonID` | `number?` |  |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RequiresFriendList` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ | ✓ |
