# C_RaidLocks

- **Present in:** all flavors
- **Namespace:** `C_RaidLocks` (functions are called as `C_RaidLocks.Name(...)`)
- **Blizzard system name(s):** RaidLocks
- **Source file(s):** `RaidLocksDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetRedirectedDifficultyID](#c_raidlocksgetredirecteddifficultyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEncounterComplete](#c_raidlocksisencountercomplete) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRaidLockExtendFeatureEnabled](#c_raidlocksisraidlockextendfeatureenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRaidLockExtendFeatureSupported](#c_raidlocksisraidlockextendfeaturesupported) | ✓ | ✓ | · | · | · |

### C_RaidLocks.GetRedirectedDifficultyID

**Versions:** all flavors `[FRETM]`

```lua
redirectedDifficultyID = C_RaidLocks.GetRedirectedDifficultyID(mapID, difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `difficultyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `redirectedDifficultyID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_RaidLocks.IsEncounterComplete

**Versions:** all flavors `[FRETM]`

```lua
encounterIsComplete = C_RaidLocks.IsEncounterComplete(mapID, encounterID, difficultyID?)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `encounterID` | `number` |  |
| `difficultyID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `encounterIsComplete` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_RaidLocks.IsRaidLockExtendFeatureEnabled

**Versions:** all flavors `[FRETM]`

```lua
raidLockExtendFeatureEnabled = C_RaidLocks.IsRaidLockExtendFeatureEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `raidLockExtendFeatureEnabled` | `bool` |  |

### C_RaidLocks.IsRaidLockExtendFeatureSupported

**Versions:** Forever, Retail `[FR---]`

```lua
raidLockExtendFeatureSupported = C_RaidLocks.IsRaidLockExtendFeatureSupported()
```

| Return | Type | Notes |
|---|---|---|
| `raidLockExtendFeatureSupported` | `bool` |  |
