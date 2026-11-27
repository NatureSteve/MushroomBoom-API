# Global functions: P

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `PartialPlayTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = PartialPlayTime()` | [Blizzard docs](../api/PlayerScript.md#partialplaytime) |
| `PartyLFGStartBackfill` | ✓ | ✓ | ✓ | ✓ | ✓ | `PartyLFGStartBackfill()` | [wiki](https://warcraft.wiki.gg/wiki/API_PartyLFGStartBackfill) |
| `pcallwithenv` | ✓ | ✓ | ✓ | ✓ | ✓ | `ok = pcallwithenv(func, env)` | [wiki](https://warcraft.wiki.gg/wiki/API_pcallwithenv) |
| `PetAbandon` | · | · | ✓ | ✓ | ✓ | `PetAbandon();` | inferred from Blizzard UI (Era `Blizzard_StaticPopup_Game/Classic/GameDialogDefs.lua:745`) · [wiki](https://warcraft.wiki.gg/wiki/API_PetAbandon) |
| `PetAggressiveMode` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetAggressiveMode()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetAggressiveMode) |
| `PetAttack` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetAttack()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetAttack) |
| `PetCanBeAbandoned` | ✓ | ✓ | ✓ | ✓ | ✓ | `canAbandon = PetCanBeAbandoned()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetCanBeAbandoned) |
| `PetCanBeDismissed` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetCanBeDismissed()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetCanBeDismissed) |
| `PetCanBeRenamed` | · | · | ✓ | ✓ | ✓ | `return PetCanBeAbandoned() and PetCanBeRenamed();` | inferred from Blizzard UI (Forever `Blizzard_UnitPopupShared/UnitPopupSharedButtonMixins.lua:1164`) · [wiki](https://warcraft.wiki.gg/wiki/API_PetCanBeRenamed) |
| `PetDefensiveAssistMode` | ✓ | ✓ | · | · | · | `PetDefensiveAssistMode()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetDefensiveAssistMode) |
| `PetDefensiveMode` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetDefensiveMode()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetDefensiveMode) |
| `PetDismiss` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetDismiss()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetDismiss) |
| `PetFollow` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetFollow()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetFollow) |
| `PetHasActionBar` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasActionBar = PetHasActionBar()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetHasActionBar) |
| `PetHasSpellbook` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetHasSpellbook()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetHasSpellbook) |
| `PetMoveTo` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetMoveTo(target)` | [wiki](https://warcraft.wiki.gg/wiki/API_PetMoveTo) |
| `PetPassiveMode` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetPassiveMode()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetPassiveMode) |
| `PetRename` | · | · | ✓ | ✓ | ✓ | `PetRename(data);` | inferred from Blizzard UI (Era `Blizzard_StaticPopup_Game/Classic/GameDialogDefs.lua:281`) · [wiki](https://warcraft.wiki.gg/wiki/API_PetRename) |
| `PetStopAttack` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetStopAttack()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetStopAttack) |
| `PetUsesPetFrame` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetUsesPetFrame()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetUsesPetFrame) |
| `PetWait` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetWait()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetWait) |
| `PickupAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupAction(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupAction) |
| `PickupBagFromSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupBagFromSlot(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupBagFromSlot) |
| `PickupCompanion` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupCompanion(type, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupCompanion) |
| `PickupCurrency` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_PickupCurrency) |
| `PickupGuildBankItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupGuildBankItem(tab, slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupGuildBankItem) |
| `PickupGuildBankMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupGuildBankMoney(money)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupGuildBankMoney) |
| `PickupInventoryItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupInventoryItem(slotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupInventoryItem) |
| `PickupMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupMacro(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupMacro) |
| `PickupMerchantItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupMerchantItem(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupMerchantItem) |
| `PickupPetAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupPetAction(petActionSlot)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupPetAction) |
| `PickupPetSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupPetSpell(spellID)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupPetSpell) |
| `PickupPlayerMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupPlayerMoney(amount)` | [Blizzard docs](../api/GameCursor.md#pickupplayermoney) |
| `PickupPvpTalent` | ✓ | ✓ | · | · | · | `PickupPvpTalent()` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupPvpTalent) |
| `PickupSpell` | · | · | ✓ | ✓ | ✓ | `PickupSpell(spellID/name) = C_Spell.PickupSpell(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:84`) · [wiki](https://warcraft.wiki.gg/wiki/API_PickupSpell) |
| `PickupSpellBookItem` | · | · | ✓ | ✓ | ✓ | `PickupSpellBookItem(index, bookType) = C_SpellBook.PickupSpellBookItem(index, spellBank)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:85`) · [wiki](https://warcraft.wiki.gg/wiki/API_PickupSpellBookItem) |
| `PickupStablePet` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_PickupStablePet) |
| `PickupTalent` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupTalent(talentID)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupTalent) |
| `PitchDownStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `PitchDownStart()` | [wiki](https://warcraft.wiki.gg/wiki/API_PitchDownStart) |
| `PitchDownStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `PitchDownStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_PitchDownStop) |
| `PitchUpStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `PitchUpStart()` | [wiki](https://warcraft.wiki.gg/wiki/API_PitchUpStart) |
| `PitchUpStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `PitchUpStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_PitchUpStop) |
| `PlaceAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `PlaceAction(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_PlaceAction) |
| `PlaceAuctionBid` | · | · | ✓ | ✓ | ✓ | `PlaceAuctionBid(AuctionFrame.type, GetSelectedAuctionItem(AuctionFrame.type), AuctionFrame.buyoutPrice);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:173`) · [wiki](https://warcraft.wiki.gg/wiki/API_PlaceAuctionBid) |
| `PlaceGlyphInSocket` | · | · | · | · | ✓ | `OnAccept = function(dialog, data) PlaceGlyphInSocket(data.id); end,` | inferred from Blizzard UI (Forever `Blizzard_StaticPopup_Game/Cata/StaticPopupGlyphs.lua:31`) · [wiki](https://warcraft.wiki.gg/wiki/API_PlaceGlyphInSocket) |
| `PlaceRaidMarker` | ✓ | ✓ | ✓ | ✓ | ✓ | `PlaceRaidMarker(index, token?)` | [Blizzard docs](../api/RaidMarkers.md#placeraidmarker) |
| `PlatformIsHandheld` | ✓ | · | · | · | · | `isHandheld = PlatformIsHandheld()` | [Blizzard docs](../api/Client.md#platformishandheld) |
| `PlayAutoAcceptQuestSound` | ✓ | ✓ | · | · | · | `PlayAutoAcceptQuestSound()` | [wiki](https://warcraft.wiki.gg/wiki/API_PlayAutoAcceptQuestSound) |
| `PlayerCanTeleport` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = PlayerCanTeleport()` | [Blizzard docs](../api/PlayerScript.md#playercanteleport) |
| `PlayerEffectiveAttackPower` | ✓ | ✓ | ✓ | ✓ | ✓ | `mainHandAttackPower, offHandAttackPower, rangedAttackPower, baseAttackPower, baseRangedAttackPower = PlayerEffectiveAttackPower()` | [Blizzard docs](../api/PlayerScript.md#playereffectiveattackpower) |
| `PlayerGetTimerunningSeasonID` | ✓ | ✓ | · | · | · | `timerunningSeasonID = PlayerGetTimerunningSeasonID()` | [Blizzard docs](../api/PlayerScript.md#playergettimerunningseasonid) |
| `PlayerHasToy` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasToy = PlayerHasToy(itemId)` | [wiki](https://warcraft.wiki.gg/wiki/API_PlayerHasToy) |
| `PlayerIsInCombat` | ✓ | ✓ | ✓ | ✓ | ✓ | `playerIsInCombat = PlayerIsInCombat()` | [Blizzard docs](../api/PlayerScript.md#playerisincombat) |
| `PlayerIsPVPInactive` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = PlayerIsPVPInactive(unit)` | [Blizzard docs](../api/Unit.md#playerispvpinactive) |
| `PlayerIsSpellTarget` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = PlayerIsSpellTarget(unit)` | [Blizzard docs](../api/Unit.md#playerisspelltarget) |
| `PlayerIsTimerunning` | ✓ | ✓ | ✓ | ✓ | ✓ | `playerIsTimerunning = PlayerIsTimerunning()` | [Blizzard docs](../api/PlayerScript.md#playeristimerunning) |
| `PlayerVehicleHasComboPoints` | ✓ | ✓ | · | · | · | `vehicleHasComboPoints = PlayerVehicleHasComboPoints()` | [Blizzard docs](../api/Unit.md#playervehiclehascombopoints) |
| `PlayMusic` | ✓ | ✓ | ✓ | ✓ | ✓ | `willPlay = PlayMusic(sound)` | [wiki](https://warcraft.wiki.gg/wiki/API_PlayMusic) |
| `PlaySound` | ✓ | ✓ | ✓ | ✓ | ✓ | `willPlay, soundHandle = PlaySound(soundKitID, channel?, forceNoDuplicates?, runFinishCallback?)` | [wiki](https://warcraft.wiki.gg/wiki/API_PlaySound) |
| `PlaySoundFile` | ✓ | ✓ | ✓ | ✓ | ✓ | `willPlay, soundHandle = PlaySoundFile(sound, channel?)` | [wiki](https://warcraft.wiki.gg/wiki/API_PlaySoundFile) |
| `PortGraveyard` | ✓ | ✓ | ✓ | ✓ | ✓ | `PortGraveyard()` | [Blizzard docs](../api/PlayerScript.md#portgraveyard) |
| `PostAuction` | · | · | ✓ | ✓ | ✓ | `if PostAuction(...) then` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:2319`) · [wiki](https://warcraft.wiki.gg/wiki/API_PostAuction) |
| `PreloadMovie` | ✓ | ✓ | ✓ | ✓ | ✓ | `PreloadMovie(movieId)` | [Blizzard docs](../api/Movie.md#preloadmovie) |
| `PrevView` | ✓ | ✓ | ✓ | ✓ | ✓ | `PrevView()` | [wiki](https://warcraft.wiki.gg/wiki/API_PrevView) |
| `ProcessExceptionClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `ProcessExceptionClient(description)` | [wiki](https://warcraft.wiki.gg/wiki/API_ProcessExceptionClient) |
| `ProcessQuestLogRewardFactions` | ✓ | ✓ | · | · | · | `ProcessQuestLogRewardFactions()` | [wiki](https://warcraft.wiki.gg/wiki/API_ProcessQuestLogRewardFactions) |
| `PurchaseSlot` | · | · | ✓ | ✓ | ✓ | `PurchaseSlot();` | inferred from Blizzard UI (Forever `Blizzard_StaticPopup_Game/GameDialogDefs.lua:698`) · [wiki](https://warcraft.wiki.gg/wiki/API_PurchaseSlot) |
| `PutItemInBackpack` | ✓ | ✓ | ✓ | ✓ | ✓ | `PutItemInBackpack()` | [wiki](https://warcraft.wiki.gg/wiki/API_PutItemInBackpack) |
| `PutItemInBag` | ✓ | ✓ | ✓ | ✓ | ✓ | `hadItem = PutItemInBag(inventoryID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_PutItemInBag) |
