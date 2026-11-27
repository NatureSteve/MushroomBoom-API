# C_PlayerMentorship

- **Present in:** Forever, Retail
- **Namespace:** `C_PlayerMentorship` (functions are called as `C_PlayerMentorship.Name(...)`)
- **Blizzard system name(s):** PlayerMentorship
- **Source file(s):** `PlayerMentorshipDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetMentorLevelRequirement](#c_playermentorshipgetmentorlevelrequirement) | ✓ | ✓ | · | · | · |
| [GetMentorRequirements](#c_playermentorshipgetmentorrequirements) | ✓ | ✓ | · | · | · |
| [GetMentorshipStatus](#c_playermentorshipgetmentorshipstatus) | ✓ | ✓ | · | · | · |
| [IsActivePlayerConsideredNewcomer](#c_playermentorshipisactiveplayerconsiderednewcomer) | ✓ | ✓ | · | · | · |
| [IsMentorRestricted](#c_playermentorshipismentorrestricted) | ✓ | ✓ | · | · | · |

### C_PlayerMentorship.GetMentorLevelRequirement

**Versions:** Forever, Retail `[FR---]`

```lua
level = C_PlayerMentorship.GetMentorLevelRequirement()
```

| Return | Type | Notes |
|---|---|---|
| `level` | `number?` |  |

### C_PlayerMentorship.GetMentorRequirements

**Versions:** Forever, Retail `[FR---]`

```lua
achievementIDs, optionalAchievementIDs, optionalCompleteAtLeastCount = C_PlayerMentorship.GetMentorRequirements()
```

| Return | Type | Notes |
|---|---|---|
| `achievementIDs` | `number[]` |  |
| `optionalAchievementIDs` | `number[]` |  |
| `optionalCompleteAtLeastCount` | `number` |  |

### C_PlayerMentorship.GetMentorshipStatus

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
isConsideredNewcomer = C_PlayerMentorship.IsActivePlayerConsideredNewcomer()
```

| Return | Type | Notes |
|---|---|---|
| `isConsideredNewcomer` | `bool` |  |

### C_PlayerMentorship.IsMentorRestricted

**Versions:** Forever, Retail `[FR---]`

```lua
isRestricted = C_PlayerMentorship.IsMentorRestricted()
```

| Return | Type | Notes |
|---|---|---|
| `isRestricted` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [MENTORSHIP_STATUS_CHANGED](#mentorship_status_changed) | ✓ | ✓ | · | · | · |
| [NEWCOMER_GRADUATION](#newcomer_graduation) | ✓ | ✓ | · | · | · |

### MENTORSHIP_STATUS_CHANGED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### NEWCOMER_GRADUATION

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`
