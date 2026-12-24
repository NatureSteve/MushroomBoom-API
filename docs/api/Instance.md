# Instance

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Instance
- **Source file(s):** `InstanceDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanChangePlayerDifficulty](#canchangeplayerdifficulty) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanMapChangeDifficulty](#canmapchangedifficulty) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanShowResetInstances](#canshowresetinstances) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBaseDifficultyID](#getbasedifficultyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDifficultyInfo](#getdifficultyinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDungeonDifficultyID](#getdungeondifficultyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInstanceBootTimeRemaining](#getinstanceboottimeremaining) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInstanceInfo](#getinstanceinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInstanceLockTimeRemaining](#getinstancelocktimeremaining) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInstanceLockTimeRemainingEncounter](#getinstancelocktimeremainingencounter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLegacyRaidDifficultyID](#getlegacyraiddifficultyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRaidDifficultyID](#getraiddifficultyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInInstance](#isininstance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsLegacyDifficulty](#islegacydifficulty) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetInstances](#resetinstances) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDungeonDifficultyID](#setdungeondifficultyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetLegacyRaidDifficultyID](#setlegacyraiddifficultyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRaidDifficultyID](#setraiddifficultyid) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CanChangePlayerDifficulty

**Versions:** all flavors `[FRETM]`

```lua
canChange, notOnCooldown = CanChangePlayerDifficulty()
```

| Return | Type | Notes |
|---|---|---|
| `canChange` | `bool` |  |
| `notOnCooldown` | `bool` |  |

Flags: `MayReturnNothing`

### CanMapChangeDifficulty

**Versions:** all flavors `[FRETM]`

```lua
canChange = CanMapChangeDifficulty(mapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `canChange` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### CanShowResetInstances

**Versions:** all flavors `[FRETM]`

```lua
result = CanShowResetInstances()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetBaseDifficultyID

**Versions:** all flavors `[FRETM]`

```lua
baseDifficultyID = GetBaseDifficultyID(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `baseDifficultyID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetDifficultyInfo

**Versions:** all flavors `[FRETM]`

```lua
name, instanceType, isHeroic, isChallengeMode, displayHeroic, displayMythic, toggleDifficultyID, isLFR, minPlayers, maxPlayers, isUserSelectable = GetDifficultyInfo(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `instanceType` | `cstring` |  |
| `isHeroic` | `bool` |  |
| `isChallengeMode` | `bool` |  |
| `displayHeroic` | `bool` |  |
| `displayMythic` | `bool` |  |
| `toggleDifficultyID` | `number?` |  |
| `isLFR` | `bool` |  |
| `minPlayers` | `number?` |  |
| `maxPlayers` | `number?` |  |
| `isUserSelectable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetDungeonDifficultyID

**Versions:** all flavors `[FRETM]`

```lua
result = GetDungeonDifficultyID()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetInstanceBootTimeRemaining

**Versions:** all flavors `[FRETM]`

```lua
result = GetInstanceBootTimeRemaining()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetInstanceInfo

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Era, TBC, MoP:**

```lua
name, instanceType, difficultyID, difficultyName, maxPlayers, dynamicDifficulty, isDynamic, instanceID, instanceGroupSize, lfgDungeonID, hasWorldTier = GetInstanceInfo()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `instanceType` | `cstring` |  |
| `difficultyID` | `number` |  |
| `difficultyName` | `cstring` |  |
| `maxPlayers` | `number` |  |
| `dynamicDifficulty` | `number` |  |
| `isDynamic` | `bool?` |  |
| `instanceID` | `number` |  |
| `instanceGroupSize` | `number` |  |
| `lfgDungeonID` | `number?` |  |
| `hasWorldTier` | `bool` | default `False` |

**Signature in Retail:**

```lua
name, instanceType, difficultyID, difficultyName, maxPlayers, dynamicDifficulty, isDynamic, instanceID, instanceGroupSize, lfgDungeonID, hasWorldTier, instanceServerID = GetInstanceInfo()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `instanceType` | `cstring` |  |
| `difficultyID` | `number` |  |
| `difficultyName` | `cstring` |  |
| `maxPlayers` | `number` |  |
| `dynamicDifficulty` | `number` |  |
| `isDynamic` | `bool?` |  |
| `instanceID` | `number` |  |
| `instanceGroupSize` | `number` |  |
| `lfgDungeonID` | `number?` |  |
| `hasWorldTier` | `bool` | default `False` |
| `instanceServerID` | `number?` |  |

### GetInstanceLockTimeRemaining

**Versions:** all flavors `[FRETM]`

```lua
timeLeft, extending, encountersTotal, encountersCompleted = GetInstanceLockTimeRemaining()
```

| Return | Type | Notes |
|---|---|---|
| `timeLeft` | `number` |  |
| `extending` | `bool` |  |
| `encountersTotal` | `number` |  |
| `encountersCompleted` | `number` |  |

### GetInstanceLockTimeRemainingEncounter

**Versions:** all flavors `[FRETM]`

```lua
encounterName, texture, isKilled, ineligible = GetInstanceLockTimeRemainingEncounter(encounterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `encounterIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `encounterName` | `cstring` |  |
| `texture` | `cstring` |  |
| `isKilled` | `bool` |  |
| `ineligible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetLegacyRaidDifficultyID

**Versions:** all flavors `[FRETM]`

```lua
result = GetLegacyRaidDifficultyID()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

### GetRaidDifficultyID

**Versions:** all flavors `[FRETM]`

```lua
result = GetRaidDifficultyID()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

### IsInInstance

**Versions:** all flavors `[FRETM]`

```lua
isInInstance, instanceType = IsInInstance()
```

| Return | Type | Notes |
|---|---|---|
| `isInInstance` | `bool` |  |
| `instanceType` | `cstring` |  |

### IsLegacyDifficulty

**Versions:** all flavors `[FRETM]`

```lua
result = IsLegacyDifficulty(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ResetInstances

**Versions:** all flavors `[FRETM]`

```lua
ResetInstances()
```

### SetDungeonDifficultyID

**Versions:** all flavors `[FRETM]`

```lua
SetDungeonDifficultyID(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetLegacyRaidDifficultyID

**Versions:** all flavors `[FRETM]`

```lua
SetLegacyRaidDifficultyID(difficultyID, force)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |
| `force` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRaidDifficultyID

**Versions:** all flavors `[FRETM]`

```lua
SetRaidDifficultyID(difficultyID, force)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |
| `force` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### DifficultyInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `instanceType` | `cstring` |  |
| `isHeroic` | `bool` |  |
| `isChallengeMode` | `bool` |  |
| `displayHeroic` | `bool` |  |
| `displayMythic` | `bool` |  |
| `toggleDifficultyID` | `number?` |  |
| `isLFR` | `bool` |  |
| `minPlayers` | `number?` |  |
| `maxPlayers` | `number?` |  |
| `isUserSelectable` | `bool` |  |

### DungeonEncounterInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `encounterName` | `cstring` |  |
| `texture` | `cstring` |  |
| `isKilled` | `bool` |  |
| `ineligible` | `bool` |  |

### InstanceInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `instanceType` | `cstring` |  |
| `difficultyID` | `number` |  |
| `difficultyName` | `cstring` |  |
| `maxPlayers` | `number` |  |
| `dynamicDifficulty` | `number` |  |
| `isDynamic` | `bool?` |  |
| `instanceID` | `number` |  |
| `instanceGroupSize` | `number` |  |
| `lfgDungeonID` | `number?` |  |
| `hasWorldTier` | `bool` | default `False` |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `instanceType` | `cstring` |  |
| `difficultyID` | `number` |  |
| `difficultyName` | `cstring` |  |
| `maxPlayers` | `number` |  |
| `dynamicDifficulty` | `number` |  |
| `isDynamic` | `bool?` |  |
| `instanceID` | `number` |  |
| `instanceGroupSize` | `number` |  |
| `lfgDungeonID` | `number?` |  |
| `hasWorldTier` | `bool` | default `False` |
| `instanceServerID` | `number?` |  |
