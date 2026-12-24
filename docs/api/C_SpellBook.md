# C_SpellBook

- **Present in:** all flavors
- **Namespace:** `C_SpellBook` (functions are called as `C_SpellBook.Name(...)`)
- **Blizzard system name(s):** SpellBook
- **Source file(s):** `SpellBookDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AbortSpellIntro](#c_spellbookabortspellintro) | ✓ | ✓ | · | · | · |
| [CastSpellBookItem](#c_spellbookcastspellbookitem) | ✓ | ✓ | · | · | · |
| [ContainsAnyDisenchantSpell](#c_spellbookcontainsanydisenchantspell) | ✓ | ✓ | · | · | · |
| [FindBaseSpellByID](#c_spellbookfindbasespellbyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FindFlyoutSlotBySpellID](#c_spellbookfindflyoutslotbyspellid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FindSpellBookSlotForSpell](#c_spellbookfindspellbookslotforspell) | ✓ | ✓ | · | · | · |
| [FindSpellOverrideByID](#c_spellbookfindspelloverridebyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClassSkillLineInfo](#c_spellbookgetclassskilllineinfo) | ✓ | ✓ | · | · | · |
| [GetCurrentLevelSpells](#c_spellbookgetcurrentlevelspells) | ✓ | ✓ | · | · | · |
| [GetNumSpellBookSkillLines](#c_spellbookgetnumspellbookskilllines) | ✓ | ✓ | · | · | · |
| [GetSkillLineIndexByID](#c_spellbookgetskilllineindexbyid) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemAutoCast](#c_spellbookgetspellbookitemautocast) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemCastCount](#c_spellbookgetspellbookitemcastcount) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemChargeDuration](#c_spellbookgetspellbookitemchargeduration) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemCharges](#c_spellbookgetspellbookitemcharges) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemCooldown](#c_spellbookgetspellbookitemcooldown) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemCooldownDuration](#c_spellbookgetspellbookitemcooldownduration) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemDescription](#c_spellbookgetspellbookitemdescription) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemInfo](#c_spellbookgetspellbookiteminfo) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemLevelLearned](#c_spellbookgetspellbookitemlevellearned) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemLink](#c_spellbookgetspellbookitemlink) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemLossOfControlCooldownDuration](#c_spellbookgetspellbookitemlossofcontrolcooldownduration) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemLossOfControlCooldownInfo](#c_spellbookgetspellbookitemlossofcontrolcooldowninfo) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemName](#c_spellbookgetspellbookitemname) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemPowerCost](#c_spellbookgetspellbookitempowercost) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemSkillLineIndex](#c_spellbookgetspellbookitemskilllineindex) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemTexture](#c_spellbookgetspellbookitemtexture) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemTradeSkillLink](#c_spellbookgetspellbookitemtradeskilllink) | ✓ | ✓ | · | · | · |
| [GetSpellBookItemType](#c_spellbookgetspellbookitemtype) | ✓ | ✓ | · | · | · |
| [GetSpellBookSkillLineInfo](#c_spellbookgetspellbookskilllineinfo) | ✓ | ✓ | · | · | · |
| [HasPetSpells](#c_spellbookhaspetspells) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAutoAttackSpellBookItem](#c_spellbookisautoattackspellbookitem) | ✓ | ✓ | · | · | · |
| [IsClassTalentSpellBookItem](#c_spellbookisclasstalentspellbookitem) | ✓ | ✓ | · | · | · |
| [IsPvPTalentSpellBookItem](#c_spellbookispvptalentspellbookitem) | ✓ | ✓ | · | · | · |
| [IsRangedAutoAttackSpellBookItem](#c_spellbookisrangedautoattackspellbookitem) | ✓ | ✓ | · | · | · |
| [IsSpellBookItemHarmful](#c_spellbookisspellbookitemharmful) | ✓ | ✓ | · | · | · |
| [IsSpellBookItemHelpful](#c_spellbookisspellbookitemhelpful) | ✓ | ✓ | · | · | · |
| [IsSpellBookItemInRange](#c_spellbookisspellbookiteminrange) | ✓ | ✓ | · | · | · |
| [IsSpellBookItemLooseFlyoutMember](#c_spellbookisspellbookitemlooseflyoutmember) | ✓ | ✓ | · | · | · |
| [IsSpellBookItemLowRank](#c_spellbookisspellbookitemlowrank) | ✓ | ✓ | · | · | · |
| [IsSpellBookItemOffSpec](#c_spellbookisspellbookitemoffspec) | ✓ | ✓ | · | · | · |
| [IsSpellBookItemPassive](#c_spellbookisspellbookitempassive) | ✓ | ✓ | · | · | · |
| [IsSpellBookItemUsable](#c_spellbookisspellbookitemusable) | ✓ | ✓ | · | · | · |
| [IsSpellInSpellBook](#c_spellbookisspellinspellbook) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpellKnown](#c_spellbookisspellknown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpellKnownOrInSpellBook](#c_spellbookisspellknownorinspellbook) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PickupSpellBookItem](#c_spellbookpickupspellbookitem) | ✓ | ✓ | · | · | · |
| [SetBarSlotFromIntro](#c_spellbooksetbarslotfromintro) | ✓ | ✓ | · | · | · |
| [SetSpellBookItemAutoCastEnabled](#c_spellbooksetspellbookitemautocastenabled) | ✓ | ✓ | · | · | · |
| [SpellBookItemHasRange](#c_spellbookspellbookitemhasrange) | ✓ | ✓ | · | · | · |
| [ToggleSpellBookItemAutoCast](#c_spellbooktogglespellbookitemautocast) | ✓ | ✓ | · | · | · |

### C_SpellBook.AbortSpellIntro

**Versions:** Forever, Retail `[FR---]`

```lua
C_SpellBook.AbortSpellIntro(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.CastSpellBookItem

**Versions:** Forever, Retail `[FR---]`

```lua
C_SpellBook.CastSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank, targetSelf)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |
| `targetSelf` | `bool` | default `False`; If true, spell will target the current player; Otherwise, targets the player's current target |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.ContainsAnyDisenchantSpell

**Versions:** Forever, Retail `[FR---]`

```lua
contains = C_SpellBook.ContainsAnyDisenchantSpell()
```

> Returns true if player knows any Disenchant spells

| Return | Type | Notes |
|---|---|---|
| `contains` | `bool` |  |

### C_SpellBook.FindBaseSpellByID

**Versions:** all flavors `[FRETM]`

```lua
baseSpellID = C_SpellBook.FindBaseSpellByID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `baseSpellID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.FindFlyoutSlotBySpellID

**Versions:** all flavors `[FRETM]`

```lua
flyoutSlot = C_SpellBook.FindFlyoutSlotBySpellID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `flyoutSlot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.FindSpellBookSlotForSpell

**Versions:** Forever, Retail `[FR---]`

```lua
spellBookItemSlotIndex, spellBookItemSpellBank = C_SpellBook.FindSpellBookSlotForSpell(spellIdentifier, includeHidden, includeFlyouts, includeFutureSpells, includeOffSpec)
```

> If found, returns the first slot position of a SpellBookItem matching the specified spell and criteria

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `includeHidden` | `bool` | default `False`; If true, search includes SpellBookItems that are hidden from the SpellBook UI (ex: spells that have been replaced, are also in a Flyout, etc) |
| `includeFlyouts` | `bool` | default `True`; If true, search includes Flyout SpellBookItems containing the specified spell |
| `includeFutureSpells` | `bool` | default `False`; If true, search includes SpellBookItems for spells that have not yet been learned |
| `includeOffSpec` | `bool` | default `False`; If true, search includes SpellBookItems belonging to non-active specializations; If spell is in active and inactive spec, the active spec slot will always be returned |

| Return | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.FindSpellOverrideByID

**Versions:** all flavors `[FRETM]`

```lua
overrideSpellID = C_SpellBook.FindSpellOverrideByID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `overrideSpellID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetClassSkillLineInfo

**Versions:** Forever, Retail `[FR---]`

```lua
skillLineInfo = C_SpellBook.GetClassSkillLineInfo()
```

| Return | Type | Notes |
|---|---|---|
| `skillLineInfo` | [`SpellBookSkillLineInfo`](#spellbookskilllineinfo) |  |

Flags: `MayReturnNothing`

### C_SpellBook.GetCurrentLevelSpells

**Versions:** Forever, Retail `[FR---]`

```lua
spellIDs = C_SpellBook.GetCurrentLevelSpells(level)
```

> Returns general, class, and active spec spells that are learned at the specified level

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `spellIDs` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetNumSpellBookSkillLines

**Versions:** Forever, Retail `[FR---]`

```lua
numSpellBookSkillLines = C_SpellBook.GetNumSpellBookSkillLines()
```

| Return | Type | Notes |
|---|---|---|
| `numSpellBookSkillLines` | `number` |  |

### C_SpellBook.GetSkillLineIndexByID

**Versions:** Forever, Retail `[FR---]`

```lua
skillIndex = C_SpellBook.GetSkillLineIndexByID(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `skillIndex` | `luaIndex?` | Will be nil if the specified SkillLine could not be found, or if it is not one of the player's tracked skill lines |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemAutoCast

**Versions:** Forever, Retail `[FR---]`

```lua
autoCastAllowed, autoCastEnabled = C_SpellBook.GetSpellBookItemAutoCast(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns nothing if item doesn't exist or isn't a spell

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `autoCastAllowed` | `bool` | True if this spell is allowed to be auto-cast |
| `autoCastEnabled` | `bool` | True if auto-casting this spell is currently enabled (usually by the player) |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemCastCount

**Versions:** Forever, Retail `[FR---]`

```lua
castCount = C_SpellBook.GetSpellBookItemCastCount(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns number of times a SpellBookItem can be cast, typically based on availability of things like required reagent items; Always returns 0 if item is not found or is not a spell

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `castCount` | `number` |  |

Flags: `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemChargeDuration

**Versions:** Forever, Retail `[FR---]`

```lua
duration = C_SpellBook.GetSpellBookItemChargeDuration(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns a duration object describing the active recharge time for a spellbook item.

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemCharges

**Versions:** Forever, Retail `[FR---]`

```lua
chargeInfo = C_SpellBook.GetSpellBookItemCharges(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns a table of info about the charges of a charge-accumulating SpellBookItem; May return nil if item is not found or is not charge-based

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `chargeInfo` | [`SpellChargeInfo`](SpellShared.md#spellchargeinfo) |  |

Flags: `MayReturnNothing`, `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemCooldown

**Versions:** Forever, Retail `[FR---]`

```lua
spellCooldownInfo = C_SpellBook.GetSpellBookItemCooldown(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns nil if item doesn't exist or if this kind of item doesn't display cooldowns (ex: future or offspec spells)

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `spellCooldownInfo` | [`SpellCooldownInfo`](SpellShared.md#spellcooldowninfo) |  |

Flags: `MayReturnNothing`, `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemCooldownDuration

**Versions:** Forever, Retail `[FR---]`

```lua
duration = C_SpellBook.GetSpellBookItemCooldownDuration(spellBookItemSlotIndex, spellBookItemSpellBank, ignoreGCD)
```

> Returns a duration object describing the active cooldown duration for a spellbook item.

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |
| `ignoreGCD` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemDescription

**Versions:** Forever, Retail `[FR---]`

```lua
description = C_SpellBook.GetSpellBookItemDescription(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `description` | `string` | May be empty if spell's data isn't loaded yet; Listen for SPELL_TEXT_UPDATE event, or use SpellMixin to load asynchronously |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemInfo

**Versions:** Forever, Retail `[FR---]`

```lua
spellBookItemInfo = C_SpellBook.GetSpellBookItemInfo(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `spellBookItemInfo` | [`SpellBookItemInfo`](#spellbookiteminfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemLevelLearned

**Versions:** Forever, Retail `[FR---]`

```lua
levelLearned = C_SpellBook.GetSpellBookItemLevelLearned(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns the level the spell is learned at; May return a different value if the player is currently Level Linked with another player; Returns 0 if item is not a Spell

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `levelLearned` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemLink

**Versions:** Forever, Retail `[FR---]`

```lua
spellLink = C_SpellBook.GetSpellBookItemLink(spellBookItemSlotIndex, spellBookItemSpellBank, glyphID?)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |
| `glyphID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `spellLink` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemLossOfControlCooldownDuration

**Versions:** Forever, Retail `[FR---]`

```lua
duration = C_SpellBook.GetSpellBookItemLossOfControlCooldownDuration(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns a duration object describing the active loss of control cooldown duration for a spellbook item.

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemLossOfControlCooldownInfo

**Versions:** Forever, Retail `[FR---]`

```lua
lossOfControlInfo = C_SpellBook.GetSpellBookItemLossOfControlCooldownInfo(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns nil if item doesn't exist or if this kind of item doesn't display cooldowns (ex: future or offspec spells)

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `lossOfControlInfo` | [`SpellLossOfControlInfo`](SpellShared.md#spelllossofcontrolinfo) |  |

Flags: `MayReturnNothing`, `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemName

**Versions:** Forever, Retail `[FR---]`

```lua
name, subName = C_SpellBook.GetSpellBookItemName(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `subName` | `string` | May be empty if spell's data isn't loaded yet; Listen for SPELL_TEXT_UPDATE event, or use SpellMixin to load asynchronously |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemPowerCost

**Versions:** Forever, Retail `[FR---]`

```lua
powerCosts = C_SpellBook.GetSpellBookItemPowerCost(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns a table containing one or more SpellPowerCostInfos, one for each power type a SpellBookItem costs; May return nil if item is not found or has no resource costs

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `powerCosts` | [`SpellPowerCostInfo[]`](SpellShared.md#spellpowercostinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemSkillLineIndex

**Versions:** Forever, Retail `[FR---]`

```lua
skillLineIndex = C_SpellBook.GetSpellBookItemSkillLineIndex(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Get the index of the SkillLine this SpellBookItem is part of

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `skillLineIndex` | `luaIndex?` | Will be nil if the specified SpellBookItem doesn't exist or isn't part of a SkillLine |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemTexture

**Versions:** Forever, Retail `[FR---]`

```lua
iconID = C_SpellBook.GetSpellBookItemTexture(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `iconID` | `fileID` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemTradeSkillLink

**Versions:** Forever, Retail `[FR---]`

```lua
spellLink = C_SpellBook.GetSpellBookItemTradeSkillLink(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns nil if SpellBookItem is not associated with a trade skill

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `spellLink` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemType

**Versions:** Forever, Retail `[FR---]`

```lua
itemType, actionID, spellID = C_SpellBook.GetSpellBookItemType(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `itemType` | [`SpellBookItemType`](SpellBookConstants.md#spellbookitemtype) |  |
| `actionID` | `number` | Represents a base spellID for spells, flyoutID for flyouts, or petActionID for pet actions |
| `spellID` | `number?` | May be nil if item is not a spell; Will be the overriding spellID if spell is overriden, otherwise will match actionID |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookSkillLineInfo

**Versions:** Forever, Retail `[FR---]`

```lua
skillLineInfo = C_SpellBook.GetSpellBookSkillLineInfo(skillLineIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `skillLineInfo` | [`SpellBookSkillLineInfo`](#spellbookskilllineinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.HasPetSpells

**Versions:** all flavors `[FRETM]`

```lua
numPetSpells, petNameToken = C_SpellBook.HasPetSpells()
```

> Returns nothing if player has no pet spells

| Return | Type | Notes |
|---|---|---|
| `numPetSpells` | `number` |  |
| `petNameToken` | `string` |  |

Flags: `MayReturnNothing`

### C_SpellBook.IsAutoAttackSpellBookItem

**Versions:** Forever, Retail `[FR---]`

```lua
isAutoAttack = C_SpellBook.IsAutoAttackSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns true if the SpellBookItem is the player's melee Auto Attack spell

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `isAutoAttack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsClassTalentSpellBookItem

**Versions:** Forever, Retail `[FR---]`

```lua
isClassTalent = C_SpellBook.IsClassTalentSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns true if the SpellBookItem comes from a Class Talent

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `isClassTalent` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsPvPTalentSpellBookItem

**Versions:** Forever, Retail `[FR---]`

```lua
isPvPTalent = C_SpellBook.IsPvPTalentSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns true if the SpellBookItem comes from a PvP Talent

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `isPvPTalent` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsRangedAutoAttackSpellBookItem

**Versions:** Forever, Retail `[FR---]`

```lua
isRangedAutoAttack = C_SpellBook.IsRangedAutoAttackSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns true if the SpellBookItem is the player's ranged Auto Attack spell (ex: Shoot, Auto Shot, etc)

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `isRangedAutoAttack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemHarmful

**Versions:** Forever, Retail `[FR---]`

```lua
isHarmful = C_SpellBook.IsSpellBookItemHarmful(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns true if the SpellBookIem can be cast on hostile targets

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `isHarmful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemHelpful

**Versions:** Forever, Retail `[FR---]`

```lua
isHelpful = C_SpellBook.IsSpellBookItemHelpful(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns true if the SpellBookIem can be cast on the player or other friendly targets

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `isHelpful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemInRange

**Versions:** Forever, Retail `[FR---]`

```lua
inRange = C_SpellBook.IsSpellBookItemInRange(spellBookItemSlotIndex, spellBookItemSpellBank, targetUnit?)
```

> Returns true if the current target is within range of the SpellBookIem; False if out of range; Nil if range check was invalid

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |
| `targetUnit` | `UnitToken?` | Optional specific target; If not supplied, player's current target (if any) will be used |

| Return | Type | Notes |
|---|---|---|
| `inRange` | `bool?` | May be nil if the range check was invalid, ie due to unknown/invalid spell, missing/invalid target, etc |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemLooseFlyoutMember

**Versions:** Forever, Retail `[FR---]`

```lua
isFlyoutMember = C_SpellBook.IsSpellBookItemLooseFlyoutMember(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns true if the SpellBookItem is represented in a Flyout.

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `isFlyoutMember` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemLowRank

**Versions:** Forever, Retail `[FR---]`

```lua
isLowRank = C_SpellBook.IsSpellBookItemLowRank(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns true if the SpellBookItem is a lower rank of a known higher rank spell.  Returns false if there is only a single rank or it is the highest rank known.

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `isLowRank` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemOffSpec

**Versions:** Forever, Retail `[FR---]`

```lua
isOffSpec = C_SpellBook.IsSpellBookItemOffSpec(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns true if the SpellBookItem belongs to a non-active class specialization

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `isOffSpec` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemPassive

**Versions:** Forever, Retail `[FR---]`

```lua
isPassive = C_SpellBook.IsSpellBookItemPassive(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns true if the SpellBookItem is a passive spell; Will always return false if it is not a spell

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `isPassive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemUsable

**Versions:** Forever, Retail `[FR---]`

```lua
isUsable, insufficientPower = C_SpellBook.IsSpellBookItemUsable(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns whether the SpellBookIem is currently castable; Typically based on things like learned status, required resources, etc

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `isUsable` | `bool` |  |
| `insufficientPower` | `bool` | True if SpellBookIem is specifically unusable due to insufficient power (ie MANA, RAGE, etc) |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellInSpellBook

**Versions:** all flavors `[FRETM]`

```lua
isInSpellBook = C_SpellBook.IsSpellInSpellBook(spellID, spellBank, includeOverrides)
```

> Returns true if a spell should be found in the spellbook. This function can also return true for spells that aren't known, such as override spells granted by an aura linked to class talents

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `spellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) | default `Player` |
| `includeOverrides` | `bool` | default `True` |

| Return | Type | Notes |
|---|---|---|
| `isInSpellBook` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellKnown

**Versions:** all flavors `[FRETM]`

```lua
isKnown = C_SpellBook.IsSpellKnown(spellID, spellBank)
```

> Returns true if a player knows a spell. This function can also return true for spells that aren't in the spellbook, such as temporarily-granted abilities

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `spellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) | default `Player` |

| Return | Type | Notes |
|---|---|---|
| `isKnown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellKnownOrInSpellBook

**Versions:** all flavors `[FRETM]`

```lua
isKnownOrInSpellBook = C_SpellBook.IsSpellKnownOrInSpellBook(spellID, spellBank, includeOverrides)
```

> Returns true if a spell is considered to be known or present in the spellbook

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `spellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) | default `Player` |
| `includeOverrides` | `bool` | default `True` |

| Return | Type | Notes |
|---|---|---|
| `isKnownOrInSpellBook` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.PickupSpellBookItem

**Versions:** Forever, Retail `[FR---]`

```lua
C_SpellBook.PickupSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.SetBarSlotFromIntro

**Versions:** Forever, Retail `[FR---]`

```lua
C_SpellBook.SetBarSlotFromIntro(spellID, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `slotIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.SetSpellBookItemAutoCastEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
C_SpellBook.SetSpellBookItemAutoCastEnabled(spellBookItemSlotIndex, spellBookItemSpellBank, enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.SpellBookItemHasRange

**Versions:** Forever, Retail `[FR---]`

```lua
hasRange = C_SpellBook.SpellBookItemHasRange(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns true if the SpellBookIem has a min and/or max range greater than 0; Will always return false if it is not a spell

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `hasRange` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.ToggleSpellBookItemAutoCast

**Versions:** Forever, Retail `[FR---]`

```lua
C_SpellBook.ToggleSpellBookItemAutoCast(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CURRENT_SPELL_CAST_CHANGED](#current_spell_cast_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LEARNED_SPELL_IN_SKILL_LINE](#learned_spell_in_skill_line) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MAX_SPELL_START_RECOVERY_OFFSET_CHANGED](#max_spell_start_recovery_offset_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_TOTEM_UPDATE](#player_totem_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELLS_CHANGED](#spells_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_FLYOUT_UPDATE](#spell_flyout_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_PUSHED_TO_ACTIONBAR](#spell_pushed_to_actionbar) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_PUSHED_TO_FLYOUT_ON_ACTIONBAR](#spell_pushed_to_flyout_on_actionbar) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_UPDATE_CHARGES](#spell_update_charges) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_UPDATE_COOLDOWN](#spell_update_cooldown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_UPDATE_ICON](#spell_update_icon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_UPDATE_USABLE](#spell_update_usable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_UPDATE_USES](#spell_update_uses) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [START_AUTOREPEAT_SPELL](#start_autorepeat_spell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [STOP_AUTOREPEAT_SPELL](#stop_autorepeat_spell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_SHAPESHIFT_COOLDOWN](#update_shapeshift_cooldown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_SHAPESHIFT_FORM](#update_shapeshift_form) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_SHAPESHIFT_FORMS](#update_shapeshift_forms) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_SHAPESHIFT_USABLE](#update_shapeshift_usable) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CURRENT_SPELL_CAST_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `cancelledCast` | `bool` |  |

Flags: `SynchronousEvent`

### LEARNED_SPELL_IN_SKILL_LINE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `skillLineIndex` | `luaIndex` |  |
| `isGuildPerkSpell` | `bool` |  |

Flags: `SynchronousEvent`

### MAX_SPELL_START_RECOVERY_OFFSET_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `clampedNewQueueWindowMs` | `number` |  |

Flags: `SynchronousEvent`

### PLAYER_TOTEM_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `totemSlot` | `luaIndex` |  |

Flags: `SynchronousEvent`

### SPELLS_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### SPELL_FLYOUT_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `flyoutID` | `number?` |  |
| `spellID` | `number?` |  |
| `isLearned` | `bool?` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### SPELL_PUSHED_TO_ACTIONBAR

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `slot` | `luaIndex` |  |
| `page` | `luaIndex` |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `slot` | `number` |  |
| `page` | `number` |  |

Flags: `SynchronousEvent`

### SPELL_PUSHED_TO_FLYOUT_ON_ACTIONBAR

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `flyoutSlot` | `luaIndex` |  |
| `flyoutPage` | `luaIndex` |  |

Flags: `SynchronousEvent`

### SPELL_UPDATE_CHARGES

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`, `UniqueEvent`

### SPELL_UPDATE_COOLDOWN

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number?` | Can be a base spell or an override spell. A nil value indicates that all cooldowns should be updated, rather than just a specific one. |
| `baseSpellID` | `number?` | Will be set to the base spell if the spellID parameter is an override spell. |
| `category` | `number?` | If the spellID parameter is set, the cooldown category of the spell. A nil value indicates the spell does not have a cooldown category. |
| `startRecoveryCategory` | `number?` | If the spellID parameter is set, the cooldown start recovery category of the spell. A nil value indicates the spell does not have a cooldown start recovery category. |
| `itemID` | `number?` | If the itemID parameter is set, it's the itemID associated with the cast of the spell. |

Flags: `UniqueEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number?` | Can be a base spell or an override spell. A nil value indicates that all cooldowns should be updated, rather than just a specific one. |
| `baseSpellID` | `number?` | Will be set to the base spell if the spellID parameter is an override spell. |
| `category` | `number?` | If the spellID parameter is set, the cooldown category of the spell. A nil value indicates the spell does not have a cooldown category. |
| `startRecoveryCategory` | `number?` | If the spellID parameter is set, the cooldown start recovery category of the spell. A nil value indicates the spell does not have a cooldown start recovery category. |

Flags: `UniqueEvent`

### SPELL_UPDATE_ICON

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number?` | Always refers to the base spell. A nil value indicates that all icons should be updated, rather than just a specific one. |

Flags: `UniqueEvent`

### SPELL_UPDATE_USABLE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### SPELL_UPDATE_USES

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` | Can be a base spell or override spell. |
| `baseSpellID` | `number?` | Will be set to the base spell if the spellID parameter is an override spell. |

Flags: `UniqueEvent`

### START_AUTOREPEAT_SPELL

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### STOP_AUTOREPEAT_SPELL

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_SHAPESHIFT_COOLDOWN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### UPDATE_SHAPESHIFT_FORM

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_SHAPESHIFT_FORMS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### UPDATE_SHAPESHIFT_USABLE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### SpellBookItemInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `actionID` | `number` | Represents a base spellID for spells, flyoutID for flyouts, or petActionID for pet actions |
| `spellID` | `number?` | May be nil if item is not a spell; Will be the overriding spellID if spell is overriden, otherwise will match actionID |
| `itemType` | [`SpellBookItemType`](SpellBookConstants.md#spellbookitemtype) |  |
| `name` | `string` |  |
| `subName` | `string` | May be empty if flyout, or if spell's data isn't loaded yet; Listen for SPELL_TEXT_UPDATE event, or use SpellMixin to load asynchronously |
| `iconID` | `fileID` |  |
| `isPassive` | `bool` | True if the item is a passive spell; Will always be false if it is not a spell |
| `isOffSpec` | `bool` | True if the item belongs to a non-active specialization |
| `skillLineIndex` | `luaIndex?` | Index of the SkillLine this SpellBookItem is part of; Nil this SpellBookItem isn't part of a SkillLine |

### SpellBookSkillLineInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `iconID` | `fileID` |  |
| `itemIndexOffset` | `number` | This value + 1 is the first Spell Book Item slotIndex within this skill line |
| `numSpellBookItems` | `number` |  |
| `isGuild` | `bool` |  |
| `shouldHide` | `bool` |  |
| `specID` | `number?` | Will be nil if this skill line is not associated with a specialization |
| `offSpecID` | `number?` | Will be nil if this skill line is not associated with a non-active specialization |
