# C_SocialUI

- **Present in:** Forever, Retail
- **Namespace:** `C_SocialUI` (functions are called as `C_SocialUI.Name(...)`)
- **Blizzard system name(s):** SocialUI
- **Source file(s):** `SocialUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [IsSystemEnabled](#c_socialuiissystemenabled) | ✓ | ✓ | · | · | · |

### C_SocialUI.IsSystemEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
isSocialUISystemEnabled = C_SocialUI.IsSystemEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isSocialUISystemEnabled` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SOCIAL_UI_SYSTEM_STATUS_UPDATED](#social_ui_system_status_updated) | ✓ | ✓ | · | · | · |

### SOCIAL_UI_SYSTEM_STATUS_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### SocialSystemType

Lua: `Enum.SocialSystemType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Friends` | 0 |
| `QuickJoin` | 1 |
| `RaidList` | 2 |
| `RecruitAFriend` | 3 |
| `RecentAllies` | 4 |

### SocialUIBlockType

Lua: `Enum.SocialUIBlockType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Ignore` | 1 |
| `BattleNetInviteBlock` | 2 |

### SocialUIPresenceType

Lua: `Enum.SocialUIPresenceType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Unknown` | 0 |
| `Online` | 1 |
| `Offline` | 2 |
| `Away` | 3 |
| `Busy` | 4 |
| `AppearOffline` | 5 |
