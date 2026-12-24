# Global functions: P

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `PartialPlayTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = PartialPlayTime()` | [Blizzard docs](../api/PlayerScript.md#partialplaytime) |
| `PartyLFGStartBackfill` | ✓ | ✓ | ✓ | ✓ | ✓ | `PartyLFGStartBackfill()` | [wiki](https://warcraft.wiki.gg/wiki/API_PartyLFGStartBackfill) |
| `pcallwithenv` | ✓ | ✓ | ✓ | ✓ | ✓ | `ok = pcallwithenv(func, env)` | Forever client 1.60.1 (71346): `success, ... = pcallwithenv(f, env, [args...])` · [wiki](https://warcraft.wiki.gg/wiki/API_pcallwithenv) · [Wowpedia notes](../../docs/wowpedia/P.md#pcallwithenv) |
| `PetAbandon` | · | · | ✓ | ✓ | ✓ | `PetAbandon()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/P.md#petabandon) |
| `PetAggressiveMode` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetAggressiveMode()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetAggressiveMode) · [Wowpedia notes](../../docs/wowpedia/P.md#petaggressivemode) |
| `PetAttack` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetAttack()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetAttack) · [Wowpedia notes](../../docs/wowpedia/P.md#petattack) |
| `PetCanBeAbandoned` | ✓ | ✓ | ✓ | ✓ | ✓ | `canAbandon = PetCanBeAbandoned()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetCanBeAbandoned) · [Wowpedia notes](../../docs/wowpedia/P.md#petcanbeabandoned) |
| `PetCanBeDismissed` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetCanBeDismissed()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetCanBeDismissed) |
| `PetCanBeRenamed` | · | · | ✓ | ✓ | ✓ | `canRename = PetCanBeRenamed()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/P.md#petcanberenamed) |
| `PetDefensiveAssistMode` | ✓ | ✓ | · | · | · | `PetDefensiveAssistMode()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetDefensiveAssistMode) · [Wowpedia notes](../../docs/wowpedia/P.md#petdefensiveassistmode) |
| `PetDefensiveMode` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetDefensiveMode()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetDefensiveMode) · [Wowpedia notes](../../docs/wowpedia/P.md#petdefensivemode) |
| `PetDismiss` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetDismiss()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetDismiss) · [Wowpedia notes](../../docs/wowpedia/P.md#petdismiss) |
| `PetFollow` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetFollow()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetFollow) · [Wowpedia notes](../../docs/wowpedia/P.md#petfollow) |
| `PetHasActionBar` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasActionBar = PetHasActionBar()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetHasActionBar) · [Wowpedia notes](../../docs/wowpedia/P.md#pethasactionbar) |
| `PetHasSpellbook` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetHasSpellbook()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetHasSpellbook) |
| `PetMoveTo` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetMoveTo(target)` | [wiki](https://warcraft.wiki.gg/wiki/API_PetMoveTo) |
| `PetPassiveMode` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetPassiveMode()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetPassiveMode) · [Wowpedia notes](../../docs/wowpedia/P.md#petpassivemode) |
| `PetRename` | · | · | ✓ | ✓ | ✓ | `PetRename(name)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/P.md#petrename) |
| `PetStopAttack` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetStopAttack()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetStopAttack) · [Wowpedia notes](../../docs/wowpedia/P.md#petstopattack) |
| `PetUsesPetFrame` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetUsesPetFrame()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetUsesPetFrame) |
| `PetWait` | ✓ | ✓ | ✓ | ✓ | ✓ | `PetWait()` | [wiki](https://warcraft.wiki.gg/wiki/API_PetWait) · [Wowpedia notes](../../docs/wowpedia/P.md#petwait) |
| `PickupAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupAction(slot)` | Forever client 1.60.1 (71346): `PickupAction(slot)` · [wiki](https://warcraft.wiki.gg/wiki/API_PickupAction) · [Wowpedia notes](../../docs/wowpedia/P.md#pickupaction) |
| `PickupBagFromSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupBagFromSlot(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupBagFromSlot) · [Wowpedia notes](../../docs/wowpedia/P.md#pickupbagfromslot) |
| `PickupCompanion` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupCompanion(type, index)` | Forever client 1.60.1 (71346): `PickupCompanion(type, index)` · [wiki](https://warcraft.wiki.gg/wiki/API_PickupCompanion) · [Wowpedia notes](../../docs/wowpedia/P.md#pickupcompanion) |
| `PickupCurrency` | · | · | ✓ | ✓ | ✓ | `PickupCurrency(type)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/P.md#pickupcurrency) |
| `PickupGuildBankItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupGuildBankItem(tab, slot)` | Forever client 1.60.1 (71346): `PickupGuildBankItem(tab, slot)` · [wiki](https://warcraft.wiki.gg/wiki/API_PickupGuildBankItem) |
| `PickupGuildBankMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupGuildBankMoney(money)` | Forever client 1.60.1 (71346): `PickupGuildBankMoney(amount)` · [wiki](https://warcraft.wiki.gg/wiki/API_PickupGuildBankMoney) |
| `PickupInventoryItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupInventoryItem(slotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupInventoryItem) · [Wowpedia notes](../../docs/wowpedia/P.md#pickupinventoryitem) |
| `PickupMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupMacro(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupMacro) · [Wowpedia notes](../../docs/wowpedia/P.md#pickupmacro) |
| `PickupMerchantItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupMerchantItem(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupMerchantItem) · [Wowpedia notes](../../docs/wowpedia/P.md#pickupmerchantitem) |
| `PickupPetAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupPetAction(petActionSlot)` | Forever client 1.60.1 (71346): `PickupPetAction(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_PickupPetAction) · [Wowpedia notes](../../docs/wowpedia/P.md#pickuppetaction) |
| `PickupPetSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupPetSpell(spellID)` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupPetSpell) · [Wowpedia notes](../../docs/wowpedia/P.md#pickuppetspell) |
| `PickupPlayerMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupPlayerMoney(amount)` | [Blizzard docs](../api/GameCursor.md#pickupplayermoney) |
| `PickupPvpTalent` | ✓ | ✓ | · | · | · | `PickupPvpTalent()` | [wiki](https://warcraft.wiki.gg/wiki/API_PickupPvpTalent) |
| `PickupSpell` | · | · | ✓ | ✓ | ✓ | `PickupSpell(spellID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/P.md#pickupspell) |
| `PickupSpellBookItem` | · | · | ✓ | ✓ | ✓ | `PickupSpellBookItem(spellName or index, bookType)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/P.md#pickupspellbookitem) |
| `PickupStablePet` | · | · | ✓ | ✓ | ✓ | `PickupStablePet(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/P.md#pickupstablepet) |
| `PickupTalent` | ✓ | ✓ | ✓ | ✓ | ✓ | `PickupTalent(talentID)` | Forever client 1.60.1 (71346): `PickupTalent(talentID)` · [wiki](https://warcraft.wiki.gg/wiki/API_PickupTalent) |
| `PitchDownStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `PitchDownStart()` | [wiki](https://warcraft.wiki.gg/wiki/API_PitchDownStart) |
| `PitchDownStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `PitchDownStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_PitchDownStop) |
| `PitchUpStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `PitchUpStart()` | [wiki](https://warcraft.wiki.gg/wiki/API_PitchUpStart) |
| `PitchUpStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `PitchUpStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_PitchUpStop) |
| `PlaceAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `PlaceAction(slot)` | Forever client 1.60.1 (71346): `PlaceAction(slot)` · [wiki](https://warcraft.wiki.gg/wiki/API_PlaceAction) · [Wowpedia notes](../../docs/wowpedia/P.md#placeaction) |
| `PlaceAuctionBid` | · | · | ✓ | ✓ | ✓ | `PlaceAuctionBid(type, index, bid)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/P.md#placeauctionbid) |
| `PlaceGlyphInSocket` | · | · | · | · | ✓ | `OnAccept = function(dialog, data) PlaceGlyphInSocket(data.id); end,` | inferred from Blizzard UI (Forever `Blizzard_StaticPopup_Game/Cata/StaticPopupGlyphs.lua:31`) · [wiki](https://warcraft.wiki.gg/wiki/API_PlaceGlyphInSocket) |
| `PlaceRaidMarker` | ✓ | ✓ | ✓ | ✓ | ✓ | `PlaceRaidMarker(index, token?)` | **Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon** · [Blizzard docs](../api/RaidMarkers.md#placeraidmarker) |
| `PlatformIsHandheld` | ✓ | ✓ | · | · | · | `isHandheld = PlatformIsHandheld()` | [Blizzard docs](../api/Client.md#platformishandheld) |
| `PlayAutoAcceptQuestSound` | ✓ | ✓ | · | · | · | `PlayAutoAcceptQuestSound()` | [wiki](https://warcraft.wiki.gg/wiki/API_PlayAutoAcceptQuestSound) |
| `PlayerCanTeleport` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = PlayerCanTeleport()` | [Blizzard docs](../api/PlayerScript.md#playercanteleport) |
| `PlayerEffectiveAttackPower` | ✓ | ✓ | ✓ | ✓ | ✓ | `mainHandAttackPower, offHandAttackPower, rangedAttackPower, baseAttackPower, baseRangedAttackPower = PlayerEffectiveAttackPower()` | [Blizzard docs](../api/PlayerScript.md#playereffectiveattackpower) |
| `PlayerGetTimerunningSeasonID` | ✓ | ✓ | · | · | · | `timerunningSeasonID = PlayerGetTimerunningSeasonID()` | [Blizzard docs](../api/PlayerScript.md#playergettimerunningseasonid) |
| `PlayerHasToy` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasToy = PlayerHasToy(itemId)` | Forever client 1.60.1 (71346): `PlayerHasToy(itemID)` · [wiki](https://warcraft.wiki.gg/wiki/API_PlayerHasToy) · [Wowpedia notes](../../docs/wowpedia/P.md#playerhastoy) |
| `PlayerIsInCombat` | ✓ | ✓ | ✓ | ✓ | ✓ | `playerIsInCombat = PlayerIsInCombat()` | [Blizzard docs](../api/PlayerScript.md#playerisincombat) |
| `PlayerIsPVPInactive` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = PlayerIsPVPInactive(unit)` | [Blizzard docs](../api/Unit.md#playerispvpinactive) |
| `PlayerIsSpellTarget` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = PlayerIsSpellTarget(unit)` | [Blizzard docs](../api/Unit.md#playerisspelltarget) |
| `PlayerIsTimerunning` | ✓ | ✓ | ✓ | ✓ | ✓ | `playerIsTimerunning = PlayerIsTimerunning()` | [Blizzard docs](../api/PlayerScript.md#playeristimerunning) |
| `PlayerVehicleHasComboPoints` | ✓ | ✓ | · | · | · | `vehicleHasComboPoints = PlayerVehicleHasComboPoints()` | [Blizzard docs](../api/Unit.md#playervehiclehascombopoints) |
| `PlayMusic` | ✓ | ✓ | ✓ | ✓ | ✓ | `willPlay = PlayMusic(sound)` | Forever client 1.60.1 (71346): `PlayMusic("musicfile" or fileDataID)` · [wiki](https://warcraft.wiki.gg/wiki/API_PlayMusic) · [Wowpedia notes](../../docs/wowpedia/P.md#playmusic) |
| `PlaySound` | ✓ | ✓ | ✓ | ✓ | ✓ | `willPlay, soundHandle = PlaySound(soundKitID, channel?, forceNoDuplicates?, runFinishCallback?)` | [wiki](https://warcraft.wiki.gg/wiki/API_PlaySound) · [Wowpedia notes](../../docs/wowpedia/P.md#playsound) |
| `PlaySoundFile` | ✓ | ✓ | ✓ | ✓ | ✓ | `willPlay, soundHandle = PlaySoundFile(sound, channel?)` | Forever client 1.60.1 (71346): `PlaySoundFile("soundFile" or soundFileID, optional["SFX","Music","Ambience" or "Master"])` · [wiki](https://warcraft.wiki.gg/wiki/API_PlaySoundFile) · [Wowpedia notes](../../docs/wowpedia/P.md#playsoundfile) |
| `PortGraveyard` | ✓ | ✓ | ✓ | ✓ | ✓ | `PortGraveyard()` | [Blizzard docs](../api/PlayerScript.md#portgraveyard) |
| `PostAuction` | · | · | ✓ | ✓ | ✓ | `PostAuction(minBid, buyoutPrice, runTime, stackSize, numStacks)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/P.md#postauction) |
| `PreloadMovie` | ✓ | ✓ | ✓ | ✓ | ✓ | `PreloadMovie(movieId)` | [Blizzard docs](../api/Movie.md#preloadmovie) |
| `PrevView` | ✓ | ✓ | ✓ | ✓ | ✓ | `PrevView()` | [wiki](https://warcraft.wiki.gg/wiki/API_PrevView) |
| `ProcessExceptionClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `ProcessExceptionClient(description)` | Forever client 1.60.1 (71346): `ProcessExceptionClient(description, summary, luaFramesToSkip)` · [wiki](https://warcraft.wiki.gg/wiki/API_ProcessExceptionClient) · [Wowpedia notes](../../docs/wowpedia/P.md#processexceptionclient) |
| `ProcessQuestLogRewardFactions` | ✓ | ✓ | · | · | · | `ProcessQuestLogRewardFactions()` | [wiki](https://warcraft.wiki.gg/wiki/API_ProcessQuestLogRewardFactions) |
| `PurchaseSlot` | · | · | ✓ | ✓ | ✓ | `PurchaseSlot();` | inferred from Blizzard UI (Forever `Blizzard_StaticPopup_Game/GameDialogDefs.lua:698`) · [wiki](https://warcraft.wiki.gg/wiki/API_PurchaseSlot) |
| `PutItemInBackpack` | ✓ | ✓ | ✓ | ✓ | ✓ | `PutItemInBackpack()` | [wiki](https://warcraft.wiki.gg/wiki/API_PutItemInBackpack) · [Wowpedia notes](../../docs/wowpedia/P.md#putiteminbackpack) |
| `PutItemInBag` | ✓ | ✓ | ✓ | ✓ | ✓ | `hadItem = PutItemInBag(inventoryID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_PutItemInBag) · [Wowpedia notes](../../docs/wowpedia/P.md#putiteminbag) |
