# DiscordConstants

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** DiscordConstants
- **Source file(s):** `DiscordConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### DiscordAccountType

Lua: `Enum.DiscordAccountType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Normal` | 0 |
| `Provisional` | 1 |

### DiscordChannelID

Lua: `Enum.DiscordChannelID`

*Enumeration* · **Versions:** Forever `[F----]`

| Name | Value |
|---|---|
| `InvalidDiscordID` | 0 |

### DiscordChatInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `userID` | `DiscordMemberOpaqueID` |  |
| `globalName` | `string` |  |
| `type` | [`DiscordDisplayNameType`](#discorddisplaynametype) | default `Default` |
| `lastOnlineGUID` | `WOWGUID` |  |
| `lastOnlineName` | `string` |  |
| `hasAttachment` | `bool` |  |
| `hasPoll` | `bool` |  |
| `hasEmbed` | `bool` |  |
| `hasSticker` | `bool` |  |
| `hasEmoji` | `bool` |  |
| `hasError` | `bool` |  |
| `hasForwardedMessage` | `bool` |  |
| `forwardedMessage` | `string` |  |
| `fromDiscord` | `bool` |  |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `userID` | [`DiscordID`](#discordid) |  |
| `globalName` | `string` |  |
| `type` | [`DiscordDisplayNameType`](#discorddisplaynametype) | default `Default` |
| `lastOnlineGUID` | `WOWGUID` |  |
| `lastOnlineName` | `string` |  |
| `hasAttachment` | `bool` |  |
| `hasPoll` | `bool` |  |
| `hasEmbed` | `bool` |  |
| `hasSticker` | `bool` |  |
| `hasEmoji` | `bool` |  |
| `hasError` | `bool` |  |
| `hasForwardedMessage` | `bool` |  |
| `forwardedMessage` | `string` |  |
| `fromDiscord` | `bool` |  |

### DiscordDisplayNameType

Lua: `Enum.DiscordDisplayNameType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Default` | 0 |
| `LastOnline` | 1 |
| `GlobalName` | 2 |

### DiscordGuildID

Lua: `Enum.DiscordGuildID`

*Enumeration* · **Versions:** Forever `[F----]`

| Name | Value |
|---|---|
| `InvalidDiscordID` | 0 |

### DiscordGuildSettings

Lua: `Enum.DiscordGuildSettings`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `SeparateStream` | 1 |

### DiscordID

Lua: `Enum.DiscordID`

*Enumeration* · **Versions:** Forever `[F----]`

| Name | Value |
|---|---|
| `InvalidDiscordID` | 0 |

### DiscordLobbyID

Lua: `Enum.DiscordLobbyID`

*Enumeration* · **Versions:** Forever `[F----]`

| Name | Value |
|---|---|
| `InvalidDiscordID` | 0 |

### DiscordMemberID

Lua: `Enum.DiscordMemberID`

*Enumeration* · **Versions:** Forever `[F----]`

| Name | Value |
|---|---|
| `InvalidDiscordID` | 0 |

### DiscordMessageID

Lua: `Enum.DiscordMessageID`

*Enumeration* · **Versions:** Forever `[F----]`

| Name | Value |
|---|---|
| `InvalidDiscordID` | 0 |
