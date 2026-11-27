# RolodexConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** RolodexConstants
- **Source file(s):** `RolodexConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### RolodexContactMigrationResult

Lua: `Enum.RolodexContactMigrationResult`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `ContactAdded` | 0 |
| `ContactUpdated` | 1 |

### RolodexContextLevelType

Lua: `Enum.RolodexContextLevelType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Difficulty` | 1 |
| `KeystoneLevel` | 2 |
| `DelveTier` | 3 |

### RolodexDbFlags

Lua: `Enum.RolodexDbFlags`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `PromotedFromContact` | 1 |

### RolodexType

Lua: `Enum.RolodexType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `None` | 0 |
| `PartyMember` | 1 |
| `RaidMember` | 2 |
| `Trade` | 3 |
| `Whisper` | 4 |
| `PublicOrderFilledByOther` | 5 |
| `PublicOrderFilledByYou` | 6 |
| `PersonalOrderFilledByOther` | 7 |
| `PersonalOrderFilledByYou` | 8 |
| `GuildOrderFilledByOther` | 9 |
| `GuildOrderFilledByYou` | 10 |
| `CreatureKill` | 11 |
| `CompleteDungeon` | 12 |
| `KillRaidBoss` | 13 |
| `KillLfrBoss` | 14 |
| `CompleteDelve` | 15 |
| `CompleteArena` | 16 |
| `CompleteBg` | 17 |
| `Duel` | 18 |
| `PetBattle` | 19 |
| `PvPKill` | 20 |
| `LegacyFriend` | 23 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `None` | 0 |
| `PartyMember` | 1 |
| `RaidMember` | 2 |
| `Trade` | 3 |
| `Whisper` | 4 |
| `PublicOrderFilledByOther` | 5 |
| `PublicOrderFilledByYou` | 6 |
| `PersonalOrderFilledByOther` | 7 |
| `PersonalOrderFilledByYou` | 8 |
| `GuildOrderFilledByOther` | 9 |
| `GuildOrderFilledByYou` | 10 |
| `CreatureKill` | 11 |
| `CompleteDungeon` | 12 |
| `KillRaidBoss` | 13 |
| `KillLfrBoss` | 14 |
| `CompleteDelve` | 15 |
| `CompleteArena` | 16 |
| `CompleteBg` | 17 |
| `Duel` | 18 |
| `PetBattle` | 19 |
| `PvPKill` | 20 |

### RolodexTypeFlags

Lua: `Enum.RolodexTypeFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `HiddenFromHistory` | 1 |
