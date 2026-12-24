# C_AchievementTelemetry

- **Present in:** all flavors
- **Namespace:** `C_AchievementTelemetry` (functions are called as `C_AchievementTelemetry.Name(...)`)
- **Blizzard system name(s):** AchievementTelemetry
- **Source file(s):** `AchievementTelemetryDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [LinkAchievementInClub](#c_achievementtelemetrylinkachievementinclub) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LinkAchievementInWhisper](#c_achievementtelemetrylinkachievementinwhisper) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShowAchievements](#c_achievementtelemetryshowachievements) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_AchievementTelemetry.LinkAchievementInClub

**Versions:** all flavors `[FRETM]`

```lua
C_AchievementTelemetry.LinkAchievementInClub(achievementID)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_AchievementTelemetry.LinkAchievementInWhisper

**Versions:** all flavors `[FRETM]`

```lua
C_AchievementTelemetry.LinkAchievementInWhisper(achievementID)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_AchievementTelemetry.ShowAchievements

**Versions:** all flavors `[FRETM]`

```lua
C_AchievementTelemetry.ShowAchievements()
```
