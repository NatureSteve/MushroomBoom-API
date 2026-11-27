# C_IslandsQueue

- **Present in:** Retail
- **Namespace:** `C_IslandsQueue` (functions are called as `C_IslandsQueue.Name(...)`)
- **Blizzard system name(s):** IslandsQueue
- **Source file(s):** `IslandsQueueUIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CloseIslandsQueueScreen](#c_islandsqueuecloseislandsqueuescreen) | ✓ | · | · | · |
| [GetIslandDifficultyInfo](#c_islandsqueuegetislanddifficultyinfo) | ✓ | · | · | · |
| [GetIslandsMaxGroupSize](#c_islandsqueuegetislandsmaxgroupsize) | ✓ | · | · | · |
| [GetIslandsWeeklyQuestID](#c_islandsqueuegetislandsweeklyquestid) | ✓ | · | · | · |
| [QueueForIsland](#c_islandsqueuequeueforisland) | ✓ | · | · | · |
| [RequestPreloadRewardData](#c_islandsqueuerequestpreloadrewarddata) | ✓ | · | · | · |

### C_IslandsQueue.CloseIslandsQueueScreen

**Versions:** Retail `[R---]`

```lua
C_IslandsQueue.CloseIslandsQueueScreen()
```

### C_IslandsQueue.GetIslandDifficultyInfo

**Versions:** Retail `[R---]`

```lua
islandDifficultyInfo = C_IslandsQueue.GetIslandDifficultyInfo()
```

| Return | Type | Notes |
|---|---|---|
| `islandDifficultyInfo` | [`IslandsQueueDifficultyInfo[]`](#islandsqueuedifficultyinfo) |  |

### C_IslandsQueue.GetIslandsMaxGroupSize

**Versions:** Retail `[R---]`

```lua
maxGroupSize = C_IslandsQueue.GetIslandsMaxGroupSize()
```

| Return | Type | Notes |
|---|---|---|
| `maxGroupSize` | `number` |  |

### C_IslandsQueue.GetIslandsWeeklyQuestID

**Versions:** Retail `[R---]`

```lua
questID = C_IslandsQueue.GetIslandsWeeklyQuestID()
```

| Return | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |

### C_IslandsQueue.QueueForIsland

**Versions:** Retail `[R---]`

```lua
C_IslandsQueue.QueueForIsland(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_IslandsQueue.RequestPreloadRewardData

**Versions:** Retail `[R---]`

```lua
C_IslandsQueue.RequestPreloadRewardData(questId)
```

| Argument | Type | Notes |
|---|---|---|
| `questId` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ISLANDS_QUEUE_CLOSE](#islands_queue_close) | ✓ | · | · | · |
| [ISLANDS_QUEUE_OPEN](#islands_queue_open) | ✓ | · | · | · |

### ISLANDS_QUEUE_CLOSE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### ISLANDS_QUEUE_OPEN

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### IslandsQueueDifficultyInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `difficultyId` | `number` |  |
| `previewRewardQuestId` | `number` |  |
