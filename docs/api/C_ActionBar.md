# C_ActionBar

- **Present in:** all flavors
- **Namespace:** `C_ActionBar` (functions are called as `C_ActionBar.Name(...)`)
- **Blizzard system name(s):** ActionBar
- **Source file(s):** `ActionBarFrameDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [EnableActionRangeCheck](#c_actionbarenableactionrangecheck) | ✓ | ✓ | ✓ | ✓ |
| [FindAssistedCombatActionButtons](#c_actionbarfindassistedcombatactionbuttons) | ✓ | ✓ | ✓ | ✓ |
| [FindFlyoutActionButtons](#c_actionbarfindflyoutactionbuttons) | ✓ | · | · | · |
| [FindPetActionButtons](#c_actionbarfindpetactionbuttons) | ✓ | ✓ | ✓ | ✓ |
| [FindSpellActionButtons](#c_actionbarfindspellactionbuttons) | ✓ | ✓ | ✓ | ✓ |
| [ForceUpdateAction](#c_actionbarforceupdateaction) | ✓ | · | · | · |
| [GetActionAutocast](#c_actionbargetactionautocast) | ✓ | ✓ | ✓ | ✓ |
| [GetActionBarPage](#c_actionbargetactionbarpage) | ✓ | ✓ | ✓ | ✓ |
| [GetActionChargeDuration](#c_actionbargetactionchargeduration) | ✓ | ✓ | ✓ | ✓ |
| [GetActionCharges](#c_actionbargetactioncharges) | ✓ | ✓ | ✓ | ✓ |
| [GetActionCooldown](#c_actionbargetactioncooldown) | ✓ | ✓ | ✓ | ✓ |
| [GetActionCooldownDuration](#c_actionbargetactioncooldownduration) | ✓ | ✓ | ✓ | ✓ |
| [GetActionDisplayCount](#c_actionbargetactiondisplaycount) | ✓ | ✓ | ✓ | ✓ |
| [GetActionLossOfControlCooldownDuration](#c_actionbargetactionlossofcontrolcooldownduration) | ✓ | ✓ | ✓ | ✓ |
| [GetActionLossOfControlCooldownInfo](#c_actionbargetactionlossofcontrolcooldowninfo) | ✓ | ✓ | ✓ | ✓ |
| [GetActionText](#c_actionbargetactiontext) | ✓ | ✓ | ✓ | ✓ |
| [GetActionTexture](#c_actionbargetactiontexture) | ✓ | ✓ | ✓ | ✓ |
| [GetActionUseCount](#c_actionbargetactionusecount) | ✓ | ✓ | ✓ | ✓ |
| [GetBonusBarIndex](#c_actionbargetbonusbarindex) | ✓ | ✓ | ✓ | ✓ |
| [GetBonusBarIndexForSlot](#c_actionbargetbonusbarindexforslot) | ✓ | · | · | · |
| [GetBonusBarOffset](#c_actionbargetbonusbaroffset) | ✓ | ✓ | ✓ | ✓ |
| [GetExtraBarIndex](#c_actionbargetextrabarindex) | ✓ | ✓ | ✓ | ✓ |
| [GetItemActionOnEquipSpellID](#c_actionbargetitemactiononequipspellid) | ✓ | ✓ | ✓ | ✓ |
| [GetMultiCastBarIndex](#c_actionbargetmulticastbarindex) | ✓ | ✓ | ✓ | ✓ |
| [GetOverrideBarIndex](#c_actionbargetoverridebarindex) | ✓ | ✓ | ✓ | ✓ |
| [GetOverrideBarSkin](#c_actionbargetoverridebarskin) | ✓ | ✓ | ✓ | ✓ |
| [GetPetActionPetBarIndices](#c_actionbargetpetactionpetbarindices) | ✓ | ✓ | ✓ | ✓ |
| [GetProfessionQuality](#c_actionbargetprofessionquality) | ✓ | ✓ | ✓ | ✓ |
| [GetProfessionQualityInfo](#c_actionbargetprofessionqualityinfo) | ✓ | · | · | · |
| [GetSpell](#c_actionbargetspell) | ✓ | ✓ | ✓ | ✓ |
| [GetTempShapeshiftBarIndex](#c_actionbargettempshapeshiftbarindex) | ✓ | ✓ | ✓ | ✓ |
| [GetVehicleBarIndex](#c_actionbargetvehiclebarindex) | ✓ | ✓ | ✓ | ✓ |
| [HasAction](#c_actionbarhasaction) | ✓ | ✓ | ✓ | ✓ |
| [HasAssistedCombatActionButtons](#c_actionbarhasassistedcombatactionbuttons) | ✓ | ✓ | ✓ | ✓ |
| [HasBonusActionBar](#c_actionbarhasbonusactionbar) | ✓ | ✓ | ✓ | ✓ |
| [HasExtraActionBar](#c_actionbarhasextraactionbar) | ✓ | ✓ | ✓ | ✓ |
| [HasFlyoutActionButtons](#c_actionbarhasflyoutactionbuttons) | ✓ | · | · | · |
| [HasOverrideActionBar](#c_actionbarhasoverrideactionbar) | ✓ | ✓ | ✓ | ✓ |
| [HasPetActionButtons](#c_actionbarhaspetactionbuttons) | ✓ | ✓ | ✓ | ✓ |
| [HasPetActionPetBarIndices](#c_actionbarhaspetactionpetbarindices) | ✓ | ✓ | ✓ | ✓ |
| [HasRangeRequirements](#c_actionbarhasrangerequirements) | ✓ | ✓ | ✓ | ✓ |
| [HasSpellActionButtons](#c_actionbarhasspellactionbuttons) | ✓ | ✓ | ✓ | ✓ |
| [HasTempShapeshiftActionBar](#c_actionbarhastempshapeshiftactionbar) | ✓ | ✓ | ✓ | ✓ |
| [HasVehicleActionBar](#c_actionbarhasvehicleactionbar) | ✓ | ✓ | ✓ | ✓ |
| [IsActionInRange](#c_actionbarisactioninrange) | ✓ | ✓ | ✓ | ✓ |
| [IsAssistedCombatAction](#c_actionbarisassistedcombataction) | ✓ | ✓ | ✓ | ✓ |
| [IsAttackAction](#c_actionbarisattackaction) | ✓ | ✓ | ✓ | ✓ |
| [IsAutoCastPetAction](#c_actionbarisautocastpetaction) | ✓ | ✓ | ✓ | ✓ |
| [IsAutoRepeatAction](#c_actionbarisautorepeataction) | ✓ | ✓ | ✓ | ✓ |
| [IsConsumableAction](#c_actionbarisconsumableaction) | ✓ | ✓ | ✓ | ✓ |
| [IsCurrentAction](#c_actionbariscurrentaction) | ✓ | ✓ | ✓ | ✓ |
| [IsEnabledAutoCastPetAction](#c_actionbarisenabledautocastpetaction) | ✓ | ✓ | ✓ | ✓ |
| [IsEquippedAction](#c_actionbarisequippedaction) | ✓ | ✓ | ✓ | ✓ |
| [IsEquippedGearOutfitAction](#c_actionbarisequippedgearoutfitaction) | ✓ | ✓ | ✓ | ✓ |
| [IsHarmfulAction](#c_actionbarisharmfulaction) | ✓ | ✓ | ✓ | ✓ |
| [IsHelpfulAction](#c_actionbarishelpfulaction) | ✓ | ✓ | ✓ | ✓ |
| [IsInterruptAction](#c_actionbarisinterruptaction) | ✓ | · | · | · |
| [IsItemAction](#c_actionbarisitemaction) | ✓ | ✓ | ✓ | ✓ |
| [IsMacroActionWithShowTooltip](#c_actionbarismacroactionwithshowtooltip) | ✓ | · | · | · |
| [IsOnBarOrSpecialBar](#c_actionbarisonbarorspecialbar) | ✓ | ✓ | ✓ | ✓ |
| [IsPossessBarVisible](#c_actionbarispossessbarvisible) | ✓ | ✓ | ✓ | ✓ |
| [IsStackableAction](#c_actionbarisstackableaction) | ✓ | ✓ | ✓ | ✓ |
| [IsUsableAction](#c_actionbarisusableaction) | ✓ | ✓ | ✓ | ✓ |
| [PutActionInSlot](#c_actionbarputactioninslot) | ✓ | · | · | · |
| [RegisterActionUIButton](#c_actionbarregisteractionuibutton) | ✓ | ✓ | ✓ | ✓ |
| [SetActionBarPage](#c_actionbarsetactionbarpage) | ✓ | ✓ | ✓ | ✓ |
| [ShouldOverrideBarShowHealthBar](#c_actionbarshouldoverridebarshowhealthbar) | ✓ | ✓ | ✓ | ✓ |
| [ShouldOverrideBarShowManaBar](#c_actionbarshouldoverridebarshowmanabar) | ✓ | ✓ | ✓ | ✓ |
| [ToggleAutoCastPetAction](#c_actionbartoggleautocastpetaction) | ✓ | ✓ | ✓ | ✓ |
| [UnregisterActionUIButton](#c_actionbarunregisteractionuibutton) | ✓ | ✓ | ✓ | ✓ |
| [UsesActionText](#c_actionbarusesactiontext) | ✓ | ✓ | ✓ | ✓ |

### C_ActionBar.EnableActionRangeCheck

**Versions:** all flavors `[RETM]`

```lua
C_ActionBar.EnableActionRangeCheck(actionID, enable)
```

> Used in conjunction with ActionRangeCheckUpdate to inform the UI when an action goes in or out of range with its current target.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |
| `enable` | `bool` | True if changes in range for the action should dispatch ActionRangeCheckUpdate. False if the action no longer needs the event. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.FindAssistedCombatActionButtons

**Versions:** all flavors `[RETM]`

```lua
slots = C_ActionBar.FindAssistedCombatActionButtons()
```

> Returns the list of action bar slots that contain the Assisted Combat action spell.

| Return | Type | Notes |
|---|---|---|
| `slots` | `luaIndex[]` |  |

Flags: `MayReturnNothing`

### C_ActionBar.FindFlyoutActionButtons

**Versions:** Retail `[R---]`

```lua
slots = C_ActionBar.FindFlyoutActionButtons(flyoutID)
```

| Argument | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `slots` | `luaIndex[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.FindPetActionButtons

**Versions:** all flavors `[RETM]`

```lua
slots = C_ActionBar.FindPetActionButtons(petActionID)
```

| Argument | Type | Notes |
|---|---|---|
| `petActionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `slots` | `luaIndex[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.FindSpellActionButtons

**Versions:** all flavors `[RETM]`

```lua
slots = C_ActionBar.FindSpellActionButtons(spellID)
```

> Returns the list of action bar slots that contain a specified spell.

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` | Expects a base spell, so if a spell is overridden the base ID should be provided. |

| Return | Type | Notes |
|---|---|---|
| `slots` | `luaIndex[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_ActionBar.ForceUpdateAction

**Versions:** Retail `[R---]`

```lua
C_ActionBar.ForceUpdateAction(slotID, suppressEvents)
```

> Force updates some internals for an action button slot.

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |
| `suppressEvents` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionAutocast

**Versions:** all flavors `[RETM]`

```lua
autocastAllowed, autocastEnabled = C_ActionBar.GetActionAutocast(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `autocastAllowed` | `bool` |  |
| `autocastEnabled` | `bool` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionBarPage

**Versions:** all flavors `[RETM]`

```lua
currentPage = C_ActionBar.GetActionBarPage()
```

| Return | Type | Notes |
|---|---|---|
| `currentPage` | `luaIndex` |  |

### C_ActionBar.GetActionChargeDuration

**Versions:** all flavors `[RETM]`

```lua
duration = C_ActionBar.GetActionChargeDuration(actionID)
```

> Returns a duration object describing the active recharge time for an action.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionCharges

**Versions:** all flavors `[RETM]`

```lua
chargeInfo = C_ActionBar.GetActionCharges(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `chargeInfo` | [`SpellChargeInfo`](SpellShared.md#spellchargeinfo) |  |

Flags: `RequiresValidActionSlot`, `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionCooldown

**Versions:** all flavors `[RETM]`

```lua
cooldownInfo = C_ActionBar.GetActionCooldown(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `cooldownInfo` | [`SpellCooldownInfo`](SpellShared.md#spellcooldowninfo) |  |

Flags: `RequiresValidActionSlot`, `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionCooldownDuration

**Versions:** all flavors `[RETM]`

```lua
duration = C_ActionBar.GetActionCooldownDuration(actionID, ignoreGCD)
```

> Returns a duration object describing the active cooldown duration for an action.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |
| `ignoreGCD` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionDisplayCount

**Versions:** all flavors `[RETM]`

```lua
displayCount = C_ActionBar.GetActionDisplayCount(actionID, maxDisplayCount, replacementString)
```

> Depending on the action type, return a string that is either the use count or number of charges. If value is beyond the display count parameter, returns the replacementString (defaults to '*').

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |
| `maxDisplayCount` | `number` | default `9999` |
| `replacementString` | `cstring` | default `*` |

| Return | Type | Notes |
|---|---|---|
| `displayCount` | `string` |  |

Flags: `RequiresValidActionSlot`, `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionLossOfControlCooldownDuration

**Versions:** all flavors `[RETM]`

```lua
duration = C_ActionBar.GetActionLossOfControlCooldownDuration(actionID)
```

> Returns a duration object describing the active loss of control cooldown duration for an action.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionLossOfControlCooldownInfo

**Versions:** all flavors `[RETM]`

```lua
lossOfControlInfo = C_ActionBar.GetActionLossOfControlCooldownInfo(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `lossOfControlInfo` | [`SpellLossOfControlInfo`](SpellShared.md#spelllossofcontrolinfo) |  |

Flags: `RequiresValidActionSlot`, `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionText

**Versions:** all flavors `[RETM]`

```lua
text = C_ActionBar.GetActionText(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `MayReturnNothing`, `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionTexture

**Versions:** all flavors `[RETM]`

```lua
textureFileID = C_ActionBar.GetActionTexture(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `textureFileID` | `fileID` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionUseCount

**Versions:** all flavors `[RETM]`

```lua
count = C_ActionBar.GetActionUseCount(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `RequiresValidActionSlot`, `SecretWhenCooldownsRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetBonusBarIndex

**Versions:** all flavors `[RETM]`

```lua
bonusBarIndex = C_ActionBar.GetBonusBarIndex()
```

| Return | Type | Notes |
|---|---|---|
| `bonusBarIndex` | `luaIndex` |  |

### C_ActionBar.GetBonusBarIndexForSlot

**Versions:** Retail `[R---]`

```lua
bonusBarIndex = C_ActionBar.GetBonusBarIndexForSlot(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `bonusBarIndex` | `luaIndex?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetBonusBarOffset

**Versions:** all flavors `[RETM]`

```lua
bonusBarOffset = C_ActionBar.GetBonusBarOffset()
```

| Return | Type | Notes |
|---|---|---|
| `bonusBarOffset` | `number` |  |

### C_ActionBar.GetExtraBarIndex

**Versions:** all flavors `[RETM]`

```lua
extraBarIndex = C_ActionBar.GetExtraBarIndex()
```

| Return | Type | Notes |
|---|---|---|
| `extraBarIndex` | `luaIndex` |  |

### C_ActionBar.GetItemActionOnEquipSpellID

**Versions:** all flavors `[RETM]`

```lua
onEquipSpellID = C_ActionBar.GetItemActionOnEquipSpellID(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `onEquipSpellID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetMultiCastBarIndex

**Versions:** all flavors `[RETM]`

```lua
multiCastBarIndex = C_ActionBar.GetMultiCastBarIndex()
```

| Return | Type | Notes |
|---|---|---|
| `multiCastBarIndex` | `luaIndex` |  |

### C_ActionBar.GetOverrideBarIndex

**Versions:** all flavors `[RETM]`

```lua
overrideBarIndex = C_ActionBar.GetOverrideBarIndex()
```

| Return | Type | Notes |
|---|---|---|
| `overrideBarIndex` | `luaIndex` |  |

### C_ActionBar.GetOverrideBarSkin

**Versions:** all flavors `[RETM]`

```lua
textureFileID = C_ActionBar.GetOverrideBarSkin()
```

| Return | Type | Notes |
|---|---|---|
| `textureFileID` | `fileID?` |  |

### C_ActionBar.GetPetActionPetBarIndices

**Versions:** all flavors `[RETM]`

```lua
slots = C_ActionBar.GetPetActionPetBarIndices(petActionID)
```

| Argument | Type | Notes |
|---|---|---|
| `petActionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `slots` | `luaIndex[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetProfessionQuality

**Versions:** all flavors `[RETM]`

```lua
quality = C_ActionBar.GetProfessionQuality(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `quality` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetProfessionQualityInfo

**Versions:** Retail `[R---]`

```lua
info = C_ActionBar.GetProfessionQualityInfo(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CraftingQualityInfo?`](TradeSkillUITypes.md#craftingqualityinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetSpell

**Versions:** all flavors `[RETM]`

```lua
spellID = C_ActionBar.GetSpell(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetTempShapeshiftBarIndex

**Versions:** all flavors `[RETM]`

```lua
tempShapeshiftBarIndex = C_ActionBar.GetTempShapeshiftBarIndex()
```

| Return | Type | Notes |
|---|---|---|
| `tempShapeshiftBarIndex` | `luaIndex` |  |

### C_ActionBar.GetVehicleBarIndex

**Versions:** all flavors `[RETM]`

```lua
vehicleBarIndex = C_ActionBar.GetVehicleBarIndex()
```

| Return | Type | Notes |
|---|---|---|
| `vehicleBarIndex` | `luaIndex` |  |

### C_ActionBar.HasAction

**Versions:** all flavors `[RETM]`

```lua
hasAction = C_ActionBar.HasAction(actionID)
```

> Returns true if an actionbar slot is populated with an action.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `hasAction` | `bool` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.HasAssistedCombatActionButtons

**Versions:** all flavors `[RETM]`

```lua
hasButtons = C_ActionBar.HasAssistedCombatActionButtons()
```

| Return | Type | Notes |
|---|---|---|
| `hasButtons` | `bool` |  |

### C_ActionBar.HasBonusActionBar

**Versions:** all flavors `[RETM]`

```lua
hasBonusActionBar = C_ActionBar.HasBonusActionBar()
```

| Return | Type | Notes |
|---|---|---|
| `hasBonusActionBar` | `bool` |  |

### C_ActionBar.HasExtraActionBar

**Versions:** all flavors `[RETM]`

```lua
hasExtraActionBar = C_ActionBar.HasExtraActionBar()
```

| Return | Type | Notes |
|---|---|---|
| `hasExtraActionBar` | `bool` |  |

### C_ActionBar.HasFlyoutActionButtons

**Versions:** Retail `[R---]`

```lua
hasFlyoutActionButtons = C_ActionBar.HasFlyoutActionButtons(flyoutID)
```

| Argument | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasFlyoutActionButtons` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.HasOverrideActionBar

**Versions:** all flavors `[RETM]`

```lua
hasOverrideActionBar = C_ActionBar.HasOverrideActionBar()
```

| Return | Type | Notes |
|---|---|---|
| `hasOverrideActionBar` | `bool` |  |

### C_ActionBar.HasPetActionButtons

**Versions:** all flavors `[RETM]`

```lua
hasPetActionButtons = C_ActionBar.HasPetActionButtons(petActionID)
```

| Argument | Type | Notes |
|---|---|---|
| `petActionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasPetActionButtons` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.HasPetActionPetBarIndices

**Versions:** all flavors `[RETM]`

```lua
hasPetActionPetBarIndices = C_ActionBar.HasPetActionPetBarIndices(petActionID)
```

| Argument | Type | Notes |
|---|---|---|
| `petActionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasPetActionPetBarIndices` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.HasRangeRequirements

**Versions:** all flavors `[RETM]`

```lua
hasRangeRequirements = C_ActionBar.HasRangeRequirements(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `hasRangeRequirements` | `bool` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.HasSpellActionButtons

**Versions:** all flavors `[RETM]`

```lua
hasSpellActionButtons = C_ActionBar.HasSpellActionButtons(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `hasSpellActionButtons` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ActionBar.HasTempShapeshiftActionBar

**Versions:** all flavors `[RETM]`

```lua
hasTempShapeshiftActionBar = C_ActionBar.HasTempShapeshiftActionBar()
```

| Return | Type | Notes |
|---|---|---|
| `hasTempShapeshiftActionBar` | `bool` |  |

### C_ActionBar.HasVehicleActionBar

**Versions:** all flavors `[RETM]`

```lua
hasVehicleActionBar = C_ActionBar.HasVehicleActionBar()
```

| Return | Type | Notes |
|---|---|---|
| `hasVehicleActionBar` | `bool` |  |

### C_ActionBar.IsActionInRange

**Versions:** all flavors `[RETM]`

```lua
isInRange = C_ActionBar.IsActionInRange(actionID, target?)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |
| `target` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `isInRange` | `bool?` | If nil, range cannot be determined (eg. no target is available). |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsAssistedCombatAction

**Versions:** all flavors `[RETM]`

```lua
isAssistedCombatAction = C_ActionBar.IsAssistedCombatAction(slotID)
```

> Returns whether the given action button contains the Assisted Combat action spell.

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isAssistedCombatAction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsAttackAction

**Versions:** all flavors `[RETM]`

```lua
isAttackAction = C_ActionBar.IsAttackAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isAttackAction` | `bool` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsAutoCastPetAction

**Versions:** all flavors `[RETM]`

```lua
isAutoCastPetAction = C_ActionBar.IsAutoCastPetAction(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isAutoCastPetAction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsAutoRepeatAction

**Versions:** all flavors `[RETM]`

```lua
isAutoRepeatAction = C_ActionBar.IsAutoRepeatAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isAutoRepeatAction` | `bool` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsConsumableAction

**Versions:** all flavors `[RETM]`

```lua
isConsumableAction = C_ActionBar.IsConsumableAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isConsumableAction` | `bool` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsCurrentAction

**Versions:** all flavors `[RETM]`

```lua
isCurrentAction = C_ActionBar.IsCurrentAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isCurrentAction` | `bool` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsEnabledAutoCastPetAction

**Versions:** all flavors `[RETM]`

```lua
isEnabledAutoCastPetAction = C_ActionBar.IsEnabledAutoCastPetAction(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isEnabledAutoCastPetAction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsEquippedAction

**Versions:** all flavors `[RETM]`

```lua
isEquippedAction = C_ActionBar.IsEquippedAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isEquippedAction` | `bool` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsEquippedGearOutfitAction

**Versions:** all flavors `[RETM]`

```lua
isEquippedGearOutfitAction = C_ActionBar.IsEquippedGearOutfitAction(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isEquippedGearOutfitAction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsHarmfulAction

**Versions:** all flavors `[RETM]`

```lua
isHarmful = C_ActionBar.IsHarmfulAction(actionID, useNeutral)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |
| `useNeutral` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `isHarmful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsHelpfulAction

**Versions:** all flavors `[RETM]`

```lua
isHelpful = C_ActionBar.IsHelpfulAction(actionID, useNeutral)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |
| `useNeutral` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `isHelpful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsInterruptAction

**Versions:** Retail `[R---]`

```lua
isInterruptAction = C_ActionBar.IsInterruptAction(slotID)
```

> Returns whether the given action button contains a spell that can interrupt spellcasting.

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isInterruptAction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsItemAction

**Versions:** all flavors `[RETM]`

```lua
isItemAction = C_ActionBar.IsItemAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isItemAction` | `bool` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsMacroActionWithShowTooltip

**Versions:** Retail `[R---]`

```lua
isMacroActionWithShowTooltip = C_ActionBar.IsMacroActionWithShowTooltip(actionID)
```

> Returns whether the given action button contains a macro with an explicit #showtooltip directive.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isMacroActionWithShowTooltip` | `bool` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsOnBarOrSpecialBar

**Versions:** all flavors `[RETM]`

```lua
isOnBarOrSpecialBar = C_ActionBar.IsOnBarOrSpecialBar(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isOnBarOrSpecialBar` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ActionBar.IsPossessBarVisible

**Versions:** all flavors `[RETM]`

```lua
isPossessBarVisible = C_ActionBar.IsPossessBarVisible()
```

| Return | Type | Notes |
|---|---|---|
| `isPossessBarVisible` | `bool` |  |

### C_ActionBar.IsStackableAction

**Versions:** all flavors `[RETM]`

```lua
isStackableAction = C_ActionBar.IsStackableAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isStackableAction` | `bool` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsUsableAction

**Versions:** all flavors `[RETM]`

```lua
isUsable, isLackingResources = C_ActionBar.IsUsableAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isUsable` | `bool` |  |
| `isLackingResources` | `bool` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.PutActionInSlot

**Versions:** Retail `[R---]`

```lua
C_ActionBar.PutActionInSlot(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.RegisterActionUIButton

**Versions:** all flavors `[RETM]`

```lua
C_ActionBar.RegisterActionUIButton(checkboxFrame, actionID, cooldownFrame)
```

| Argument | Type | Notes |
|---|---|---|
| `checkboxFrame` | `SimpleCheckbox` |  |
| `actionID` | `luaIndex` |  |
| `cooldownFrame` | `CooldownFrame` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.SetActionBarPage

**Versions:** all flavors `[RETM]`

```lua
C_ActionBar.SetActionBarPage(pageIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `pageIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.ShouldOverrideBarShowHealthBar

**Versions:** all flavors `[RETM]`

```lua
showHealthBar = C_ActionBar.ShouldOverrideBarShowHealthBar()
```

| Return | Type | Notes |
|---|---|---|
| `showHealthBar` | `bool` |  |

### C_ActionBar.ShouldOverrideBarShowManaBar

**Versions:** all flavors `[RETM]`

```lua
showManaBar = C_ActionBar.ShouldOverrideBarShowManaBar()
```

| Return | Type | Notes |
|---|---|---|
| `showManaBar` | `bool` |  |

### C_ActionBar.ToggleAutoCastPetAction

**Versions:** all flavors `[RETM]`

```lua
C_ActionBar.ToggleAutoCastPetAction(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.UnregisterActionUIButton

**Versions:** all flavors `[RETM]`

```lua
C_ActionBar.UnregisterActionUIButton(checkboxFrame)
```

| Argument | Type | Notes |
|---|---|---|
| `checkboxFrame` | `SimpleCheckbox` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.UsesActionText

**Versions:** all flavors `[RETM]`

```lua
usesActionText = C_ActionBar.UsesActionText(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `usesActionText` | `bool` |  |

Flags: `RequiresValidActionSlot`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ACTIONBAR_HIDEGRID](#actionbar_hidegrid) | ✓ | ✓ | ✓ | ✓ |
| [ACTIONBAR_PAGE_CHANGED](#actionbar_page_changed) | ✓ | ✓ | ✓ | ✓ |
| [ACTIONBAR_SHOWGRID](#actionbar_showgrid) | ✓ | ✓ | ✓ | ✓ |
| [ACTIONBAR_SHOW_BOTTOMLEFT](#actionbar_show_bottomleft) | ✓ | ✓ | ✓ | ✓ |
| [ACTIONBAR_SLOT_CHANGED](#actionbar_slot_changed) | ✓ | ✓ | ✓ | ✓ |
| [ACTIONBAR_UPDATE_COOLDOWN](#actionbar_update_cooldown) | ✓ | ✓ | ✓ | ✓ |
| [ACTIONBAR_UPDATE_STATE](#actionbar_update_state) | ✓ | ✓ | ✓ | ✓ |
| [ACTIONBAR_UPDATE_USABLE](#actionbar_update_usable) | ✓ | ✓ | ✓ | ✓ |
| [ACTION_RANGE_CHECK_UPDATE](#action_range_check_update) | ✓ | ✓ | ✓ | ✓ |
| [ACTION_USABLE_CHANGED](#action_usable_changed) | ✓ | ✓ | ✓ | ✓ |
| [PET_BAR_UPDATE](#pet_bar_update) | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_BONUS_ACTIONBAR](#update_bonus_actionbar) | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_EXTRA_ACTIONBAR](#update_extra_actionbar) | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_MULTI_CAST_ACTIONBAR](#update_multi_cast_actionbar) | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_OVERRIDE_ACTIONBAR](#update_override_actionbar) | ✓ | ✓ | ✓ | ✓ |

### ACTIONBAR_HIDEGRID

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### ACTIONBAR_PAGE_CHANGED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### ACTIONBAR_SHOWGRID

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### ACTIONBAR_SHOW_BOTTOMLEFT

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### ACTIONBAR_SLOT_CHANGED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

Flags: `SynchronousEvent`

### ACTIONBAR_UPDATE_COOLDOWN

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

### ACTIONBAR_UPDATE_STATE

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

### ACTIONBAR_UPDATE_USABLE

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

### ACTION_RANGE_CHECK_UPDATE

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |
| `isInRange` | `bool` | Whether or not the current target is in range of the action. Should not be used if the 'checksRange' parameter is false. |
| `checksRange` | `bool` | Can be false if a range check was not made for any reason, for example there is not a current target. |

> Used in conjunction with EnableActionRangeCheck to inform the UI when an action goes in or out of range with its current target.
Flags: `SynchronousEvent`

### ACTION_USABLE_CHANGED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `changes` | [`ActionUsableState[]`](ActionBarShared.md#actionusablestate) |  |

Flags: `SynchronousEvent`

### PET_BAR_UPDATE

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_BONUS_ACTIONBAR

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`, `UniqueEvent`

### UPDATE_EXTRA_ACTIONBAR

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

### UPDATE_MULTI_CAST_ACTIONBAR

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

### UPDATE_OVERRIDE_ACTIONBAR

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`
