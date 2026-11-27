# C_LootJournal

- **Present in:** Retail
- **Namespace:** `C_LootJournal` (functions are called as `C_LootJournal.Name(...)`)
- **Blizzard system name(s):** LootJournal
- **Source file(s):** `LootJournalDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetItemSetItems](#c_lootjournalgetitemsetitems) | ✓ | · | · | · |
| [GetItemSets](#c_lootjournalgetitemsets) | ✓ | · | · | · |

### C_LootJournal.GetItemSetItems

**Versions:** Retail `[R---]`

```lua
items = C_LootJournal.GetItemSetItems(setID)
```

| Argument | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `items` | [`LootJournalItemInfo[]`](#lootjournaliteminfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_LootJournal.GetItemSets

**Versions:** Retail `[R---]`

```lua
itemSets = C_LootJournal.GetItemSets(classID?, specID?)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number?` |  |
| `specID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `itemSets` | [`LootJournalItemSetInfo[]`](#lootjournalitemsetinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [LOOT_JOURNAL_ITEM_UPDATE](#loot_journal_item_update) | ✓ | · | · | · |

### LOOT_JOURNAL_ITEM_UPDATE

**Versions:** Retail `[R---]`

No payload.

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### LootJournalItemInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `icon` | `fileID` |  |
| `invType` | `luaIndex` |  |

### LootJournalItemSetInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `setID` | `number` |  |
| `itemLevel` | `number` |  |
| `name` | `cstring` |  |
