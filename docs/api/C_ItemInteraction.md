# C_ItemInteraction

- **Present in:** Forever, Retail
- **Namespace:** `C_ItemInteraction` (functions are called as `C_ItemInteraction.Name(...)`)
- **Blizzard system name(s):** ItemInteractionUI
- **Source file(s):** `ItemInteractionUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearPendingItem](#c_iteminteractionclearpendingitem) | ✓ | ✓ | · | · | · |
| [CloseUI](#c_iteminteractioncloseui) | ✓ | ✓ | · | · | · |
| [GetChargeInfo](#c_iteminteractiongetchargeinfo) | ✓ | ✓ | · | · | · |
| [GetItemConversionCurrencyCost](#c_iteminteractiongetitemconversioncurrencycost) | ✓ | ✓ | · | · | · |
| [GetItemInteractionInfo](#c_iteminteractiongetiteminteractioninfo) | ✓ | ✓ | · | · | · |
| [GetItemInteractionSpellId](#c_iteminteractiongetiteminteractionspellid) | ✓ | ✓ | · | · | · |
| [InitializeFrame](#c_iteminteractioninitializeframe) | ✓ | ✓ | · | · | · |
| [PerformItemInteraction](#c_iteminteractionperformiteminteraction) | ✓ | ✓ | · | · | · |
| [Reset](#c_iteminteractionreset) | ✓ | ✓ | · | · | · |
| [SetPendingItem](#c_iteminteractionsetpendingitem) | ✓ | ✓ | · | · | · |

### C_ItemInteraction.ClearPendingItem

**Versions:** Forever, Retail `[FR---]`

```lua
C_ItemInteraction.ClearPendingItem()
```

### C_ItemInteraction.CloseUI

**Versions:** Forever, Retail `[FR---]`

```lua
C_ItemInteraction.CloseUI()
```

### C_ItemInteraction.GetChargeInfo

**Versions:** Forever, Retail `[FR---]`

```lua
chargeInfo = C_ItemInteraction.GetChargeInfo()
```

| Return | Type | Notes |
|---|---|---|
| `chargeInfo` | [`ItemInteractionChargeInfo`](#iteminteractionchargeinfo) |  |

### C_ItemInteraction.GetItemConversionCurrencyCost

**Versions:** Forever, Retail `[FR---]`

```lua
conversionCost = C_ItemInteraction.GetItemConversionCurrencyCost(item)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `conversionCost` | [`ConversionCurrencyCost`](#conversioncurrencycost) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemInteraction.GetItemInteractionInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_ItemInteraction.GetItemInteractionInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`ItemInteractionFrameInfo?`](#iteminteractionframeinfo) |  |

### C_ItemInteraction.GetItemInteractionSpellId

**Versions:** Forever, Retail `[FR---]`

```lua
spellId = C_ItemInteraction.GetItemInteractionSpellId()
```

| Return | Type | Notes |
|---|---|---|
| `spellId` | `number` |  |

### C_ItemInteraction.InitializeFrame

**Versions:** Forever, Retail `[FR---]`

```lua
C_ItemInteraction.InitializeFrame()
```

### C_ItemInteraction.PerformItemInteraction

**Versions:** Forever, Retail `[FR---]`

```lua
C_ItemInteraction.PerformItemInteraction()
```

Flags: `HasRestrictions`

### C_ItemInteraction.Reset

**Versions:** Forever, Retail `[FR---]`

```lua
C_ItemInteraction.Reset()
```

### C_ItemInteraction.SetPendingItem

**Versions:** Forever, Retail `[FR---]`

```lua
success = C_ItemInteraction.SetPendingItem(item?)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ITEM_INTERACTION_CHARGE_INFO_UPDATED](#item_interaction_charge_info_updated) | ✓ | ✓ | · | · | · |
| [ITEM_INTERACTION_ITEM_SELECTION_UPDATED](#item_interaction_item_selection_updated) | ✓ | ✓ | · | · | · |

### ITEM_INTERACTION_CHARGE_INFO_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### ITEM_INTERACTION_ITEM_SELECTION_UPDATED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)?` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ConversionCurrencyCost

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `amount` | `number` |  |

### ItemInteractionChargeInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `newChargeAmount` | `number` |  |
| `rechargeRate` | `number` |  |
| `timeToNextCharge` | `number` |  |

### ItemInteractionFrameInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |
| `openSoundKitID` | `number` |  |
| `closeSoundKitID` | `number` |  |
| `titleText` | `string` |  |
| `tutorialText` | `string` |  |
| `buttonText` | `string` |  |
| `interactionType` | [`UIItemInteractionType`](ItemConstants.md#uiiteminteractiontype) |  |
| `flags` | [`UIItemInteractionFlags`](ItemConstants.md#uiiteminteractionflags) |  |
| `description` | `string?` |  |
| `buttonTooltip` | `string?` |  |
| `confirmationDescription` | `string?` |  |
| `slotTooltip` | `string?` |  |
| `cost` | `number?` |  |
| `currencyTypeId` | `number?` |  |
| `dropInSlotSoundKitId` | `number?` |  |
