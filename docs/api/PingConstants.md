# PingConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PingConstants
- **Source file(s):** `PingConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### PingMode

Lua: `Enum.PingMode`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `KeyDown` | 0 |
| `ClickDrag` | 1 |

### PingResult

Lua: `Enum.PingResult`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `FailedGeneric` | 1 |
| `FailedSpamming` | 2 |
| `FailedDisabledByLeader` | 3 |
| `FailedDisabledBySettings` | 4 |
| `FailedOutOfPingArea` | 5 |
| `FailedSquelched` | 6 |
| `FailedUnspecified` | 7 |
| `FailedSilent` | 8 |

### PingSetTargetState

Lua: `Enum.PingSetTargetState`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Ok` | 0 |
| `Failed` | 1 |
| `FailedSilent` | 2 |

### PingSubjectType

Lua: `Enum.PingSubjectType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `Attack` | 0 |
| `Warning` | 1 |
| `Assist` | 2 |
| `OnMyWay` | 3 |
| `AlertThreat` | 4 |
| `AlertNotThreat` | 5 |
| `ActionReady` | 6 |
| `ActionOnCooldown` | 7 |
| `ActionUnavailable` | 8 |
| `ActionNotReady` | 9 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Attack` | 0 |
| `Warning` | 1 |
| `Assist` | 2 |
| `OnMyWay` | 3 |
| `AlertThreat` | 4 |
| `AlertNotThreat` | 5 |

### PingTargetOption

Lua: `Enum.PingTargetOption`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `All` | 0 |
| `Environment` | 1 |
| `Units` | 2 |

### PingTargetType

Lua: `Enum.PingTargetType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Unit` | 0 |
| `Point` | 1 |
| `Action` | 2 |

### PingTypeFlags

Lua: `Enum.PingTypeFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DefaultPing` | 1 |
