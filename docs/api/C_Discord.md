# C_Discord

- **Present in:** Retail
- **Namespace:** `C_Discord` (functions are called as `C_Discord.Name(...)`)
- **Blizzard system name(s):** Discord
- **Source file(s):** `DiscordDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [Authorize](#c_discordauthorize) | ✓ | · | · | · |
| [GetDiscordChannelName](#c_discordgetdiscordchannelname) | ✓ | · | · | · |
| [GetDiscordUserID](#c_discordgetdiscorduserid) | ✓ | · | · | · |
| [GetDiscordUserName](#c_discordgetdiscordusername) | ✓ | · | · | · |
| [GetDisplayNameType](#c_discordgetdisplaynametype) | ✓ | · | · | · |
| [GetGuildLinkStatus](#c_discordgetguildlinkstatus) | ✓ | · | · | · |
| [GetNumDiscordChannels](#c_discordgetnumdiscordchannels) | ✓ | · | · | · |
| [GetNumDiscordServers](#c_discordgetnumdiscordservers) | ✓ | · | · | · |
| [GetServerLinkableChannels](#c_discordgetserverlinkablechannels) | ✓ | · | · | · |
| [GetServerName](#c_discordgetservername) | ✓ | · | · | · |
| [GuildLink](#c_discordguildlink) | ✓ | · | · | · |
| [GuildUnlink](#c_discordguildunlink) | ✓ | · | · | · |
| [IsEnabled](#c_discordisenabled) | ✓ | · | · | · |
| [IsGuildChannelLinked](#c_discordisguildchannellinked) | ✓ | · | · | · |
| [IsGuildSettingSet](#c_discordisguildsettingset) | ✓ | · | · | · |
| [IsUserOAuthed](#c_discordisuseroauthed) | ✓ | · | · | · |
| [RefreshAuth](#c_discordrefreshauth) | ✓ | · | · | · |
| [SetGuildSetting](#c_discordsetguildsetting) | ✓ | · | · | · |
| [UpdateDiscordServers](#c_discordupdatediscordservers) | ✓ | · | · | · |
| [UpdateGuildLobby](#c_discordupdateguildlobby) | ✓ | · | · | · |

### C_Discord.Authorize

**Versions:** Retail `[R---]`

```lua
C_Discord.Authorize()
```

Flags: `HasRestrictions`

### C_Discord.GetDiscordChannelName

**Versions:** Retail `[R---]`

```lua
name = C_Discord.GetDiscordChannelName(serverIndex, channelIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `serverIndex` | `luaIndex` |  |
| `channelIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Discord.GetDiscordUserID

**Versions:** Retail `[R---]`

```lua
userID = C_Discord.GetDiscordUserID()
```

| Return | Type | Notes |
|---|---|---|
| `userID` | `DiscordID` |  |

Flags: `HasRestrictions`

### C_Discord.GetDiscordUserName

**Versions:** Retail `[R---]`

```lua
userName = C_Discord.GetDiscordUserName(userID)
```

| Argument | Type | Notes |
|---|---|---|
| `userID` | `DiscordID` |  |

| Return | Type | Notes |
|---|---|---|
| `userName` | `KStringDiscordUserName` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Discord.GetDisplayNameType

**Versions:** Retail `[R---]`

```lua
type = C_Discord.GetDisplayNameType()
```

| Return | Type | Notes |
|---|---|---|
| `type` | [`DiscordDisplayNameType`](DiscordConstants.md#discorddisplaynametype) |  |

Flags: `HasRestrictions`

### C_Discord.GetGuildLinkStatus

**Versions:** Retail `[R---]`

```lua
isFullyLinked, linkedChannelName, linkedServerName = C_Discord.GetGuildLinkStatus()
```

| Return | Type | Notes |
|---|---|---|
| `isFullyLinked` | `bool` |  |
| `linkedChannelName` | `string` |  |
| `linkedServerName` | `string` |  |

Flags: `HasRestrictions`

### C_Discord.GetNumDiscordChannels

**Versions:** Retail `[R---]`

```lua
count, valid = C_Discord.GetNumDiscordChannels(serverIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `serverIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |
| `valid` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Discord.GetNumDiscordServers

**Versions:** Retail `[R---]`

```lua
count = C_Discord.GetNumDiscordServers()
```

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `HasRestrictions`

### C_Discord.GetServerLinkableChannels

**Versions:** Retail `[R---]`

```lua
C_Discord.GetServerLinkableChannels(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Discord.GetServerName

**Versions:** Retail `[R---]`

```lua
name = C_Discord.GetServerName(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Discord.GuildLink

**Versions:** Retail `[R---]`

```lua
C_Discord.GuildLink(serverIndex, channelIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `serverIndex` | `luaIndex` |  |
| `channelIndex` | `luaIndex` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Discord.GuildUnlink

**Versions:** Retail `[R---]`

```lua
C_Discord.GuildUnlink()
```

Flags: `HasRestrictions`

### C_Discord.IsEnabled

**Versions:** Retail `[R---]`

```lua
enabled = C_Discord.IsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_Discord.IsGuildChannelLinked

**Versions:** Retail `[R---]`

```lua
isLinked = C_Discord.IsGuildChannelLinked()
```

| Return | Type | Notes |
|---|---|---|
| `isLinked` | `bool` |  |

Flags: `HasRestrictions`

### C_Discord.IsGuildSettingSet

**Versions:** Retail `[R---]`

```lua
isSet = C_Discord.IsGuildSettingSet(setting)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`DiscordGuildSettings`](DiscordConstants.md#discordguildsettings) |  |

| Return | Type | Notes |
|---|---|---|
| `isSet` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Discord.IsUserOAuthed

**Versions:** Retail `[R---]`

```lua
hasOAuth = C_Discord.IsUserOAuthed()
```

| Return | Type | Notes |
|---|---|---|
| `hasOAuth` | `bool` |  |

Flags: `HasRestrictions`

### C_Discord.RefreshAuth

**Versions:** Retail `[R---]`

```lua
C_Discord.RefreshAuth()
```

Flags: `HasRestrictions`

### C_Discord.SetGuildSetting

**Versions:** Retail `[R---]`

```lua
C_Discord.SetGuildSetting(setting, set)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`DiscordGuildSettings`](DiscordConstants.md#discordguildsettings) |  |
| `set` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Discord.UpdateDiscordServers

**Versions:** Retail `[R---]`

```lua
C_Discord.UpdateDiscordServers()
```

Flags: `HasRestrictions`

### C_Discord.UpdateGuildLobby

**Versions:** Retail `[R---]`

```lua
C_Discord.UpdateGuildLobby()
```

Flags: `HasRestrictions`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [DISCORD_GUILD_ACHIEVEMENT](#discord_guild_achievement) | ✓ | · | · | · |
| [DISCORD_GUILD_LOBBY_UPDATE](#discord_guild_lobby_update) | ✓ | · | · | · |
| [DISCORD_GUILD_SETTINGS_UPDATE](#discord_guild_settings_update) | ✓ | · | · | · |
| [DISCORD_LINK_UPDATE](#discord_link_update) | ✓ | · | · | · |
| [DISCORD_SERVER_LIST_UPDATE](#discord_server_list_update) | ✓ | · | · | · |
| [DISCORD_STATUS_UPDATE](#discord_status_update) | ✓ | · | · | · |

### DISCORD_GUILD_ACHIEVEMENT

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

Flags: `SynchronousEvent`

### DISCORD_GUILD_LOBBY_UPDATE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### DISCORD_GUILD_SETTINGS_UPDATE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### DISCORD_LINK_UPDATE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### DISCORD_SERVER_LIST_UPDATE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### DISCORD_STATUS_UPDATE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`
