# PetBattleConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PetBattleConstants
- **Source file(s):** `PetBattleConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### PetBattleConsts

*Constants* · **Versions:** Forever, Retail `[FR---]`

| Name | Type | Value |
|---|---|---|
| `SUMMON_RANDOM_FAVORITE_BATTLEPET_SPELL_ID` | `number` | `243819` |

### PetBattleQueueStatus

Lua: `Enum.PetBattleQueueStatus`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Queued` | 1 |
| `QueuedUpdate` | 2 |
| `AlreadyQueued` | 3 |
| `JoinFailed` | 4 |
| `JoinFailedSlots` | 5 |
| `JoinFailedJournalLock` | 6 |
| `JoinFailedNeutral` | 7 |
| `MatchAccepted` | 8 |
| `MatchDeclined` | 9 |
| `MatchOpponentDeclined` | 10 |
| `ProposalTimedOut` | 11 |
| `Removed` | 12 |
| `RequeuedAfterInternalError` | 13 |
| `RequeuedAfterOpponentRemoved` | 14 |
| `Matchmaking` | 15 |
| `LostConnection` | 16 |
| `Shutdown` | 17 |
| `Suspended` | 18 |
| `Unsuspended` | 19 |
| `InBattle` | 20 |
| `NoBattlingHere` | 21 |

### PetbattleSlot

Lua: `Enum.PetbattleSlot`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Slot_0` | 0 |
| `Slot_1` | 1 |
| `Slot_2` | 2 |

### PetbattleState

Lua: `Enum.PetbattleState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Created` | 0 |
| `WaitingPreBattle` | 1 |
| `RoundInProgress` | 2 |
| `WaitingForFrontPets` | 3 |
| `CreatedFailed` | 4 |
| `FinalRound` | 5 |
| `Finished` | 6 |
