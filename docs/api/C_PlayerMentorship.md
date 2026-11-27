# C_PlayerMentorship

- **Present in:** Retail
- **Namespace:** `C_PlayerMentorship` (functions are called as `C_PlayerMentorship.Name(...)`)
- **Blizzard system name(s):** PlayerMentorship
- **Source file(s):** `PlayerMentorshipDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetMentorLevelRequirement](#c_playermentorshipgetmentorlevelrequirement) | ✓ | · | · | · |
| [GetMentorRequirements](#c_playermentorshipgetmentorrequirements) | ✓ | · | · | · |
| [GetMentorshipStatus](#c_playermentorshipgetmentorshipstatus) | ✓ | · | · | · |
| [IsActivePlayerConsideredNewcomer](#c_playermentorshipisactiveplayerconsiderednewcomer) | ✓ | · | · | · |
| [IsMentorRestricted](#c_playermentorshipismentorrestricted) | ✓ | · | · | · |

### C_PlayerMentorship.GetMentorLevelRequirement

**Versions:** Retail `[R---]`

```lua
level = C_PlayerMentorship.GetMentorLevelRequirement()
```

| Return | Type | Notes |
|---|---|---|
| `level` | `number?` |  |

### C_PlayerMentorship.GetMentorRequirements

**Versions:** Retail `[R---]`

```lua
achievementIDs, optionalAchievementIDs, optionalCompleteAtLeastCount = C_PlayerMentorship.GetMentorRequirements()
```

| Return | Type | Notes |
|---|---|---|
| `achievementIDs` | `number[]` |  |
| `optionalAchievementIDs` | `number[]` |  |
| `optionalCompleteAtLeastCount` | `number` |  |

### C_PlayerMentorship.GetMentorshipStatus

**Versions:** Retail `[R---]`

```lua
status = C_PlayerMentorship.GetMentorshipStatus(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `status` | [`PlayerMentorshipStatus`](PlayerMentorshipConstants.md#playermentorshipstatus) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerMentorship.IsActivePlayerConsideredNewcomer

**Versions:** Retail `[R---]`

```lua
isConsideredNewcomer = C_PlayerMentorship.IsActivePlayerConsideredNewcomer()
```

| Return | Type | Notes |
|---|---|---|
| `isConsideredNewcomer` | `bool` |  |

### C_PlayerMentorship.IsMentorRestricted

**Versions:** Retail `[R---]`

```lua
isRestricted = C_PlayerMentorship.IsMentorRestricted()
```

| Return | Type | Notes |
|---|---|---|
| `isRestricted` | `bool` |  |

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [MENTORSHIP_STATUS_CHANGED](#mentorship_status_changed) | ✓ | · | · | · |
| [NEWCOMER_GRADUATION](#newcomer_graduation) | ✓ | · | · | · |

### MENTORSHIP_STATUS_CHANGED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### NEWCOMER_GRADUATION

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`
