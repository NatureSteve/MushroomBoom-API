# C_QuestHub

- **Present in:** Retail
- **Namespace:** `C_QuestHub` (functions are called as `C_QuestHub.Name(...)`)
- **Blizzard system name(s):** QuestHubUI
- **Source file(s):** `QuestHubInfoDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [IsAreaPOICurrentlyRelatedToHub](#c_questhubisareapoicurrentlyrelatedtohub) | ✓ | · | · | · |
| [IsQuestCurrentlyRelatedToHub](#c_questhubisquestcurrentlyrelatedtohub) | ✓ | · | · | · |

### C_QuestHub.IsAreaPOICurrentlyRelatedToHub

**Versions:** Retail `[R---]`

```lua
isRelated = C_QuestHub.IsAreaPOICurrentlyRelatedToHub(areaPoiID, hubAreaPoiID)
```

| Argument | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `hubAreaPoiID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isRelated` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestHub.IsQuestCurrentlyRelatedToHub

**Versions:** Retail `[R---]`

```lua
isRelated = C_QuestHub.IsQuestCurrentlyRelatedToHub(questID, hubAreaPoiID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `hubAreaPoiID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isRelated` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
