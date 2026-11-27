# GameTooltip

- **Present in:** all flavors
- **Inherits:** [Frame](Frame.md)

| Method | Forever | Retail | Era | TBC | MoP | Signature |
|---|---|---|---|---|---|---|
| `AddAtlas` | ✓ | ✓ | · | · | · |  |
| `AddDoubleLine` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `AddFontStrings` | ✓ | ✓ | ✓ | ✓ | ✓ | [`GameTooltip:AddFontStrings(leftFontString, rightFontString)`](../api/Widget_FrameAPITooltip.md#addfontstrings) |
| `AddLine` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `AddSpellByID` | · | · | ✓ | ✓ | ✓ |  |
| `AddTexture` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `AdvanceSecondaryCompareItem` | · | · | ✓ | ✓ | ✓ |  |
| `AppendText` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `ClearLines` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `ClearPadding` | ✓ | ✓ | · | · | · | [`GameTooltip:ClearPadding()`](../api/Widget_FrameAPITooltip.md#clearpadding) |
| `CopyTooltip` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `FadeOut` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `GetAnchorType` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `GetCustomLineSpacing` | ✓ | ✓ | · | · | · |  |
| `GetItem` | · | · | ✓ | ✓ | ✓ |  |
| `GetLeftLine` | ✓ | ✓ | ✓ | ✓ | ✓ | [`leftFontString = GameTooltip:GetLeftLine(line)`](../api/Widget_FrameAPITooltip.md#getleftline) |
| `GetMinimumWidth` | ✓ | ✓ | ✓ | ✓ | ✓ | [`width, forced = GameTooltip:GetMinimumWidth()`](../api/Widget_FrameAPITooltip.md#getminimumwidth) |
| `GetOwner` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `GetPadding` | ✓ | ✓ | ✓ | ✓ | ✓ | [`right, bottom, left, top = GameTooltip:GetPadding()`](../api/Widget_FrameAPITooltip.md#getpadding) |
| `GetRightLine` | ✓ | ✓ | ✓ | ✓ | ✓ | [`rightFontString = GameTooltip:GetRightLine(line)`](../api/Widget_FrameAPITooltip.md#getrightline) |
| `GetSpell` | · | · | ✓ | ✓ | ✓ |  |
| `GetUnit` | · | · | ✓ | ✓ | ✓ |  |
| `IsEquippedItem` | · | · | ✓ | ✓ | ✓ |  |
| `IsOwned` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `IsUnit` | · | · | ✓ | ✓ | ✓ |  |
| `NumLines` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `ResetSecondaryCompareItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetAchievementByID` | · | · | ✓ | ✓ | ✓ |  |
| `SetAction` | · | · | ✓ | ✓ | ✓ |  |
| `SetAllowShowWithNoLines` | ✓ | ✓ | · | · | · |  |
| `SetAnchorType` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `SetAuctionItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetAuctionSellItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetBackpackToken` | · | · | ✓ | ✓ | ✓ |  |
| `SetBagItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetBagItemChild` | · | · | ✓ | ✓ | ✓ |  |
| `SetBuybackItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetCompanionPet` | · | · | · | · | ✓ |  |
| `SetCompareItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetCraftItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetCraftSpell` | · | · | ✓ | ✓ | ✓ |  |
| `SetCurrencyByID` | · | · | ✓ | ✓ | ✓ |  |
| `SetCurrencyToken` | · | · | ✓ | ✓ | ✓ |  |
| `SetCurrencyTokenByID` | · | · | ✓ | ✓ | ✓ |  |
| `SetCustomLineSpacing` | ✓ | ✓ | · | · | · |  |
| `SetCustomWordWrapMinWidth` | ✓ | ✓ | · | · | · |  |
| `SetEngravingRune` | · | · | ✓ | ✓ | ✓ |  |
| `SetEquipmentSet` | · | · | ✓ | ✓ | ✓ |  |
| `SetExistingSocketGem` | · | · | ✓ | ✓ | ✓ |  |
| `SetFrameStack` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `SetGlyph` | · | · | · | · | ✓ |  |
| `SetGlyphByID` | · | · | · | · | ✓ |  |
| `SetGuildBankItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetHeirloomByItemID` | · | · | ✓ | ✓ | ✓ |  |
| `SetHyperlink` | · | · | ✓ | ✓ | ✓ |  |
| `SetInboxItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetInstanceLockEncountersComplete` | · | · | ✓ | ✓ | ✓ |  |
| `SetInventoryItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetInventoryItemByID` | · | · | ✓ | ✓ | ✓ |  |
| `SetItemByID` | · | · | ✓ | ✓ | ✓ |  |
| `SetItemKey` | · | · | ✓ | ✓ | ✓ |  |
| `SetLFGDungeonReward` | · | · | ✓ | ✓ | ✓ |  |
| `SetLFGDungeonShortageReward` | · | · | ✓ | ✓ | ✓ |  |
| `SetLootCurrency` | · | · | ✓ | ✓ | ✓ |  |
| `SetLootItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetLootRollItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetMerchantCostItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetMerchantItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetMinimumWidth` | ✓ | ✓ | ✓ | ✓ | ✓ | [`GameTooltip:SetMinimumWidth(width, force)`](../api/Widget_FrameAPITooltip.md#setminimumwidth) |
| `SetMountBySpellID` | · | · | · | · | ✓ |  |
| `SetObjectTooltipPosition` | ✓ | ✓ | · | · | · |  |
| `SetOutfit` | · | · | ✓ | ✓ | ✓ |  |
| `SetOwner` | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `SetPadding` | ✓ | ✓ | ✓ | ✓ | ✓ | [`GameTooltip:SetPadding(right, bottom, left?, top?)`](../api/Widget_FrameAPITooltip.md#setpadding) |
| `SetPetAction` | · | · | ✓ | ✓ | ✓ |  |
| `SetPossession` | · | · | ✓ | ✓ | ✓ |  |
| `SetQuestCurrency` | · | · | ✓ | ✓ | ✓ |  |
| `SetQuestItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetQuestLogCurrency` | · | · | ✓ | ✓ | ✓ |  |
| `SetQuestLogItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetQuestLogSpecialItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetReforgeItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetSendMailItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetShapeshift` | · | · | ✓ | ✓ | ✓ |  |
| `SetShrinkToFitWrapped` | ✓ | ✓ | · | · | · |  |
| `SetSocketGem` | · | · | ✓ | ✓ | ✓ |  |
| `SetSocketedItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetSpellBookItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetSpellByID` | · | · | ✓ | ✓ | ✓ |  |
| `SetTalent` | · | · | ✓ | ✓ | ✓ |  |
| `SetText` | ✓ | ✓ | ✓ | ✓ | ✓ | [`GameTooltip:SetText(text, colorR, colorG, colorB, alpha, wrap)`](../api/Widget_FrameAPITooltip.md#settext) |
| `SetTotem` | · | · | ✓ | ✓ | ✓ |  |
| `SetToyByItemID` | · | · | ✓ | ✓ | ✓ |  |
| `SetTrackingSpell` | · | · | ✓ | ✓ | ✓ |  |
| `SetTradePlayerItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetTradeSkillItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetTradeTargetItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetTrainerService` | · | · | ✓ | ✓ | ✓ |  |
| `SetTransmogrifyItem` | · | · | ✓ | ✓ | ✓ |  |
| `SetUnit` | · | · | ✓ | ✓ | ✓ | [`success = GameTooltip:SetUnit(unit, blend, useNativeForm?)`](../api/Widget_FrameAPICharacterModelBase.md#setunit) |
| `SetUnitAura` | · | · | ✓ | ✓ | ✓ |  |
| `SetUnitAuraByAuraInstanceID` | · | · | ✓ | ✓ | ✓ |  |
| `SetUnitBuff` | · | · | ✓ | ✓ | ✓ |  |
| `SetUnitBuffByAuraInstanceID` | · | · | ✓ | ✓ | ✓ |  |
| `SetUnitDebuff` | · | · | ✓ | ✓ | ✓ |  |
| `SetUnitDebuffByAuraInstanceID` | · | · | ✓ | ✓ | ✓ |  |
| `SetUpgradeItem` | · | · | ✓ | ✓ | ✓ |  |
