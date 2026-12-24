# Global functions: U

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `UIReload` | ✓ | ✓ | · | · | · | `UIReload()` | [Blizzard docs](../api/Client.md#uireload) |
| `UnitAffectingCombat` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitAffectingCombat(unit)` | [Blizzard docs](../api/Unit.md#unitaffectingcombat) |
| `UnitAlliedRaceInfo` | ✓ | ✓ | · | · | · | `isAlliedRace, hasHeritageArmorUnlocked = UnitAlliedRaceInfo(unit)` | [Blizzard docs](../api/Unit.md#unitalliedraceinfo) |
| `UnitArmor` | ✓ | ✓ | ✓ | ✓ | ✓ | `base, effective, real, bonus = UnitArmor(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitarmor) |
| `UnitAttackBothHands` | · | · | ✓ | ✓ | ✓ | `mainBase, mainMod, offBase, offMod = UnitAttackBothHands(unit)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/U.md#unitattackbothhands) |
| `UnitAttackPower` | ✓ | ✓ | ✓ | ✓ | ✓ | `attackPower, posBuff, negBuff = UnitAttackPower(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitattackpower) |
| `UnitAttackSpeed` | ✓ | ✓ | ✓ | ✓ | ✓ | `attackSpeed, offhandAttackSpeed, rangedAttackSpeed = UnitAttackSpeed(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitattackspeed) |
| `UnitBattlePetLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitBattlePetLevel(unit)` | [Blizzard docs](../api/Unit.md#unitbattlepetlevel) |
| `UnitBattlePetSpeciesID` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitBattlePetSpeciesID(unit)` | [Blizzard docs](../api/Unit.md#unitbattlepetspeciesid) |
| `UnitBattlePetType` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitBattlePetType(unit)` | [Blizzard docs](../api/Unit.md#unitbattlepettype) |
| `UnitCanAssist` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitCanAssist(unit, target, canAssistImmunePC, canAssistUninteractable)` | [Blizzard docs](../api/Unit.md#unitcanassist) |
| `UnitCanAttack` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitCanAttack(unit, target)` | [Blizzard docs](../api/Unit.md#unitcanattack) |
| `UnitCanCooperate` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitCanCooperate(unit, target)` | [Blizzard docs](../api/Unit.md#unitcancooperate) |
| `UnitCanPetBattle` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitCanPetBattle(unit, target)` | [Blizzard docs](../api/Unit.md#unitcanpetbattle) |
| `UnitCastingDuration` | ✓ | ✓ | ✓ | ✓ | ✓ | `duration = UnitCastingDuration(unit)` | [Blizzard docs](../api/Unit.md#unitcastingduration) |
| `UnitCastingInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, displayName, textureID, startTimeMs, endTimeMs, isTradeskill, castID, notInterruptible, castingSpellID, castBarID, delayTimeMs = UnitCastingInfo(unit)` | [Blizzard docs](../api/Unit.md#unitcastinginfo) |
| `UnitChannelDuration` | ✓ | ✓ | ✓ | ✓ | ✓ | `duration = UnitChannelDuration(unit)` | [Blizzard docs](../api/Unit.md#unitchannelduration) |
| `UnitChannelInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, displayName, textureID, startTimeMs, endTimeMs, isTradeskill, notInterruptible, spellID, isEmpowered, numEmpowerStages, castBarID = UnitChannelInfo(unit)` | [Blizzard docs](../api/Unit.md#unitchannelinfo) |
| `UnitCharacterPoints` | · | · | ✓ | ✓ | ✓ | `talentPoints = UnitCharacterPoints(unit)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/U.md#unitcharacterpoints) |
| `UnitChromieTimeID` | ✓ | ✓ | · | · | · | `ID = UnitChromieTimeID(unit)` | [Blizzard docs](../api/Unit.md#unitchromietimeid) |
| `UnitClass` | ✓ | ✓ | ✓ | ✓ | ✓ | `className, classFilename, classID = UnitClass(unit)` | [Blizzard docs](../api/Unit.md#unitclass) |
| `UnitClassBase` | ✓ | ✓ | ✓ | ✓ | ✓ | `classFilename, classID = UnitClassBase(unit)` | [Blizzard docs](../api/Unit.md#unitclassbase) |
| `UnitClassFromGUID` | ✓ | ✓ | ✓ | ✓ | ✓ | `className, classFilename, classID = UnitClassFromGUID(unitGUID)` | [Blizzard docs](../api/Unit.md#unitclassfromguid) |
| `UnitClassification` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitClassification(unit)` | [Blizzard docs](../api/Unit.md#unitclassification) |
| `UnitControllingVehicle` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitControllingVehicle(unit)` | [Blizzard docs](../api/Unit.md#unitcontrollingvehicle) |
| `UnitCreatureFamily` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, id = UnitCreatureFamily(unit)` | [Blizzard docs](../api/Unit.md#unitcreaturefamily) |
| `UnitCreatureID` | ✓ | ✓ | ✓ | ✓ | ✓ | `creatureID = UnitCreatureID(unit)` | [Blizzard docs](../api/Unit.md#unitcreatureid) |
| `UnitCreatureType` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, id = UnitCreatureType(unit)` | [Blizzard docs](../api/Unit.md#unitcreaturetype) |
| `UnitDamage` | ✓ | ✓ | ✓ | ✓ | ✓ | `minDamage, maxDamage, offhandMinDamage, offhandMaxDamage, posBuff, negBuff, percent = UnitDamage(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitdamage) |
| `UnitDefense` | · | · | ✓ | ✓ | ✓ | `baseDefense, armorDefense = UnitDefense(unit);` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/U.md#unitdefense) |
| `UnitDefenseSkill` | ✓ | ✓ | · | · | · | `base, modifier = UnitDefenseSkill(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitdefenseskill) |
| `UnitDetailedThreatSituation` | ✓ | ✓ | ✓ | ✓ | ✓ | `isTanking, status, scaledPercentage, rawPercentage, rawThreat = UnitDetailedThreatSituation(unit, mobGUID)` | [Blizzard docs](../api/Unit.md#unitdetailedthreatsituation) |
| `UnitDistanceSquared` | ✓ | ✓ | ✓ | ✓ | ✓ | `distance, checkedDistance = UnitDistanceSquared(unit)` | [Blizzard docs](../api/Unit.md#unitdistancesquared) |
| `UnitEffectiveLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitEffectiveLevel(name)` | [Blizzard docs](../api/Unit.md#uniteffectivelevel) |
| `UnitEmpoweredChannelDuration` | ✓ | ✓ | ✓ | ✓ | ✓ | `duration = UnitEmpoweredChannelDuration(unit, includeHoldAtMaxTime)` | [Blizzard docs](../api/Unit.md#unitempoweredchannelduration) |
| `UnitEmpoweredStageDurations` | ✓ | ✓ | ✓ | ✓ | ✓ | `duration = UnitEmpoweredStageDurations(unit)` | [Blizzard docs](../api/Unit.md#unitempoweredstagedurations) |
| `UnitEmpoweredStagePercentages` | ✓ | ✓ | ✓ | ✓ | ✓ | `percentages = UnitEmpoweredStagePercentages(unit, includeHoldAtMaxTime)` | [Blizzard docs](../api/Unit.md#unitempoweredstagepercentages) |
| `UnitExists` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitExists(unit?)` | [Blizzard docs](../api/Unit.md#unitexists) |
| `UnitFactionGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `factionGroupTag, localized = UnitFactionGroup(unitName, checkDisplayRace)` | [Blizzard docs](../api/Unit.md#unitfactiongroup) |
| `UnitFullName` | ✓ | ✓ | ✓ | ✓ | ✓ | `unitName, unitServer = UnitFullName(unit)` | [Blizzard docs](../api/Unit.md#unitfullname) |
| `UnitGetAvailableRoles` | ✓ | ✓ | ✓ | ✓ | ✓ | `tank, healer, dps = UnitGetAvailableRoles(unit)` | [Blizzard docs](../api/UnitRole.md#unitgetavailableroles) |
| `UnitGetDetailedHealPrediction` | ✓ | ✓ | ✓ | ✓ | ✓ | `UnitGetDetailedHealPrediction(unit, healerUnit?, healPredictionCalculator)` | [Blizzard docs](../api/Unit.md#unitgetdetailedhealprediction) |
| `UnitGetIncomingHeals` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitGetIncomingHeals(unit, healerGUID?)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player")** · [Blizzard docs](../api/Unit.md#unitgetincomingheals) |
| `UnitGetTotalAbsorbs` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitGetTotalAbsorbs(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitgettotalabsorbs) |
| `UnitGetTotalHealAbsorbs` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitGetTotalHealAbsorbs(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitgettotalhealabsorbs) |
| `UnitGroupRolesAssigned` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitGroupRolesAssigned(unit?)` | [Blizzard docs](../api/Unit.md#unitgrouprolesassigned) |
| `UnitGroupRolesAssignedEnum` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitGroupRolesAssignedEnum(unit?)` | [Blizzard docs](../api/Unit.md#unitgrouprolesassignedenum) |
| `UnitGUID` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitGUID(unit)` | [Blizzard docs](../api/Unit.md#unitguid) |
| `UnitHasEffectivelyTankAura` | ✓ | ✓ | · | · | · | `result = UnitHasEffectivelyTankAura(unit?)` | [Blizzard docs](../api/Unit.md#unithaseffectivelytankaura) |
| `UnitHasIncomingResurrection` | ✓ | ✓ | ✓ | ✓ | ✓ | `isBeingResurrected = UnitHasIncomingResurrection(unit)` | Forever client 1.60.1 (71346): `UnitHasIncomingResurrection("unit")` · [wiki](https://warcraft.wiki.gg/wiki/API_UnitHasIncomingResurrection) · [Wowpedia notes](../../docs/wowpedia/U.md#unithasincomingresurrection) |
| `UnitHasLFGDeserter` | ✓ | ✓ | ✓ | ✓ | ✓ | `isDeserter = UnitHasLFGDeserter(unit)` | Forever client 1.60.1 (71346): `UnitHasLFGDeserter("unit")` · [wiki](https://warcraft.wiki.gg/wiki/API_UnitHasLFGDeserter) · [Wowpedia notes](../../docs/wowpedia/U.md#unithaslfgdeserter) |
| `UnitHasLFGRandomCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasRandomCooldown = UnitHasLFGRandomCooldown(unit)` | Forever client 1.60.1 (71346): `UnitHasLFGRandomCooldown("unit")` · [wiki](https://warcraft.wiki.gg/wiki/API_UnitHasLFGRandomCooldown) · [Wowpedia notes](../../docs/wowpedia/U.md#unithaslfgrandomcooldown) |
| `UnitHasLootInteraction` | ✓ | ✓ | · | · | · | `result = UnitHasLootInteraction(unit)` | [Blizzard docs](../api/Unit.md#unithaslootinteraction) |
| `UnitHasMouseoverHighlight` | ✓ | ✓ | · | · | · | `result = UnitHasMouseoverHighlight(unit)` | [Blizzard docs](../api/Unit.md#unithasmouseoverhighlight) |
| `UnitHasPowerType` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasPower = UnitHasPowerType(unitToken, powerType)` | [Blizzard docs](../api/Unit.md#unithaspowertype) |
| `UnitHasRelicSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitHasRelicSlot(unit)` | [Blizzard docs](../api/Unit.md#unithasrelicslot) |
| `UnitHasVehiclePlayerFrameUI` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitHasVehiclePlayerFrameUI(unit?)` | [Blizzard docs](../api/Unit.md#unithasvehicleplayerframeui) |
| `UnitHasVehicleUI` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitHasVehicleUI(unit?)` | [Blizzard docs](../api/Unit.md#unithasvehicleui) |
| `UnitHealth` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitHealth(unit, usePredicted)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unithealth) |
| `UnitHealthMax` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitHealthMax(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("target")** · [Blizzard docs](../api/Unit.md#unithealthmax) |
| `UnitHealthMissing` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitHealthMissing(unit, usePredicted)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unithealthmissing) |
| `UnitHealthPercent` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitHealthPercent(unit, usePredicted, curve?)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unithealthpercent) |
| `UnitHonor` | ✓ | ✓ | · | · | · | `result = UnitHonor(unit)` | [Blizzard docs](../api/Unit.md#unithonor) |
| `UnitHonorLevel` | ✓ | ✓ | · | · | · | `result = UnitHonorLevel(unit)` | [Blizzard docs](../api/Unit.md#unithonorlevel) |
| `UnitHonorMax` | ✓ | ✓ | · | · | · | `result = UnitHonorMax(unit)` | [Blizzard docs](../api/Unit.md#unithonormax) |
| `UnitHPPerStamina` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitHPPerStamina(unit)` | [Blizzard docs](../api/Unit.md#unithpperstamina) |
| `UnitIgnoresVehicleComboPoints` | · | · | ✓ | ✓ | ✓ | `if ( not UnitIgnoresVehicleComboPoints(self.unit) ) then` | inferred from Blizzard UI (Era `Blizzard_UnitFrame/Classic/ComboFrame.lua:46`) · [wiki](https://warcraft.wiki.gg/wiki/API_UnitIgnoresVehicleComboPoints) |
| `UnitInAnyGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitInAnyGroup(unit?, partyIndex?)` | [Blizzard docs](../api/Unit.md#unitinanygroup) |
| `UnitInBattleground` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitInBattleground(unit?, partyIndex?)` | [Blizzard docs](../api/Unit.md#unitinbattleground) |
| `UnitInOtherParty` | ✓ | ✓ | ✓ | ✓ | ✓ | `inOtherParty = UnitInOtherParty(unit)` | [Blizzard docs](../api/Unit.md#unitinotherparty) |
| `UnitInParty` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitInParty(unit?, partyIndex?)` | [Blizzard docs](../api/Unit.md#unitinparty) |
| `UnitInPartyIsAI` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitInPartyIsAI(unit?)` | [Blizzard docs](../api/Unit.md#unitinpartyisai) |
| `UnitInPartyShard` | ✓ | ✓ | · | · | · | `inPartyShard = UnitInPartyShard(unit)` | [Blizzard docs](../api/Unit.md#unitinpartyshard) |
| `UnitInPhase` | · | · | ✓ | ✓ | ✓ | `inPhase = UnitInPhase(unit)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/U.md#unitinphase) |
| `UnitInRaid` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitInRaid(unit?, partyIndex?)` | [Blizzard docs](../api/Unit.md#unitinraid) |
| `UnitInRange` | ✓ | ✓ | ✓ | ✓ | ✓ | `inRange, checkedRange = UnitInRange(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitinrange) |
| `UnitInSubgroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitInSubgroup(unit?, partyIndex?)` | [Blizzard docs](../api/Unit.md#unitinsubgroup) |
| `UnitInVehicle` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitInVehicle(unit)` | [Blizzard docs](../api/Unit.md#unitinvehicle) |
| `UnitInVehicleControlSeat` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitInVehicleControlSeat(unit?)` | [Blizzard docs](../api/Unit.md#unitinvehiclecontrolseat) |
| `UnitInVehicleHidesPetFrame` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitInVehicleHidesPetFrame(unit?)` | [Blizzard docs](../api/Unit.md#unitinvehiclehidespetframe) |
| `UnitIsAFK` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsAFK(unit)` | [Blizzard docs](../api/Unit.md#unitisafk) |
| `UnitIsBattlePet` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsBattlePet(unit)` | [Blizzard docs](../api/Unit.md#unitisbattlepet) |
| `UnitIsBattlePetCompanion` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsBattlePetCompanion(unit)` | [Blizzard docs](../api/Unit.md#unitisbattlepetcompanion) |
| `UnitIsBossMob` | ✓ | ✓ | · | · | · | `result = UnitIsBossMob(unit)` | [Blizzard docs](../api/Unit.md#unitisbossmob) |
| `UnitIsCharmed` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsCharmed(unit?)` | [Blizzard docs](../api/Unit.md#unitischarmed) |
| `UnitIsCivilian` | · | · | ✓ | ✓ | ✓ | `isCivilian = UnitIsCivilian(unit)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/U.md#unitiscivilian) |
| `UnitIsConnected` | ✓ | ✓ | ✓ | ✓ | ✓ | `isConnected = UnitIsConnected(unit)` | [Blizzard docs](../api/Unit.md#unitisconnected) |
| `UnitIsControlling` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsControlling(unit)` | [Blizzard docs](../api/Unit.md#unitiscontrolling) |
| `UnitIsCorpse` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsCorpse(unit?)` | [Blizzard docs](../api/Unit.md#unitiscorpse) |
| `UnitIsDead` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsDead(unit)` | [Blizzard docs](../api/Unit.md#unitisdead) |
| `UnitIsDeadOrGhost` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsDeadOrGhost(unit)` | [Blizzard docs](../api/Unit.md#unitisdeadorghost) |
| `UnitIsDND` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsDND(unit)` | [Blizzard docs](../api/Unit.md#unitisdnd) |
| `UnitIsEnemy` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsEnemy(unit, target)` | [Blizzard docs](../api/Unit.md#unitisenemy) |
| `UnitIsFeignDeath` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsFeignDeath(unit)` | [Blizzard docs](../api/Unit.md#unitisfeigndeath) |
| `UnitIsFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsFriend(unit, target)` | [Blizzard docs](../api/Unit.md#unitisfriend) |
| `UnitIsGameObject` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsGameObject(unit?)` | [Blizzard docs](../api/Unit.md#unitisgameobject) |
| `UnitIsGhost` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsGhost(unit)` | [Blizzard docs](../api/Unit.md#unitisghost) |
| `UnitIsGroupAssistant` | ✓ | ✓ | ✓ | ✓ | ✓ | `isAssistant = UnitIsGroupAssistant(unit)` | [Blizzard docs](../api/Unit.md#unitisgroupassistant) |
| `UnitIsGroupLeader` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLeader = UnitIsGroupLeader(unit, partyCategory?)` | [Blizzard docs](../api/Unit.md#unitisgroupleader) |
| `UnitIsHumanPlayer` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsHumanPlayer(unit?, partyIndex?)` | [Blizzard docs](../api/Unit.md#unitishumanplayer) |
| `UnitIsInInteractRange` | ✓ | ✓ | · | · | · | `result = UnitIsInInteractRange(unit)` | [Blizzard docs](../api/Unit.md#unitisininteractrange) |
| `UnitIsInMyGuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsInMyGuild(unit)` | [Blizzard docs](../api/Unit.md#unitisinmyguild) |
| `UnitIsInteractable` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsInteractable(unit?)` | [Blizzard docs](../api/Unit.md#unitisinteractable) |
| `UnitIsLieutenant` | ✓ | ✓ | · | · | · | `result = UnitIsLieutenant(unit)` | [Blizzard docs](../api/Unit.md#unitislieutenant) |
| `UnitIsMercenary` | ✓ | ✓ | · | · | · | `result = UnitIsMercenary(name)` | [Blizzard docs](../api/Unit.md#unitismercenary) |
| `UnitIsMinion` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsMinion(unit)` | [Blizzard docs](../api/Unit.md#unitisminion) |
| `UnitIsNPCAsPlayer` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsNPCAsPlayer(unit?)` | [Blizzard docs](../api/Unit.md#unitisnpcasplayer) |
| `UnitIsOtherPlayersBattlePet` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsOtherPlayersBattlePet(unit?)` | [Blizzard docs](../api/Unit.md#unitisotherplayersbattlepet) |
| `UnitIsOtherPlayersPet` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsOtherPlayersPet(unit?)` | [Blizzard docs](../api/Unit.md#unitisotherplayerspet) |
| `UnitIsOwnerOrControllerOfUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | `unitIsOwnerOrControllerOfUnit = UnitIsOwnerOrControllerOfUnit(controllingUnit, controlledUnit)` | [Blizzard docs](../api/Unit.md#unitisownerorcontrollerofunit) |
| `UnitIsPlayer` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsPlayer(unit?, partyIndex?)` | [Blizzard docs](../api/Unit.md#unitisplayer) |
| `UnitIsPlayerControlledOrGroupMember` | ✓ | ✓ | · | · | · | `result = UnitIsPlayerControlledOrGroupMember(unit)` | [Blizzard docs](../api/Unit.md#unitisplayercontrolledorgroupmember) |
| `UnitIsPossessed` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsPossessed(unit?)` | [Blizzard docs](../api/Unit.md#unitispossessed) |
| `UnitIsPVP` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsPVP(unit)` | [Blizzard docs](../api/Unit.md#unitispvp) |
| `UnitIsPVPFreeForAll` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsPVPFreeForAll(unit)` | [Blizzard docs](../api/Unit.md#unitispvpfreeforall) |
| `UnitIsPVPSanctuary` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsPVPSanctuary(unit?)` | [Blizzard docs](../api/Unit.md#unitispvpsanctuary) |
| `UnitIsQuestBoss` | ✓ | ✓ | · | · | · | `result = UnitIsQuestBoss(unit)` | [Blizzard docs](../api/Unit.md#unitisquestboss) |
| `UnitIsRaidOfficer` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsRaidOfficer(unit?)` | [Blizzard docs](../api/Unit.md#unitisraidofficer) |
| `UnitIsSameServer` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsSameServer(unitName)` | [Blizzard docs](../api/Unit.md#unitissameserver) |
| `UnitIsTapDenied` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsTapDenied(unit)` | [Blizzard docs](../api/Unit.md#unitistapdenied) |
| `UnitIsTrivial` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsTrivial(unit)` | [Blizzard docs](../api/Unit.md#unitistrivial) |
| `UnitIsUnconscious` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsUnconscious(unit)` | [Blizzard docs](../api/Unit.md#unitisunconscious) |
| `UnitIsUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsUnit(unit1, unit2)` | [Blizzard docs](../api/Unit.md#unitisunit) |
| `UnitIsVisible` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsVisible(unit?)` | [Blizzard docs](../api/Unit.md#unitisvisible) |
| `UnitIsWildBattlePet` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitIsWildBattlePet(unit)` | [Blizzard docs](../api/Unit.md#unitiswildbattlepet) |
| `UnitLeadsAnyGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLeader = UnitLeadsAnyGroup(unit)` | [Blizzard docs](../api/Unit.md#unitleadsanygroup) |
| `UnitLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitLevel(name)` | [Blizzard docs](../api/Unit.md#unitlevel) |
| `UnitName` | ✓ | ✓ | ✓ | ✓ | ✓ | `unitName, unitServer = UnitName(unit)` | [Blizzard docs](../api/Unit.md#unitname) |
| `UnitNameFromGUID` | ✓ | ✓ | · | · | · | `unitName, unitServer = UnitNameFromGUID(unitGUID)` | [Blizzard docs](../api/Unit.md#unitnamefromguid) |
| `UnitNameplateShowsWidgetsOnly` | ✓ | ✓ | ✓ | ✓ | ✓ | `nameplateShowsWidgetsOnly = UnitNameplateShowsWidgetsOnly(unit)` | [Blizzard docs](../api/Unit.md#unitnameplateshowswidgetsonly) |
| `UnitNameUnmodified` | ✓ | ✓ | ✓ | ✓ | ✓ | `unitName, unitServer = UnitNameUnmodified(unit)` | [Blizzard docs](../api/Unit.md#unitnameunmodified) |
| `UnitNumPowerBarTimers` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitNumPowerBarTimers(unit)` | [Blizzard docs](../api/Unit.md#unitnumpowerbartimers) |
| `UnitOnTaxi` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitOnTaxi(unit)` | [Blizzard docs](../api/Unit.md#unitontaxi) |
| `UnitOwnerGUID` | ✓ | ✓ | ✓ | ✓ | ✓ | `ownerGUID = UnitOwnerGUID(unit)` | [Blizzard docs](../api/Unit.md#unitownerguid) |
| `UnitPartialPower` | ✓ | ✓ | ✓ | ✓ | ✓ | `partialPower = UnitPartialPower(unitToken, powerType?, unmodified)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player"); returned a secret value in combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitpartialpower) |
| `UnitPercentHealthFromGUID` | ✓ | ✓ | ✓ | ✓ | ✓ | `percentHealth = UnitPercentHealthFromGUID(unitGUID)` | [Blizzard docs](../api/Unit.md#unitpercenthealthfromguid) |
| `UnitPhaseReason` | ✓ | ✓ | ✓ | ✓ | ✓ | `reason = UnitPhaseReason(unit)` | [Blizzard docs](../api/Unit.md#unitphasereason) |
| `UnitPlayerControlled` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitPlayerControlled(unit?)` | [Blizzard docs](../api/Unit.md#unitplayercontrolled) |
| `UnitPlayerOrPetInParty` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitPlayerOrPetInParty(unit?, partyIndex?)` | [Blizzard docs](../api/Unit.md#unitplayerorpetinparty) |
| `UnitPlayerOrPetInRaid` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitPlayerOrPetInRaid(unit?, partyIndex?)` | [Blizzard docs](../api/Unit.md#unitplayerorpetinraid) |
| `UnitPosition` | ✓ | ✓ | ✓ | ✓ | ✓ | `positionX, positionY, positionZ, mapID = UnitPosition(unit)` | [Blizzard docs](../api/Unit.md#unitposition) |
| `UnitPower` | ✓ | ✓ | ✓ | ✓ | ✓ | `power = UnitPower(unitToken, powerType?, unmodified)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player"); returned a secret value in combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitpower) |
| `UnitPowerBarID` | ✓ | ✓ | ✓ | ✓ | ✓ | `barID = UnitPowerBarID(unitToken)` | [Blizzard docs](../api/Unit.md#unitpowerbarid) |
| `UnitPowerBarTimerInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `duration, expiration, barID, auraID = UnitPowerBarTimerInfo(unit, index)` | [Blizzard docs](../api/Unit.md#unitpowerbartimerinfo) |
| `UnitPowerDisplayMod` | ✓ | ✓ | ✓ | ✓ | ✓ | `displayMod = UnitPowerDisplayMod(powerType)` | [Blizzard docs](../api/Unit.md#unitpowerdisplaymod) |
| `UnitPowerMax` | ✓ | ✓ | ✓ | ✓ | ✓ | `maxPower = UnitPowerMax(unitToken, powerType?, unmodified)` | **Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("target")** · [Blizzard docs](../api/Unit.md#unitpowermax) |
| `UnitPowerMissing` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitPowerMissing(unitToken, powerType?, unmodified)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player"); returned a secret value in combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitpowermissing) |
| `UnitPowerPercent` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitPowerPercent(unitToken, powerType?, unmodified, curve?)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player"); returned a secret value in combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitpowerpercent) |
| `UnitPowerType` | ✓ | ✓ | ✓ | ✓ | ✓ | `powerType, powerTypeToken, rgbX, rgbY, rgbZ = UnitPowerType(unit, index)` | [Blizzard docs](../api/Unit.md#unitpowertype) |
| `UnitPvpClassification` | ✓ | ✓ | ✓ | ✓ | ✓ | `classification = UnitPvpClassification(unit)` | [Blizzard docs](../api/Unit.md#unitpvpclassification) |
| `UnitPVPName` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitPVPName(unit)` | [Blizzard docs](../api/Unit.md#unitpvpname) |
| `UnitPVPRank` | · | · | ✓ | ✓ | ✓ | `rankID = UnitPVPRank(unit)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/U.md#unitpvprank) |
| `UnitQuestTrivialLevelRange` | ✓ | ✓ | · | · | · | `levelRange = UnitQuestTrivialLevelRange(unit)` | [Blizzard docs](../api/Unit.md#unitquesttriviallevelrange) |
| `UnitQuestTrivialLevelRangeScaling` | ✓ | ✓ | · | · | · | `levelRange = UnitQuestTrivialLevelRangeScaling(unit)` | [Blizzard docs](../api/Unit.md#unitquesttriviallevelrangescaling) |
| `UnitRace` | ✓ | ✓ | ✓ | ✓ | ✓ | `localizedRaceName, englishRaceName, raceID = UnitRace(unit)` | [Blizzard docs](../api/Unit.md#unitrace) |
| `UnitRangedAttack` | · | · | ✓ | ✓ | ✓ | `base, modifier = UnitRangedAttack(unit)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/U.md#unitrangedattack) |
| `UnitRangedAttackPower` | ✓ | ✓ | ✓ | ✓ | ✓ | `attackPower, posBuff, negBuff = UnitRangedAttackPower(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitrangedattackpower) |
| `UnitRangedDamage` | ✓ | ✓ | ✓ | ✓ | ✓ | `speed, minDamage, maxDamage, posBuff, negBuff, percent = UnitRangedDamage(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitrangeddamage) |
| `UnitReaction` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitReaction(unit, target)` | [Blizzard docs](../api/Unit.md#unitreaction) |
| `UnitRealmRelationship` | ✓ | ✓ | ✓ | ✓ | ✓ | `realmRelationship = UnitRealmRelationship(unit)` | [Blizzard docs](../api/Unit.md#unitrealmrelationship) |
| `UnitResistance` | ✓ | ✓ | ✓ | ✓ | ✓ | `baseResistance, realResistance, effectiveResistance, bonusResistance = UnitResistance(unit, damageClass)` | [Blizzard docs](../api/Unit.md#unitresistance) |
| `UnitSelectionColor` | ✓ | ✓ | ✓ | ✓ | ✓ | `resultR, resultG, resultB, resultA = UnitSelectionColor(unit, useExtendedColors)` | [Blizzard docs](../api/Unit.md#unitselectioncolor) |
| `UnitSelectionType` | ✓ | ✓ | · | · | · | `result = UnitSelectionType(unit, useExtendedColors)` | [Blizzard docs](../api/Unit.md#unitselectiontype) |
| `UnitSetRole` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitSetRole(unit, roleStr?)` | [Blizzard docs](../api/UnitRole.md#unitsetrole) |
| `UnitSetRoleEnum` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitSetRoleEnum(unit, role?)` | [Blizzard docs](../api/UnitRole.md#unitsetroleenum) |
| `UnitSex` | ✓ | ✓ | ✓ | ✓ | ✓ | `sex = UnitSex(unit)` | [Blizzard docs](../api/Unit.md#unitsex) |
| `UnitSexBase` | ✓ | ✓ | ✓ | ✓ | ✓ | `sex = UnitSexBase(unit)` | [Blizzard docs](../api/Unit.md#unitsexbase) |
| `UnitShouldDisplayName` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitShouldDisplayName(unit)` | [Blizzard docs](../api/Unit.md#unitshoulddisplayname) |
| `UnitShouldDisplaySpellTargetName` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitShouldDisplaySpellTargetName(unit)` | [Blizzard docs](../api/Unit.md#unitshoulddisplayspelltargetname) |
| `UnitSpellHaste` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitSpellHaste(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitspellhaste) |
| `UnitSpellTargetClass` | ✓ | ✓ | ✓ | ✓ | ✓ | `classFilename = UnitSpellTargetClass(unit)` | [Blizzard docs](../api/Unit.md#unitspelltargetclass) |
| `UnitSpellTargetName` | ✓ | ✓ | ✓ | ✓ | ✓ | `targetName = UnitSpellTargetName(unit)` | [Blizzard docs](../api/Unit.md#unitspelltargetname) |
| `UnitStagger` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitStagger(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("target")** · [Blizzard docs](../api/Unit.md#unitstagger) |
| `UnitStat` | ✓ | ✓ | ✓ | ✓ | ✓ | `currentStat, effectiveStat, statPositiveBuff, statNegativeBuff = UnitStat(unit, index)` | [Blizzard docs](../api/Unit.md#unitstat) |
| `UnitSwitchToVehicleSeat` | ✓ | ✓ | ✓ | ✓ | ✓ | `UnitSwitchToVehicleSeat(unit, virtualSeatIndex)` | [Blizzard docs](../api/Unit.md#unitswitchtovehicleseat) |
| `UnitTargetsVehicleInRaidUI` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitTargetsVehicleInRaidUI(unit?)` | [Blizzard docs](../api/Unit.md#unittargetsvehicleinraidui) |
| `UnitThreatLeadSituation` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitThreatLeadSituation(unit, mobGUID)` | [Blizzard docs](../api/Unit.md#unitthreatleadsituation) |
| `UnitThreatPercentageOfLead` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitThreatPercentageOfLead(unit, mobGUID)` | **Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitthreatpercentageoflead) |
| `UnitThreatSituation` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitThreatSituation(unit, mobGUID?)` | [Blizzard docs](../api/Unit.md#unitthreatsituation) |
| `UnitTokenFromGUID` | ✓ | ✓ | ✓ | ✓ | ✓ | `unitToken = UnitTokenFromGUID(unitGUID)` | [Blizzard docs](../api/Unit.md#unittokenfromguid) |
| `UnitTreatAsPlayerForDisplay` | ✓ | ✓ | ✓ | ✓ | ✓ | `treatAsPlayer = UnitTreatAsPlayerForDisplay(unit)` | [Blizzard docs](../api/Unit.md#unittreatasplayerfordisplay) |
| `UnitTrialBankedLevels` | ✓ | ✓ | ✓ | ✓ | ✓ | `bankedLevels, xpIntoCurrentLevel, xpForNextLevel = UnitTrialBankedLevels(unit)` | [Blizzard docs](../api/Unit.md#unittrialbankedlevels) |
| `UnitTrialXP` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitTrialXP(unit)` | [Blizzard docs](../api/Unit.md#unittrialxp) |
| `UnitUsesAmmo` | ✓ | ✓ | · | · | · | `result = UnitUsesAmmo(unit)` | [Blizzard docs](../api/Unit.md#unitusesammo) |
| `UnitUsingVehicle` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitUsingVehicle(unit)` | [Blizzard docs](../api/Unit.md#unitusingvehicle) |
| `UnitVehicleSeatCount` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitVehicleSeatCount(unit)` | [Blizzard docs](../api/Unit.md#unitvehicleseatcount) |
| `UnitVehicleSeatInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `controlType, occupantName, serverName, ejectable, canSwitchSeats = UnitVehicleSeatInfo(unit, virtualSeatIndex)` | [Blizzard docs](../api/Unit.md#unitvehicleseatinfo) |
| `UnitVehicleSkin` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitVehicleSkin(unit?)` | [Blizzard docs](../api/Unit.md#unitvehicleskin) |
| `UnitVehicleSkinType` | · | · | ✓ | ✓ | ✓ | `PlayerFrame_ToVehicleArt(self, UnitVehicleSkinType("player"));` | inferred from Blizzard UI (Era `Blizzard_UnitFrame/Classic/PlayerFrame.lua:322`) · [wiki](https://warcraft.wiki.gg/wiki/API_UnitVehicleSkinType) |
| `UnitWeaponAttackPower` | ✓ | ✓ | · | · | · | `mainHandWeaponAttackPower, offHandWeaponAttackPower, rangedWeaponAttackPower = UnitWeaponAttackPower(unit)` | **Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target")** · [Blizzard docs](../api/Unit.md#unitweaponattackpower) |
| `UnitWidgetSet` | ✓ | ✓ | ✓ | ✓ | ✓ | `uiWidgetSet = UnitWidgetSet(unit)` | [Blizzard docs](../api/Unit.md#unitwidgetset) |
| `UnitXP` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitXP(unit)` | [Blizzard docs](../api/Unit.md#unitxp) |
| `UnitXPMax` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = UnitXPMax(unit)` | [Blizzard docs](../api/Unit.md#unitxpmax) |
| `UnlearnSpecialization` | ✓ | ✓ | ✓ | ✓ | ✓ | `UnlearnSpecialization(specIndex, isPet)` | Forever client 1.60.1 (71346): `UnlearnSpecialization(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_UnlearnSpecialization) |
| `UnmuteSoundFile` | ✓ | ✓ | ✓ | ✓ | ✓ | `UnmuteSoundFile(sound)` | Forever client 1.60.1 (71346): `UnmuteSoundFile("soundFile" or fileDataID)` · [wiki](https://warcraft.wiki.gg/wiki/API_UnmuteSoundFile) · [Wowpedia notes](../../docs/wowpedia/U.md#unmutesoundfile) |
| `UnregisterEventCallback` | ✓ | ✓ | ✓ | ✓ | ✓ | `UnregisterEventCallback(eventName, callback)` | [Blizzard docs](../api/FrameScript.md#unregistereventcallback) |
| `UnregisterUnitEventCallback` | ✓ | ✓ | ✓ | ✓ | ✓ | `UnregisterUnitEventCallback(eventName, callback, unit)` | [Blizzard docs](../api/FrameScript.md#unregisteruniteventcallback) |
| `UpdateAddOnCPUUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `UpdateAddOnCPUUsage()` | [Blizzard docs](../api/PerformanceScript.md#updateaddoncpuusage) |
| `UpdateAddOnMemoryUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `UpdateAddOnMemoryUsage()` | [Blizzard docs](../api/PerformanceScript.md#updateaddonmemoryusage) |
| `UpdateInventoryAlertStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `UpdateInventoryAlertStatus()` | [wiki](https://warcraft.wiki.gg/wiki/API_UpdateInventoryAlertStatus) |
| `UpdateWarGamesList` | ✓ | ✓ | ✓ | ✓ | ✓ | `UpdateWarGamesList()` | [wiki](https://warcraft.wiki.gg/wiki/API_UpdateWarGamesList) |
| `UpdateWindow` | ✓ | ✓ | ✓ | ✓ | ✓ | `UpdateWindow()` | [Blizzard docs](../api/Client.md#updatewindow) |
| `UseAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `UseAction(slot, checkCursor?, onSelf?)` | Forever client 1.60.1 (71346): `UseAction(slot, [, target] [, button] [, isKeyPress])` · [wiki](https://warcraft.wiki.gg/wiki/API_UseAction) · [Wowpedia notes](../../docs/wowpedia/U.md#useaction) |
| `UseInventoryItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `UseInventoryItem(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_UseInventoryItem) · [Wowpedia notes](../../docs/wowpedia/U.md#useinventoryitem) |
| `UseQuestLogSpecialItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `UseQuestLogSpecialItem(index)` | Forever client 1.60.1 (71346): `UseQuestLogSpecialItem(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_UseQuestLogSpecialItem) |
| `UseToy` | ✓ | ✓ | ✓ | ✓ | ✓ | `UseToy(itemId)` | Forever client 1.60.1 (71346): `UseToy(itemID)` · [wiki](https://warcraft.wiki.gg/wiki/API_UseToy) · [Wowpedia notes](../../docs/wowpedia/U.md#usetoy) |
| `UseToyByName` | ✓ | ✓ | ✓ | ✓ | ✓ | `UseToyByName(name)` | Forever client 1.60.1 (71346): `UseToyByName(toyName)` · [wiki](https://warcraft.wiki.gg/wiki/API_UseToyByName) · [Wowpedia notes](../../docs/wowpedia/U.md#usetoybyname) |
| `UseWorldMapActionButtonSpellOnQuest` | ✓ | ✓ | · | · | · | `UseWorldMapActionButtonSpellOnQuest()` | **Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon** · Forever client 1.60.1 (71346): `UseWorldMapActionButtonSpellOnQuest(questID)` · [wiki](https://warcraft.wiki.gg/wiki/API_UseWorldMapActionButtonSpellOnQuest) |
