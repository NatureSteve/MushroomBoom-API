# C_QuestItemUse

- **Present in:** Forever, Retail
- **Namespace:** `C_QuestItemUse` (functions are called as `C_QuestItemUse.Name(...)`)
- **Blizzard system name(s):** QuestItemUse
- **Source file(s):** `QuestItemUseDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanUseQuestItemOnObject](#c_questitemusecanusequestitemonobject) | ✓ | ✓ | · | · | · |

### C_QuestItemUse.CanUseQuestItemOnObject

**Versions:** Forever, Retail `[FR---]`

```lua
canUse = C_QuestItemUse.CanUseQuestItemOnObject(item, unit, checkRange?)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |
| `unit` | `UnitToken` |  |
| `checkRange` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
