# C_StorePublic

- **Present in:** all flavors
- **Namespace:** `C_StorePublic` (functions are called as `C_StorePublic.Name(...)`)
- **Blizzard system name(s):** StorePublic
- **Source file(s):** `StorePublicUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [DoesGroupHavePurchaseableProducts](#c_storepublicdoesgrouphavepurchaseableproducts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventStoreUISetShown](#c_storepubliceventstoreuisetshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasPurchaseableProducts](#c_storepublichaspurchaseableproducts) | · | · | ✓ | ✓ | ✓ |
| [IsEnabled](#c_storepublicisenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRewardsShopEnabled](#c_storepublicisrewardsshopenabled) | · | ✓ | · | · | · |
| [IsRewardsShopOverrideEnabled](#c_storepublicisrewardsshopoverrideenabled) | · | ✓ | · | · | · |

### C_StorePublic.DoesGroupHavePurchaseableProducts

**Versions:** all flavors `[FRETM]`

```lua
hasPurchaseableProducts = C_StorePublic.DoesGroupHavePurchaseableProducts(groupID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasPurchaseableProducts` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StorePublic.EventStoreUISetShown

**Versions:** all flavors `[FRETM]`

```lua
C_StorePublic.EventStoreUISetShown(newShown, contextKey?)
```

| Argument | Type | Notes |
|---|---|---|
| `newShown` | `bool` |  |
| `contextKey` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StorePublic.HasPurchaseableProducts

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
hasPurchaseableProducts = C_StorePublic.HasPurchaseableProducts()
```

| Return | Type | Notes |
|---|---|---|
| `hasPurchaseableProducts` | `bool` |  |

### C_StorePublic.IsEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_StorePublic.IsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_StorePublic.IsRewardsShopEnabled

**Versions:** Retail `[-R---]`

```lua
enabled = C_StorePublic.IsRewardsShopEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_StorePublic.IsRewardsShopOverrideEnabled

**Versions:** Retail `[-R---]`

```lua
enabled = C_StorePublic.IsRewardsShopOverrideEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |
