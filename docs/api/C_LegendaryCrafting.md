# C_LegendaryCrafting

- **Present in:** Retail
- **Namespace:** `C_LegendaryCrafting` (functions are called as `C_LegendaryCrafting.Name(...)`)
- **Blizzard system name(s):** LegendaryCrafting
- **Source file(s):** `LegendaryCraftingDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CloseRuneforgeInteraction](#c_legendarycraftingcloseruneforgeinteraction) | ✓ | · | · | · |
| [CraftRuneforgeLegendary](#c_legendarycraftingcraftruneforgelegendary) | ✓ | · | · | · |
| [GetRuneforgeItemPreviewInfo](#c_legendarycraftinggetruneforgeitempreviewinfo) | ✓ | · | · | · |
| [GetRuneforgeLegendaryComponentInfo](#c_legendarycraftinggetruneforgelegendarycomponentinfo) | ✓ | · | · | · |
| [GetRuneforgeLegendaryCost](#c_legendarycraftinggetruneforgelegendarycost) | ✓ | · | · | · |
| [GetRuneforgeLegendaryCraftSpellID](#c_legendarycraftinggetruneforgelegendarycraftspellid) | ✓ | · | · | · |
| [GetRuneforgeLegendaryCurrencies](#c_legendarycraftinggetruneforgelegendarycurrencies) | ✓ | · | · | · |
| [GetRuneforgeLegendaryUpgradeCost](#c_legendarycraftinggetruneforgelegendaryupgradecost) | ✓ | · | · | · |
| [GetRuneforgeModifierInfo](#c_legendarycraftinggetruneforgemodifierinfo) | ✓ | · | · | · |
| [GetRuneforgeModifiers](#c_legendarycraftinggetruneforgemodifiers) | ✓ | · | · | · |
| [GetRuneforgePowerInfo](#c_legendarycraftinggetruneforgepowerinfo) | ✓ | · | · | · |
| [GetRuneforgePowerSlots](#c_legendarycraftinggetruneforgepowerslots) | ✓ | · | · | · |
| [GetRuneforgePowers](#c_legendarycraftinggetruneforgepowers) | ✓ | · | · | · |
| [GetRuneforgePowersByClassSpecAndCovenant](#c_legendarycraftinggetruneforgepowersbyclassspecandcovenant) | ✓ | · | · | · |
| [IsRuneforgeLegendary](#c_legendarycraftingisruneforgelegendary) | ✓ | · | · | · |
| [IsRuneforgeLegendaryMaxLevel](#c_legendarycraftingisruneforgelegendarymaxlevel) | ✓ | · | · | · |
| [IsUpgradeItemValidForRuneforgeLegendary](#c_legendarycraftingisupgradeitemvalidforruneforgelegendary) | ✓ | · | · | · |
| [IsValidRuneforgeBaseItem](#c_legendarycraftingisvalidruneforgebaseitem) | ✓ | · | · | · |
| [MakeRuneforgeCraftDescription](#c_legendarycraftingmakeruneforgecraftdescription) | ✓ | · | · | · |
| [UpgradeRuneforgeLegendary](#c_legendarycraftingupgraderuneforgelegendary) | ✓ | · | · | · |

### C_LegendaryCrafting.CloseRuneforgeInteraction

**Versions:** Retail `[R---]`

```lua
C_LegendaryCrafting.CloseRuneforgeInteraction()
```

### C_LegendaryCrafting.CraftRuneforgeLegendary

**Versions:** Retail `[R---]`

```lua
C_LegendaryCrafting.CraftRuneforgeLegendary(description)
```

| Argument | Type | Notes |
|---|---|---|
| `description` | [`RuneforgeLegendaryCraftDescription`](LegendaryCraftingTypes.md#runeforgelegendarycraftdescription) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgeItemPreviewInfo

**Versions:** Retail `[R---]`

```lua
info = C_LegendaryCrafting.GetRuneforgeItemPreviewInfo(baseItem, runeforgePowerID?, modifiers?)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation (ItemLocationMixin)` |  |
| `runeforgePowerID` | `number?` |  |
| `modifiers` | `number[]?` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`RuneforgeItemPreviewInfo?`](LegendaryCraftingTypes.md#runeforgeitempreviewinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgeLegendaryComponentInfo

**Versions:** Retail `[R---]`

```lua
componentInfo = C_LegendaryCrafting.GetRuneforgeLegendaryComponentInfo(runeforgeLegendary)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgeLegendary` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `componentInfo` | [`RuneforgeLegendaryComponentInfo`](LegendaryCraftingTypes.md#runeforgelegendarycomponentinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgeLegendaryCost

**Versions:** Retail `[R---]`

```lua
cost = C_LegendaryCrafting.GetRuneforgeLegendaryCost(baseItem)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `cost` | [`CurrencyCost[]`](LegendaryCraftingTypes.md#currencycost) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgeLegendaryCraftSpellID

**Versions:** Retail `[R---]`

```lua
spellID = C_LegendaryCrafting.GetRuneforgeLegendaryCraftSpellID()
```

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

### C_LegendaryCrafting.GetRuneforgeLegendaryCurrencies

**Versions:** Retail `[R---]`

```lua
currencies = C_LegendaryCrafting.GetRuneforgeLegendaryCurrencies()
```

| Return | Type | Notes |
|---|---|---|
| `currencies` | `number[]` |  |

### C_LegendaryCrafting.GetRuneforgeLegendaryUpgradeCost

**Versions:** Retail `[R---]`

```lua
cost = C_LegendaryCrafting.GetRuneforgeLegendaryUpgradeCost(runeforgeLegendary, upgradeItem)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgeLegendary` | `ItemLocation (ItemLocationMixin)` |  |
| `upgradeItem` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `cost` | [`CurrencyCost[]`](LegendaryCraftingTypes.md#currencycost) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgeModifierInfo

**Versions:** Retail `[R---]`

```lua
name, description = C_LegendaryCrafting.GetRuneforgeModifierInfo(baseItem, powerID?, addedModifierIndex, modifiers)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation (ItemLocationMixin)` |  |
| `powerID` | `number?` |  |
| `addedModifierIndex` | `luaIndex` |  |
| `modifiers` | `number[]` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgeModifiers

**Versions:** Retail `[R---]`

```lua
modifiedReagentItemIDs = C_LegendaryCrafting.GetRuneforgeModifiers()
```

| Return | Type | Notes |
|---|---|---|
| `modifiedReagentItemIDs` | `number[]` |  |

### C_LegendaryCrafting.GetRuneforgePowerInfo

**Versions:** Retail `[R---]`

```lua
power = C_LegendaryCrafting.GetRuneforgePowerInfo(runeforgePowerID)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgePowerID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `power` | [`RuneforgePower`](LegendaryCraftingTypes.md#runeforgepower) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgePowerSlots

**Versions:** Retail `[R---]`

```lua
slotNames = C_LegendaryCrafting.GetRuneforgePowerSlots(runeforgePowerID)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgePowerID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `slotNames` | `cstring[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgePowers

**Versions:** Retail `[R---]`

```lua
primaryRuneforgePowerIDs, otherRuneforgePowerIDs = C_LegendaryCrafting.GetRuneforgePowers(baseItem?, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation (ItemLocationMixin)?` |  |
| `filter` | [`RuneforgePowerFilter?`](LegendaryCraftingTypes.md#runeforgepowerfilter) |  |

| Return | Type | Notes |
|---|---|---|
| `primaryRuneforgePowerIDs` | `number[]` |  |
| `otherRuneforgePowerIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgePowersByClassSpecAndCovenant

**Versions:** Retail `[R---]`

```lua
runeforgePowerIDs = C_LegendaryCrafting.GetRuneforgePowersByClassSpecAndCovenant(classID?, specID?, covenantID?, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number?` |  |
| `specID` | `number?` |  |
| `covenantID` | `number?` |  |
| `filter` | [`RuneforgePowerFilter?`](LegendaryCraftingTypes.md#runeforgepowerfilter) |  |

| Return | Type | Notes |
|---|---|---|
| `runeforgePowerIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.IsRuneforgeLegendary

**Versions:** Retail `[R---]`

```lua
isRuneforgeLegendary = C_LegendaryCrafting.IsRuneforgeLegendary(item)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isRuneforgeLegendary` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.IsRuneforgeLegendaryMaxLevel

**Versions:** Retail `[R---]`

```lua
isMaxLevel = C_LegendaryCrafting.IsRuneforgeLegendaryMaxLevel(runeforgeLegendary)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgeLegendary` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isMaxLevel` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.IsUpgradeItemValidForRuneforgeLegendary

**Versions:** Retail `[R---]`

```lua
isValid = C_LegendaryCrafting.IsUpgradeItemValidForRuneforgeLegendary(runeforgeLegendary, upgradeItem)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgeLegendary` | `ItemLocation (ItemLocationMixin)` |  |
| `upgradeItem` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.IsValidRuneforgeBaseItem

**Versions:** Retail `[R---]`

```lua
isValid = C_LegendaryCrafting.IsValidRuneforgeBaseItem(baseItem)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.MakeRuneforgeCraftDescription

**Versions:** Retail `[R---]`

```lua
description = C_LegendaryCrafting.MakeRuneforgeCraftDescription(baseItem, runeforgePowerID, modifiers)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation (ItemLocationMixin)` |  |
| `runeforgePowerID` | `number` |  |
| `modifiers` | `number[]` |  |

| Return | Type | Notes |
|---|---|---|
| `description` | [`RuneforgeLegendaryCraftDescription`](LegendaryCraftingTypes.md#runeforgelegendarycraftdescription) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.UpgradeRuneforgeLegendary

**Versions:** Retail `[R---]`

```lua
C_LegendaryCrafting.UpgradeRuneforgeLegendary(runeforgeLegendary, upgradeItem)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgeLegendary` | `ItemLocation (ItemLocationMixin)` |  |
| `upgradeItem` | `ItemLocation (ItemLocationMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [NEW_RUNEFORGE_POWER_ADDED](#new_runeforge_power_added) | ✓ | · | · | · |
| [RUNEFORGE_LEGENDARY_CRAFTING_CLOSED](#runeforge_legendary_crafting_closed) | ✓ | · | · | · |
| [RUNEFORGE_LEGENDARY_CRAFTING_OPENED](#runeforge_legendary_crafting_opened) | ✓ | · | · | · |
| [RUNEFORGE_POWER_INFO_UPDATED](#runeforge_power_info_updated) | ✓ | · | · | · |

### NEW_RUNEFORGE_POWER_ADDED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

Flags: `SynchronousEvent`

### RUNEFORGE_LEGENDARY_CRAFTING_CLOSED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### RUNEFORGE_LEGENDARY_CRAFTING_OPENED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `isUpgrade` | `bool` |  |

Flags: `SynchronousEvent`

### RUNEFORGE_POWER_INFO_UPDATED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

Flags: `SynchronousEvent`
