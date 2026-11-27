# C_ScrappingMachineUI

- **Present in:** Retail
- **Namespace:** `C_ScrappingMachineUI` (functions are called as `C_ScrappingMachineUI.Name(...)`)
- **Blizzard system name(s):** ScrappingMachineUI
- **Source file(s):** `ScrappingMachineUIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CloseScrappingMachine](#c_scrappingmachineuiclosescrappingmachine) | ✓ | · | · | · |
| [DropPendingScrapItemFromCursor](#c_scrappingmachineuidroppendingscrapitemfromcursor) | ✓ | · | · | · |
| [GetCurrentPendingScrapItemLocationByIndex](#c_scrappingmachineuigetcurrentpendingscrapitemlocationbyindex) | ✓ | · | · | · |
| [GetScrapSpellID](#c_scrappingmachineuigetscrapspellid) | ✓ | · | · | · |
| [GetScrappingMachineName](#c_scrappingmachineuigetscrappingmachinename) | ✓ | · | · | · |
| [HasScrappableItems](#c_scrappingmachineuihasscrappableitems) | ✓ | · | · | · |
| [RemoveAllScrapItems](#c_scrappingmachineuiremoveallscrapitems) | ✓ | · | · | · |
| [RemoveCurrentScrappingItem](#c_scrappingmachineuiremovecurrentscrappingitem) | ✓ | · | · | · |
| [RemoveItemToScrap](#c_scrappingmachineuiremoveitemtoscrap) | ✓ | · | · | · |
| [ScrapItems](#c_scrappingmachineuiscrapitems) | ✓ | · | · | · |
| [ValidateScrappingList](#c_scrappingmachineuivalidatescrappinglist) | ✓ | · | · | · |

### C_ScrappingMachineUI.CloseScrappingMachine

**Versions:** Retail `[R---]`

```lua
C_ScrappingMachineUI.CloseScrappingMachine()
```

### C_ScrappingMachineUI.DropPendingScrapItemFromCursor

**Versions:** Retail `[R---]`

```lua
C_ScrappingMachineUI.DropPendingScrapItemFromCursor(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ScrappingMachineUI.GetCurrentPendingScrapItemLocationByIndex

**Versions:** Retail `[R---]`

```lua
itemLoc = C_ScrappingMachineUI.GetCurrentPendingScrapItemLocationByIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ScrappingMachineUI.GetScrapSpellID

**Versions:** Retail `[R---]`

```lua
spellID = C_ScrappingMachineUI.GetScrapSpellID()
```

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

### C_ScrappingMachineUI.GetScrappingMachineName

**Versions:** Retail `[R---]`

```lua
name = C_ScrappingMachineUI.GetScrappingMachineName()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `MayReturnNothing`

### C_ScrappingMachineUI.HasScrappableItems

**Versions:** Retail `[R---]`

```lua
hasScrappableItems = C_ScrappingMachineUI.HasScrappableItems()
```

| Return | Type | Notes |
|---|---|---|
| `hasScrappableItems` | `bool` |  |

### C_ScrappingMachineUI.RemoveAllScrapItems

**Versions:** Retail `[R---]`

```lua
C_ScrappingMachineUI.RemoveAllScrapItems()
```

### C_ScrappingMachineUI.RemoveCurrentScrappingItem

**Versions:** Retail `[R---]`

```lua
C_ScrappingMachineUI.RemoveCurrentScrappingItem()
```

### C_ScrappingMachineUI.RemoveItemToScrap

**Versions:** Retail `[R---]`

```lua
C_ScrappingMachineUI.RemoveItemToScrap(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ScrappingMachineUI.ScrapItems

**Versions:** Retail `[R---]`

```lua
C_ScrappingMachineUI.ScrapItems()
```

### C_ScrappingMachineUI.ValidateScrappingList

**Versions:** Retail `[R---]`

```lua
C_ScrappingMachineUI.ValidateScrappingList()
```

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [SCRAPPING_MACHINE_ITEM_ADDED](#scrapping_machine_item_added) | ✓ | · | · | · |
| [SCRAPPING_MACHINE_ITEM_REMOVED](#scrapping_machine_item_removed) | ✓ | · | · | · |
| [SCRAPPING_MACHINE_PENDING_ITEM_CHANGED](#scrapping_machine_pending_item_changed) | ✓ | · | · | · |
| [SCRAPPING_MACHINE_SCRAPPING_FINISHED](#scrapping_machine_scrapping_finished) | ✓ | · | · | · |

### SCRAPPING_MACHINE_ITEM_ADDED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SynchronousEvent`

### SCRAPPING_MACHINE_ITEM_REMOVED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SynchronousEvent`

### SCRAPPING_MACHINE_PENDING_ITEM_CHANGED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### SCRAPPING_MACHINE_SCRAPPING_FINISHED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`
