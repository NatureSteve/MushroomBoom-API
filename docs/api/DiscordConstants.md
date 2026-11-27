# DiscordConstants

- **Present in:** Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** DiscordConstants
- **Source file(s):** `DiscordConstantsDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### DiscordAccountType

Lua: `Enum.DiscordAccountType`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Normal` | 0 |
| `Provisional` | 1 |

### DiscordChatInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `userID` | `DiscordID` |  |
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

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Default` | 0 |
| `LastOnline` | 1 |
| `GlobalName` | 2 |

### DiscordGuildSettings

Lua: `Enum.DiscordGuildSettings`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `SeparateStream` | 1 |
