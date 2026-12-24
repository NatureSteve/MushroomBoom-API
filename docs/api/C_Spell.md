# C_Spell

- **Present in:** all flavors
- **Namespace:** `C_Spell` (functions are called as `C_Spell.Name(...)`)
- **Blizzard system name(s):** Spell
- **Source file(s):** `SpellDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CancelAutoRepeatSpell](#c_spellcancelautorepeatspell) | ✓ | ✓ | · | · | · |
| [CancelItemTempEnchantment](#c_spellcancelitemtempenchantment) | ✓ | ✓ | · | · | · |
| [CancelSpellByID](#c_spellcancelspellbyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesSpellExist](#c_spelldoesspellexist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EnableSpellRangeCheck](#c_spellenablespellrangecheck) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAuraStatChanges](#c_spellgetaurastatchanges) | ✓ | ✓ | · | · | · |
| [GetBaseSpell](#c_spellgetbasespell) | ✓ | ✓ | · | · | · |
| [GetConfirmationPromptHideOnEscape](#c_spellgetconfirmationprompthideonescape) | · | ✓ | · | · | · |
| [GetDeadlyDebuffInfo](#c_spellgetdeadlydebuffinfo) | ✓ | ✓ | · | · | · |
| [GetItemCooldown](#c_spellgetitemcooldown) | ✓ | ✓ | · | · | · |
| [GetItemModifiedAppearancesApplied](#c_spellgetitemmodifiedappearancesapplied) | ✓ | ✓ | · | · | · |
| [GetLastCategoryCooldownSource](#c_spellgetlastcategorycooldownsource) | ✓ | ✓ | · | · | · |
| [GetMawPowerLinkBySpellID](#c_spellgetmawpowerlinkbyspellid) | ✓ | ✓ | · | · | · |
| [GetMawPowerRarityInfoBySpellID](#c_spellgetmawpowerrarityinfobyspellid) | ✓ | ✓ | · | · | · |
| [GetOverrideSpell](#c_spellgetoverridespell) | ✓ | ✓ | · | · | · |
| [GetSchoolString](#c_spellgetschoolstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellAutoCast](#c_spellgetspellautocast) | ✓ | ✓ | · | · | · |
| [GetSpellCastCount](#c_spellgetspellcastcount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellChargeDuration](#c_spellgetspellchargeduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellCharges](#c_spellgetspellcharges) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellCooldown](#c_spellgetspellcooldown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellCooldownDuration](#c_spellgetspellcooldownduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellDescription](#c_spellgetspelldescription) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellDescriptionForItemLocation](#c_spellgetspelldescriptionforitemlocation) | ✓ | ✓ | · | · | · |
| [GetSpellDisplayCount](#c_spellgetspelldisplaycount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellIDForSpellIdentifier](#c_spellgetspellidforspellidentifier) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellInfo](#c_spellgetspellinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellLevelLearned](#c_spellgetspelllevellearned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellLink](#c_spellgetspelllink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellLossOfControlCooldownDuration](#c_spellgetspelllossofcontrolcooldownduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellLossOfControlCooldownInfo](#c_spellgetspelllossofcontrolcooldowninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellMaxCumulativeAuraApplications](#c_spellgetspellmaxcumulativeauraapplications) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellName](#c_spellgetspellname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellPowerCost](#c_spellgetspellpowercost) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellQueueWindow](#c_spellgetspellqueuewindow) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellSkillLineAbilityRank](#c_spellgetspellskilllineabilityrank) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellSubtext](#c_spellgetspellsubtext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellTexture](#c_spellgetspelltexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellTradeSkillLink](#c_spellgetspelltradeskilllink) | ✓ | ✓ | · | · | · |
| [GetTargetSpellID](#c_spellgettargetspellid) | ✓ | ✓ | · | · | · |
| [GetVisibilityInfo](#c_spellgetvisibilityinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsActiveSpell](#c_spellisactivespell) | ✓ | ✓ | · | · | · |
| [IsAutoAttackSpell](#c_spellisautoattackspell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAutoRepeatSpell](#c_spellisautorepeatspell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsClassTalentSpell](#c_spellisclasstalentspell) | ✓ | ✓ | · | · | · |
| [IsConsumableSpell](#c_spellisconsumablespell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsCurrentSpell](#c_spelliscurrentspell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsExternalDefensive](#c_spellisexternaldefensive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPressHoldReleaseSpell](#c_spellispressholdreleasespell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPriorityAura](#c_spellispriorityaura) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPvPTalentSpell](#c_spellispvptalentspell) | ✓ | ✓ | · | · | · |
| [IsRangedAutoAttackSpell](#c_spellisrangedautoattackspell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSelfBuff](#c_spellisselfbuff) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpellCrowdControl](#c_spellisspellcrowdcontrol) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpellDataCached](#c_spellisspelldatacached) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpellDisabled](#c_spellisspelldisabled) | ✓ | ✓ | · | · | · |
| [IsSpellHarmful](#c_spellisspellharmful) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpellHelpful](#c_spellisspellhelpful) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpellImportant](#c_spellisspellimportant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpellInRange](#c_spellisspellinrange) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpellPassive](#c_spellisspellpassive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpellUsable](#c_spellisspellusable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PickupSpell](#c_spellpickupspell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlaceTargetingSpellAtCursor](#c_spellplacetargetingspellatcursor) | ✓ | ✓ | · | · | · |
| [RequestLoadSpellData](#c_spellrequestloadspelldata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSpellAutoCastEnabled](#c_spellsetspellautocastenabled) | ✓ | ✓ | · | · | · |
| [SpellHasRange](#c_spellspellhasrange) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetSpellChecksItemCondition](#c_spelltargetspellchecksitemcondition) | ✓ | ✓ | · | · | · |
| [TargetSpellIsEnchanting](#c_spelltargetspellisenchanting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetSpellJumpsUpgradeTrack](#c_spelltargetspelljumpsupgradetrack) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetSpellReplacesBonusTree](#c_spelltargetspellreplacesbonustree) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ToggleSpellAutoCast](#c_spelltogglespellautocast) | ✓ | ✓ | · | · | · |

### C_Spell.CancelAutoRepeatSpell

**Versions:** Forever, Retail `[FR---]`

```lua
wasCancelled = C_Spell.CancelAutoRepeatSpell()
```

> Cancels the player's active auto repeat spell, if any

| Return | Type | Notes |
|---|---|---|
| `wasCancelled` | `bool` |  |

Flags: `HasRestrictions`

### C_Spell.CancelItemTempEnchantment

**Versions:** Forever, Retail `[FR---]`

```lua
C_Spell.CancelItemTempEnchantment(weaponSlot, enchantmentType)
```

> Cancel a temporary enchantment on an item

| Argument | Type | Notes |
|---|---|---|
| `weaponSlot` | [`WeaponSlot`](ItemConstants.md#weaponslot) |  |
| `enchantmentType` | [`ItemEnchantType`](ItemConstants.md#itemenchanttype) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Spell.CancelSpellByID

**Versions:** all flavors `[FRETM]`

```lua
C_Spell.CancelSpellByID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Spell.DoesSpellExist

**Versions:** all flavors `[FRETM]`

```lua
spellExists = C_Spell.DoesSpellExist(spellIdentifier)
```

> Returns true if the spell exists, regardless of whether the player has learned it

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` | Spell ID, name, name(subtext), or link; Using name will always check for an override on that spell |

| Return | Type | Notes |
|---|---|---|
| `spellExists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.EnableSpellRangeCheck

**Versions:** all flavors `[FRETM]`

```lua
C_Spell.EnableSpellRangeCheck(spellIdentifier, enable)
```

> Used in conjunction with SpellRangeCheckUpdate to inform the UI when a spell goes in or out of range with the current target.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `enable` | `bool` | True if changes in range for the spell should dispatch SpellRangeCheckUpdate. False if the spell no longer needs the event. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.GetAuraStatChanges

**Versions:** Forever, Retail `[FR---]`

**Signature in Forever:**

```lua
healthChange, powerTypeChanges = C_Spell.GetAuraStatChanges(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `healthChange` | `number` |  |
| `powerTypeChanges` | [`PowerTypeChange[]`](#powertypechange) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail:**

```lua
healthChange, powerTypeChanges, statAuraChanges = C_Spell.GetAuraStatChanges(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `healthChange` | `number` |  |
| `powerTypeChanges` | [`PowerTypeChange[]`](#powertypechange) |  |
| `statAuraChanges` | [`StatAuraChangeInfo?`](#stataurachangeinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.GetBaseSpell

**Versions:** Forever, Retail `[FR---]`

```lua
baseSpellID = C_Spell.GetBaseSpell(spellIdentifier, spec)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `spec` | `number` | default `0`; Which Class Specialization to consider, as overrides may vary by Spec; Defaults to player's current Spec; NeverSecret |

| Return | Type | Notes |
|---|---|---|
| `baseSpellID` | `number` | Returns the spellID passed in if there is no override |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.GetConfirmationPromptHideOnEscape

**Versions:** Retail `[-R---]`

```lua
hideOnEscape = C_Spell.GetConfirmationPromptHideOnEscape(spellID)
```

> Returns true if a confirmation prompt aura should be hidden when players press the escape key.

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hideOnEscape` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.GetDeadlyDebuffInfo

**Versions:** Forever, Retail `[FR---]`

```lua
deadlyDebuffInfo = C_Spell.GetDeadlyDebuffInfo(spellIdentifier)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `deadlyDebuffInfo` | [`DeadlyDebuffInfo`](#deadlydebuffinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetItemCooldown

**Versions:** Forever, Retail `[FR---]`

```lua
spellCooldownInfo = C_Spell.GetItemCooldown(itemID)
```

> Returns nil if the item is not found or on cooldown

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `spellCooldownInfo` | [`SpellCooldownInfo`](SpellShared.md#spellcooldowninfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetItemModifiedAppearancesApplied

**Versions:** Forever, Retail `[FR---]`

```lua
itemModifiedAppearanceIDs = C_Spell.GetItemModifiedAppearancesApplied(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.GetLastCategoryCooldownSource

**Versions:** Forever, Retail `[FR---]`

```lua
spellID, itemID = C_Spell.GetLastCategoryCooldownSource(spellCategory)
```

> Searches for the most recent spellID and itemID that started a cooldown in this category

| Argument | Type | Notes |
|---|---|---|
| `spellCategory` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number?` | The most recent spell associated with the category |
| `itemID` | `number?` | The item used to trigger this spell |

Flags: `MayReturnNothing`, `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetMawPowerLinkBySpellID

**Versions:** Forever, Retail `[FR---]`

```lua
link = C_Spell.GetMawPowerLinkBySpellID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetMawPowerRarityInfoBySpellID

**Versions:** Forever, Retail `[FR---]`

```lua
rarityID, rarityBorderAtlas = C_Spell.GetMawPowerRarityInfoBySpellID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `rarityID` | `number` |  |
| `rarityBorderAtlas` | `textureAtlas` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetOverrideSpell

**Versions:** Forever, Retail `[FR---]`

```lua
overrideSpellID = C_Spell.GetOverrideSpell(spellIdentifier, spec, onlyKnown, ignoreOverrideSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `spec` | `number` | default `0`; Which Class Specialization to consider, as overrides may vary by Spec; Defaults to player's current Spec |
| `onlyKnown` | `bool` | default `True` |
| `ignoreOverrideSpellID` | `number` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `overrideSpellID` | `number` | Returns the spellID passed in if there is no override |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.GetSchoolString

**Versions:** all flavors `[FRETM]`

```lua
result = C_Spell.GetSchoolString(schoolMask)
```

| Argument | Type | Notes |
|---|---|---|
| `schoolMask` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellAutoCast

**Versions:** Forever, Retail `[FR---]`

```lua
autoCastAllowed, autoCastEnabled = C_Spell.GetSpellAutoCast(spellIdentifier)
```

> Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `autoCastAllowed` | `bool` |  |
| `autoCastEnabled` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellCastCount

**Versions:** all flavors `[FRETM]`

```lua
castCount = C_Spell.GetSpellCastCount(spellIdentifier)
```

> Returns number of times a spell can be cast, typically based on availability of things like required reagent items; Returns 0 if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `castCount` | `number` |  |

Flags: `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellChargeDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = C_Spell.GetSpellChargeDuration(spellIdentifier)
```

> Returns a duration object describing the active recharge time for a spell.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellCharges

**Versions:** all flavors `[FRETM]`

```lua
chargeInfo = C_Spell.GetSpellCharges(spellIdentifier)
```

> Returns a table of info about the charges of a charge-accumulating spell; May return nil if spell is not found or is not charge-based

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `chargeInfo` | [`SpellChargeInfo`](SpellShared.md#spellchargeinfo) |  |

Flags: `MayReturnNothing`, `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellCooldown

**Versions:** all flavors `[FRETM]`

```lua
spellCooldownInfo = C_Spell.GetSpellCooldown(spellIdentifier)
```

> Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `spellCooldownInfo` | [`SpellCooldownInfo`](SpellShared.md#spellcooldowninfo) |  |

Flags: `MayReturnNothing`, `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellCooldownDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = C_Spell.GetSpellCooldownDuration(spellIdentifier, ignoreGCD)
```

> Returns a duration object describing the active cooldown duration for a spell.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `ignoreGCD` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellDescription

**Versions:** all flavors `[FRETM]`

```lua
description = C_Spell.GetSpellDescription(spellIdentifier)
```

> Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `description` | `string` | May be empty if spell's data isn't loaded yet; Listen for SPELL_TEXT_UPDATE event, or use SpellMixin to load asynchronously |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellDescriptionForItemLocation

**Versions:** Forever, Retail `[FR---]`

```lua
description = C_Spell.GetSpellDescriptionForItemLocation(spellIdentifier, itemLocation)
```

> Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `description` | `string` | May be empty if spell's data isn't loaded yet; Listen for SPELL_TEXT_UPDATE event, or use SpellMixin to load asynchronously |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellDisplayCount

**Versions:** all flavors `[FRETM]`

```lua
displayCount = C_Spell.GetSpellDisplayCount(spellIdentifier, maxDisplayCount, replacementString)
```

> Depending on the spell, return a string that is either the use count or number of charges. If value is beyond the display count parameter, returns the replacementString (defaults to '*').

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `maxDisplayCount` | `number` | default `9999` |
| `replacementString` | `cstring` | default `*` |

| Return | Type | Notes |
|---|---|---|
| `displayCount` | `string` |  |

Flags: `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_Spell.GetSpellIDForSpellIdentifier

**Versions:** all flavors `[FRETM]`

```lua
spellID = C_Spell.GetSpellIDForSpellIdentifier(spellIdentifier)
```

> Meant primarily for getting a spell id from a spell name or link; Returns nothing if spell does not exist

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` | Spell ID, name, name(subtext), or link; Using name will always check for an override on that spell; If passed a spell ID, will return same id as was passed |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellInfo

**Versions:** all flavors `[FRETM]`

```lua
spellInfo = C_Spell.GetSpellInfo(spellIdentifier)
```

> Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` | Spell ID, name, name(subtext), or link; Using name will always check for an override on that spell |

| Return | Type | Notes |
|---|---|---|
| `spellInfo` | [`SpellInfo`](#spellinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellLevelLearned

**Versions:** all flavors `[FRETM]`

```lua
levelLearned = C_Spell.GetSpellLevelLearned(spellIdentifier)
```

> Returns the level the spell is learned at; May return a different value if the player is currently Level Linked with another player

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `levelLearned` | `number` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellLink

**Versions:** all flavors `[FRETM]`

```lua
spellLink = C_Spell.GetSpellLink(spellIdentifier, glyphID?)
```

> Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `glyphID` | `number?` | NeverSecret |

| Return | Type | Notes |
|---|---|---|
| `spellLink` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellLossOfControlCooldownDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = C_Spell.GetSpellLossOfControlCooldownDuration(spellIdentifier)
```

> Returns a duration object describing the active loss of control cooldown duration for a spell.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellLossOfControlCooldownInfo

**Versions:** all flavors `[FRETM]`

```lua
lossOfControlInfo = C_Spell.GetSpellLossOfControlCooldownInfo(spellIdentifier)
```

> Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `lossOfControlInfo` | [`SpellLossOfControlInfo`](SpellShared.md#spelllossofcontrolinfo) |  |

Flags: `MayReturnNothing`, `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellMaxCumulativeAuraApplications

**Versions:** all flavors `[FRETM]`

```lua
cumulativeAura = C_Spell.GetSpellMaxCumulativeAuraApplications(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `cumulativeAura` | `number` |  |

Flags: `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellName

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
name = C_Spell.GetSpellName(spellIdentifier)
```

> Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

**Signature in Era, TBC, MoP:**

```lua
name = C_Spell.GetSpellName(spellIdentifier)
```

> Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `MayReturnNothing`

### C_Spell.GetSpellPowerCost

**Versions:** all flavors `[FRETM]`

```lua
powerCosts = C_Spell.GetSpellPowerCost(spellIdentifier)
```

> Returns a table containing one or more SpellPowerCostInfos, one for each power type this spell costs; May return nil if spell is not found or has no resource costs

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `powerCosts` | [`SpellPowerCostInfo[]`](SpellShared.md#spellpowercostinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellQueueWindow

**Versions:** all flavors `[FRETM]`

```lua
result = C_Spell.GetSpellQueueWindow()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### C_Spell.GetSpellSkillLineAbilityRank

**Versions:** all flavors `[FRETM]`

```lua
rank = C_Spell.GetSpellSkillLineAbilityRank(spellIdentifier)
```

> Returns the rank of a spell that corresponds to an ability within a ranked SkillLine (ex: a crafting Recipe); Returns nil if spell is not found, or isn't part of a ranked SkillLine

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `rank` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellSubtext

**Versions:** all flavors `[FRETM]`

```lua
subtext = C_Spell.GetSpellSubtext(spellIdentifier)
```

> Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `subtext` | `string` | May be empty if spell's data isn't loaded yet; Listen for SPELL_TEXT_UPDATE event, or use SpellMixin to load asynchronously |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellTexture

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
iconID, originalIconID, conditionalIconID = C_Spell.GetSpellTexture(spellIdentifier)
```

> Returns nothing if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `iconID` | `fileID` |  |
| `originalIconID` | `fileID` |  |
| `conditionalIconID` | `fileID?` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

**Signature in Era, TBC, MoP:**

```lua
iconID, originalIconID = C_Spell.GetSpellTexture(spellIdentifier)
```

> Returns nothing if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `iconID` | `fileID` |  |
| `originalIconID` | `fileID` |  |

Flags: `MayReturnNothing`

### C_Spell.GetSpellTradeSkillLink

**Versions:** Forever, Retail `[FR---]`

```lua
spellLink = C_Spell.GetSpellTradeSkillLink(spellIdentifier)
```

> Returns nil if spell is not associated with a trade skill

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `spellLink` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Spell.GetTargetSpellID

**Versions:** Forever, Retail `[FR---]`

```lua
spellID = C_Spell.GetTargetSpellID()
```

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

### C_Spell.GetVisibilityInfo

**Versions:** all flavors `[FRETM]`

```lua
hasCustom, alwaysShowMine, showForMySpec = C_Spell.GetVisibilityInfo(spellID, visibilityType)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `visibilityType` | [`SpellAuraVisibilityType`](SpellConstants.md#spellauravisibilitytype) |  |

| Return | Type | Notes |
|---|---|---|
| `hasCustom` | `bool` |  |
| `alwaysShowMine` | `bool` |  |
| `showForMySpec` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Spell.IsActiveSpell

**Versions:** Forever, Retail `[FR---]`

```lua
isActiveSpell = C_Spell.IsActiveSpell(spellIdentifier, targetUnit?)
```

> Returns true if the spell is a currently active toggled spell

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `targetUnit` | `UnitToken?` | Optional specific target; If not supplied, the player will be used, or their pet if the spell is a pet spell |

| Return | Type | Notes |
|---|---|---|
| `isActiveSpell` | `bool` |  |

Flags: `SecretWhenUnitAuraRestricted`, `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenTainted`

### C_Spell.IsAutoAttackSpell

**Versions:** all flavors `[FRETM]`

```lua
isAutoAttack = C_Spell.IsAutoAttackSpell(spellIdentifier)
```

> Returns true if the spell is the player's melee Auto Attack spell

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isAutoAttack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsAutoRepeatSpell

**Versions:** all flavors `[FRETM]`

```lua
isAutoRepeat = C_Spell.IsAutoRepeatSpell(spellIdentifier)
```

> Returns true if the spell is an auto repeat player spell

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isAutoRepeat` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsClassTalentSpell

**Versions:** Forever, Retail `[FR---]`

```lua
isAutoRepeat = C_Spell.IsClassTalentSpell(spellIdentifier)
```

> Returns true if the spell comes from a Class Talent

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isAutoRepeat` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsConsumableSpell

**Versions:** all flavors `[FRETM]`

```lua
consumable = C_Spell.IsConsumableSpell(spellIdentifier)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `consumable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsCurrentSpell

**Versions:** all flavors `[FRETM]`

```lua
isCurrentSpell = C_Spell.IsCurrentSpell(spellIdentifier)
```

> Returns true if the spell is currently being cast or is queued to be cast

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isCurrentSpell` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsExternalDefensive

**Versions:** all flavors `[FRETM]`

```lua
isExternalDefensive = C_Spell.IsExternalDefensive(spellID)
```

> Returns true if an aura is considered an external defensive.

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isExternalDefensive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.IsPressHoldReleaseSpell

**Versions:** all flavors `[FRETM]`

```lua
isPressHoldRelease = C_Spell.IsPressHoldReleaseSpell(spellIdentifier)
```

> Returns true if the spell is an 'empower' type spell that is cast by pressing and holding, with the on-release cast typically being affected by time held

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isPressHoldRelease` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsPriorityAura

**Versions:** all flavors `[FRETM]`

```lua
isHighPriority = C_Spell.IsPriorityAura(spellID)
```

> Returns true if an aura is considered high priority and should be ordered ahead of other auras in the UI.

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isHighPriority` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.IsPvPTalentSpell

**Versions:** Forever, Retail `[FR---]`

```lua
isAutoRepeat = C_Spell.IsPvPTalentSpell(spellIdentifier)
```

> Returns true if the spell comes from a PvP Talent

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isAutoRepeat` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsRangedAutoAttackSpell

**Versions:** all flavors `[FRETM]`

```lua
isRangedAutoAttack = C_Spell.IsRangedAutoAttackSpell(spellIdentifier)
```

> Returns true if the spell is the player's ranged Auto Attack spell (ex: Shoot, Auto Shot, etc)

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isRangedAutoAttack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSelfBuff

**Versions:** all flavors `[FRETM]`

```lua
hasSelfEffectsOnly = C_Spell.IsSelfBuff(spellID)
```

> Returns true if an aura only applies effects to the player, and no other units.

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasSelfEffectsOnly` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.IsSpellCrowdControl

**Versions:** all flavors `[FRETM]`

```lua
isCrowdControl = C_Spell.IsSpellCrowdControl(spellIdentifier)
```

> Returns true if the spell causes a crowd control effect when cast on a valid target.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isCrowdControl` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.IsSpellDataCached

**Versions:** all flavors `[FRETM]`

```lua
isCached = C_Spell.IsSpellDataCached(spellIdentifier)
```

> Returns true if data for the spell has already been loaded and cached this session

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isCached` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.IsSpellDisabled

**Versions:** Forever, Retail `[FR---]`

```lua
disabled = C_Spell.IsSpellDisabled(spellIdentifier)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSpellHarmful

**Versions:** all flavors `[FRETM]`

```lua
isHarmful = C_Spell.IsSpellHarmful(spellIdentifier)
```

> Returns true if the spell can be cast on hostile targets

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isHarmful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSpellHelpful

**Versions:** all flavors `[FRETM]`

```lua
isHelpful = C_Spell.IsSpellHelpful(spellIdentifier)
```

> Returns true if the spell can be cast on the player or other friendly targets

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isHelpful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSpellImportant

**Versions:** all flavors `[FRETM]`

```lua
isImportant = C_Spell.IsSpellImportant(spellIdentifier)
```

> Returns true if the spell is considered important. For example a spell that's lethal if not interrupted would be considered important.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isImportant` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSpellInRange

**Versions:** all flavors `[FRETM]`

```lua
inRange = C_Spell.IsSpellInRange(spellIdentifier, targetUnit?)
```

> Returns true if the current target is within range of the spell; False if out of range; Nil if range check was invalid

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `targetUnit` | `UnitToken?` | Optional specific target; If not supplied, player's current target (if any) will be used |

| Return | Type | Notes |
|---|---|---|
| `inRange` | `bool?` | May be nil if the range check was invalid, ie due to unknown/invalid spell, missing/invalid target, etc |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSpellPassive

**Versions:** all flavors `[FRETM]`

```lua
isPassive = C_Spell.IsSpellPassive(spellIdentifier)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isPassive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSpellUsable

**Versions:** all flavors `[FRETM]`

```lua
isUsable, insufficientPower = C_Spell.IsSpellUsable(spellIdentifier)
```

> Returns whether the spell is currently castable; Typically based on things like learned status, required resources, etc

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isUsable` | `bool` |  |
| `insufficientPower` | `bool` | True if spell is specifically unusable due to insufficient power (ie MANA, RAGE, etc) |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.PickupSpell

**Versions:** all flavors `[FRETM]`

```lua
C_Spell.PickupSpell(spellIdentifier)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.PlaceTargetingSpellAtCursor

**Versions:** Forever, Retail `[FR---]`

```lua
C_Spell.PlaceTargetingSpellAtCursor()
```

Flags: `HasRestrictions`

### C_Spell.RequestLoadSpellData

**Versions:** all flavors `[FRETM]`

```lua
C_Spell.RequestLoadSpellData(spellIdentifier)
```

> Requests data for the spell be loaded; Listen for SPELL_DATA_LOAD_RESULT to be notified when load is finished

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.SetSpellAutoCastEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
C_Spell.SetSpellAutoCastEnabled(spellIdentifier, enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.SpellHasRange

**Versions:** all flavors `[FRETM]`

```lua
hasRange = C_Spell.SpellHasRange(spellIdentifier)
```

> Returns true if the spell has a min and/or max range greater than 0

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `hasRange` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.TargetSpellChecksItemCondition

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Spell.TargetSpellChecksItemCondition()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Spell.TargetSpellIsEnchanting

**Versions:** all flavors `[FRETM]`

```lua
isEnchanting = C_Spell.TargetSpellIsEnchanting()
```

| Return | Type | Notes |
|---|---|---|
| `isEnchanting` | `bool` |  |

### C_Spell.TargetSpellJumpsUpgradeTrack

**Versions:** all flavors `[FRETM]`

```lua
jumpsUpgradeTrack = C_Spell.TargetSpellJumpsUpgradeTrack()
```

| Return | Type | Notes |
|---|---|---|
| `jumpsUpgradeTrack` | `bool` |  |

### C_Spell.TargetSpellReplacesBonusTree

**Versions:** all flavors `[FRETM]`

```lua
result = C_Spell.TargetSpellReplacesBonusTree()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Spell.ToggleSpellAutoCast

**Versions:** Forever, Retail `[FR---]`

```lua
C_Spell.ToggleSpellAutoCast(spellIdentifier)
```

> Toggles whether spell's autoCast is enabled

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ENCHANT_SPELL_COMPLETED](#enchant_spell_completed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCHANT_SPELL_SELECTED](#enchant_spell_selected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_DATA_LOAD_RESULT](#spell_data_load_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_RANGE_CHECK_UPDATE](#spell_range_check_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_TEXT_UPDATE](#spell_text_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_SPELL_TARGET_ITEM_CONTEXT](#update_spell_target_item_context) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ENCHANT_SPELL_COMPLETED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `successful` | `bool` |  |
| `enchantedItem` | `ItemLocation (ItemLocationMixin)?` |  |

Flags: `SynchronousEvent`

### ENCHANT_SPELL_SELECTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SPELL_DATA_LOAD_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### SPELL_RANGE_CHECK_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `isInRange` | `bool` | Whether or not the current target is in range of the spell. Should not be used if the 'checksRange' parameter is false. |
| `checksRange` | `bool` | Can be false if a range check was not made for any reason, for example there is not a current target. |

> Used in conjunction with EnableSpellRangeCheck to inform the UI when a spell goes in or out of range with the current target.
Flags: `SynchronousEvent`

### SPELL_TEXT_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SynchronousEvent`

### UPDATE_SPELL_TARGET_ITEM_CONTEXT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### DeadlyDebuffInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `criticalTimeRemainingMs` | `number?` |  |
| `criticalStacks` | `number?` |  |
| `priority` | `number` |  |
| `warningText` | `string` |  |
| `soundKitID` | `number?` |  |

### PowerTypeChange

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `powerType` | [`PowerType`](PowerTypeConstants.md#powertype) |  |
| `amount` | `number` |  |

### SpellInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `iconID` | `fileID` | Icon for this spell; If spell has been overriden, this may be the icon for the overriding spell; See originalIconID for spell's non-overriden icon |
| `originalIconID` | `fileID` |  |
| `castTime` | `number` |  |
| `minRange` | `number` |  |
| `maxRange` | `number` |  |
| `spellID` | `number` |  |

### StatAuraChangeInfo

*Structure* · **Versions:** Retail `[-R---]`

| Field | Type | Notes |
|---|---|---|
| `maxStatChange` | `number` |  |
| `critPercentChange` | `number` |  |
| `meleeHitChanceTakenChange` | `number` |  |
