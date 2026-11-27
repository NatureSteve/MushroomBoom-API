# RecruitAFriendShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** RecruitAFriendShared
- **Source file(s):** `RecruitAFriendSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### RafLinkType

Lua: `Enum.RafLinkType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Recruit` | 1 |
| `Friend` | 2 |
| `Both` | 3 |

### RecruitAFriendFailure

Lua: `Enum.RecruitAFriendFailure`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `NotLinked` | 1 |
| `NotNow` | 2 |
| `NoTarget` | 3 |
| `NotInParty` | 4 |
| `SummonLevelMax` | 5 |
| `SummonCooldown` | 6 |
| `InsufExpanLvl` | 7 |
| `Offline` | 8 |
| `MapIncomingTransferNotAllowed` | 9 |
| `NotInClassic` | 10 |

### RecruitAFriendRewardsVersion

Lua: `Enum.RecruitAFriendRewardsVersion`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `InvalidVersion` | 0 |
| `UnusedVersionOne` | 1 |
| `VersionTwo` | 2 |
| `VersionThree` | 3 |
