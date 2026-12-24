# Unit

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Unit
- **Source file(s):** `UnitDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanEjectPassengerFromSeat](#canejectpassengerfromseat) | ✓ | ✓ | · | · | · |
| [CanSwitchVehicleSeat](#canswitchvehicleseat) | ✓ | ✓ | · | · | · |
| [ClosestGameObjectPosition](#closestgameobjectposition) | ✓ | ✓ | · | · | · |
| [ClosestUnitPosition](#closestunitposition) | ✓ | ✓ | · | · | · |
| [CreateUnitHealPredictionCalculator](#createunithealpredictioncalculator) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EjectPassengerFromSeat](#ejectpassengerfromseat) | ✓ | ✓ | · | · | · |
| [GetComboPoints](#getcombopoints) | ✓ | ✓ | · | · | · |
| [GetNegativeCorruptionEffectInfo](#getnegativecorruptioneffectinfo) | ✓ | ✓ | · | · | · |
| [GetUnitChargedPowerPoints](#getunitchargedpowerpoints) | ✓ | ✓ | · | · | · |
| [GetUnitEmpowerHoldAtMaxTime](#getunitempowerholdatmaxtime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitEmpowerMinHoldTime](#getunitempowerminholdtime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitEmpowerStageDuration](#getunitempowerstageduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitHealthModifier](#getunithealthmodifier) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitMaxHealthModifier](#getunitmaxhealthmodifier) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitPowerBarInfo](#getunitpowerbarinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitPowerBarInfoByID](#getunitpowerbarinfobyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitPowerBarStrings](#getunitpowerbarstrings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitPowerBarStringsByID](#getunitpowerbarstringsbyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitPowerBarTextureInfo](#getunitpowerbartextureinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitPowerBarTextureInfoByID](#getunitpowerbartextureinfobyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitPowerModifier](#getunitpowermodifier) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitSpeed](#getunitspeed) | ✓ | ✓ | · | · | · |
| [GetUnitTotalModifiedMaxHealthPercent](#getunittotalmodifiedmaxhealthpercent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetVehicleUIIndicator](#getvehicleuiindicator) | ✓ | ✓ | · | · | · |
| [GetVehicleUIIndicatorSeat](#getvehicleuiindicatorseat) | ✓ | ✓ | · | · | · |
| [IsFalling](#isfalling) | ✓ | ✓ | · | · | · |
| [IsFlying](#isflying) | ✓ | ✓ | · | · | · |
| [IsPlayerInGuildFromGUID](#isplayeringuildfromguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSubmerged](#issubmerged) | ✓ | ✓ | · | · | · |
| [IsSwimming](#isswimming) | ✓ | ✓ | · | · | · |
| [IsUnitModelReadyForUI](#isunitmodelreadyforui) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerIsPVPInactive](#playerispvpinactive) | ✓ | ✓ | · | · | · |
| [PlayerIsSpellTarget](#playerisspelltarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerVehicleHasComboPoints](#playervehiclehascombopoints) | ✓ | ✓ | · | · | · |
| [RegionalUniqueNamesEnabled](#regionaluniquenamesenabled) | ✓ | ✓ | · | · | · |
| [ReportPlayerIsPVPAFK](#reportplayerispvpafk) | ✓ | ✓ | · | · | · |
| [ResistancePercent](#resistancepercent) | ✓ | ✓ | · | · | · |
| [SetPortraitTexture](#setportraittexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPortraitTextureFromCreatureDisplayID](#setportraittexturefromcreaturedisplayid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUnitCursorTexture](#setunitcursortexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldKnowUnitHealth](#shouldknowunithealth) | · | · | ✓ | ✓ | ✓ |
| [UnitAffectingCombat](#unitaffectingcombat) | ✓ | ✓ | · | · | · |
| [UnitAlliedRaceInfo](#unitalliedraceinfo) | ✓ | ✓ | · | · | · |
| [UnitArmor](#unitarmor) | ✓ | ✓ | · | · | · |
| [UnitAttackPower](#unitattackpower) | ✓ | ✓ | · | · | · |
| [UnitAttackSpeed](#unitattackspeed) | ✓ | ✓ | · | · | · |
| [UnitBattlePetLevel](#unitbattlepetlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitBattlePetSpeciesID](#unitbattlepetspeciesid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitBattlePetType](#unitbattlepettype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitCanAssist](#unitcanassist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitCanAttack](#unitcanattack) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitCanCooperate](#unitcancooperate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitCanPetBattle](#unitcanpetbattle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitCastingDuration](#unitcastingduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitCastingInfo](#unitcastinginfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitChannelDuration](#unitchannelduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitChannelInfo](#unitchannelinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitChromieTimeID](#unitchromietimeid) | ✓ | ✓ | · | · | · |
| [UnitClass](#unitclass) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitClassBase](#unitclassbase) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitClassFromGUID](#unitclassfromguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitClassification](#unitclassification) | ✓ | ✓ | · | · | · |
| [UnitControllingVehicle](#unitcontrollingvehicle) | ✓ | ✓ | · | · | · |
| [UnitCreatureFamily](#unitcreaturefamily) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitCreatureID](#unitcreatureid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitCreatureType](#unitcreaturetype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitDamage](#unitdamage) | ✓ | ✓ | · | · | · |
| [UnitDefenseSkill](#unitdefenseskill) | ✓ | ✓ | · | · | · |
| [UnitDetailedThreatSituation](#unitdetailedthreatsituation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitDistanceSquared](#unitdistancesquared) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitEffectiveLevel](#uniteffectivelevel) | ✓ | ✓ | · | · | · |
| [UnitEmpoweredChannelDuration](#unitempoweredchannelduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitEmpoweredStageDurations](#unitempoweredstagedurations) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitEmpoweredStagePercentages](#unitempoweredstagepercentages) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitExists](#unitexists) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitFactionGroup](#unitfactiongroup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitFullName](#unitfullname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitGUID](#unitguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitGetDetailedHealPrediction](#unitgetdetailedhealprediction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitGetIncomingHeals](#unitgetincomingheals) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitGetTotalAbsorbs](#unitgettotalabsorbs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitGetTotalHealAbsorbs](#unitgettotalhealabsorbs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitGroupRolesAssigned](#unitgrouprolesassigned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitGroupRolesAssignedEnum](#unitgrouprolesassignedenum) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitHPPerStamina](#unithpperstamina) | ✓ | ✓ | · | · | · |
| [UnitHasEffectivelyTankAura](#unithaseffectivelytankaura) | ✓ | ✓ | · | · | · |
| [UnitHasLootInteraction](#unithaslootinteraction) | ✓ | ✓ | · | · | · |
| [UnitHasMouseoverHighlight](#unithasmouseoverhighlight) | ✓ | ✓ | · | · | · |
| [UnitHasPowerType](#unithaspowertype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitHasRelicSlot](#unithasrelicslot) | ✓ | ✓ | · | · | · |
| [UnitHasVehiclePlayerFrameUI](#unithasvehicleplayerframeui) | ✓ | ✓ | · | · | · |
| [UnitHasVehicleUI](#unithasvehicleui) | ✓ | ✓ | · | · | · |
| [UnitHealth](#unithealth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitHealthMax](#unithealthmax) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitHealthMissing](#unithealthmissing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitHealthPercent](#unithealthpercent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitHonor](#unithonor) | ✓ | ✓ | · | · | · |
| [UnitHonorLevel](#unithonorlevel) | ✓ | ✓ | · | · | · |
| [UnitHonorMax](#unithonormax) | ✓ | ✓ | · | · | · |
| [UnitInAnyGroup](#unitinanygroup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitInBattleground](#unitinbattleground) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitInOtherParty](#unitinotherparty) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitInParty](#unitinparty) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitInPartyIsAI](#unitinpartyisai) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitInPartyShard](#unitinpartyshard) | ✓ | ✓ | · | · | · |
| [UnitInRaid](#unitinraid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitInRange](#unitinrange) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitInSubgroup](#unitinsubgroup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitInVehicle](#unitinvehicle) | ✓ | ✓ | · | · | · |
| [UnitInVehicleControlSeat](#unitinvehiclecontrolseat) | ✓ | ✓ | · | · | · |
| [UnitInVehicleHidesPetFrame](#unitinvehiclehidespetframe) | ✓ | ✓ | · | · | · |
| [UnitIsAFK](#unitisafk) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsBattlePet](#unitisbattlepet) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsBattlePetCompanion](#unitisbattlepetcompanion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsBossMob](#unitisbossmob) | ✓ | ✓ | · | · | · |
| [UnitIsCharmed](#unitischarmed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsConnected](#unitisconnected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsControlling](#unitiscontrolling) | ✓ | ✓ | · | · | · |
| [UnitIsCorpse](#unitiscorpse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsDND](#unitisdnd) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsDead](#unitisdead) | ✓ | ✓ | · | · | · |
| [UnitIsDeadOrGhost](#unitisdeadorghost) | ✓ | ✓ | · | · | · |
| [UnitIsEnemy](#unitisenemy) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsFeignDeath](#unitisfeigndeath) | ✓ | ✓ | · | · | · |
| [UnitIsFriend](#unitisfriend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsGameObject](#unitisgameobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsGhost](#unitisghost) | ✓ | ✓ | · | · | · |
| [UnitIsGroupAssistant](#unitisgroupassistant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsGroupLeader](#unitisgroupleader) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsHumanPlayer](#unitishumanplayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsInInteractRange](#unitisininteractrange) | ✓ | ✓ | · | · | · |
| [UnitIsInMyGuild](#unitisinmyguild) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsInteractable](#unitisinteractable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsLieutenant](#unitislieutenant) | ✓ | ✓ | · | · | · |
| [UnitIsMercenary](#unitismercenary) | ✓ | ✓ | · | · | · |
| [UnitIsMinion](#unitisminion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsNPCAsPlayer](#unitisnpcasplayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsOtherPlayersBattlePet](#unitisotherplayersbattlepet) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsOtherPlayersPet](#unitisotherplayerspet) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsOwnerOrControllerOfUnit](#unitisownerorcontrollerofunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsPVP](#unitispvp) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsPVPFreeForAll](#unitispvpfreeforall) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsPVPSanctuary](#unitispvpsanctuary) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsPlayer](#unitisplayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsPlayerControlledOrGroupMember](#unitisplayercontrolledorgroupmember) | ✓ | ✓ | · | · | · |
| [UnitIsPossessed](#unitispossessed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsQuestBoss](#unitisquestboss) | ✓ | ✓ | · | · | · |
| [UnitIsRaidOfficer](#unitisraidofficer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsSameServer](#unitissameserver) | ✓ | ✓ | · | · | · |
| [UnitIsTapDenied](#unitistapdenied) | ✓ | ✓ | · | · | · |
| [UnitIsTrivial](#unitistrivial) | ✓ | ✓ | · | · | · |
| [UnitIsUnconscious](#unitisunconscious) | ✓ | ✓ | · | · | · |
| [UnitIsUnit](#unitisunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsVisible](#unitisvisible) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitIsWildBattlePet](#unitiswildbattlepet) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitLeadsAnyGroup](#unitleadsanygroup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitLevel](#unitlevel) | ✓ | ✓ | · | · | · |
| [UnitName](#unitname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitNameFromGUID](#unitnamefromguid) | ✓ | ✓ | · | · | · |
| [UnitNameUnmodified](#unitnameunmodified) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitNameplateShowsWidgetsOnly](#unitnameplateshowswidgetsonly) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitNumPowerBarTimers](#unitnumpowerbartimers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitOnTaxi](#unitontaxi) | ✓ | ✓ | · | · | · |
| [UnitOwnerGUID](#unitownerguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPVPName](#unitpvpname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPartialPower](#unitpartialpower) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPercentHealthFromGUID](#unitpercenthealthfromguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPhaseReason](#unitphasereason) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPlayerControlled](#unitplayercontrolled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPlayerOrPetInParty](#unitplayerorpetinparty) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPlayerOrPetInRaid](#unitplayerorpetinraid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPosition](#unitposition) | ✓ | ✓ | · | · | · |
| [UnitPower](#unitpower) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPowerBarID](#unitpowerbarid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPowerBarTimerInfo](#unitpowerbartimerinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPowerDisplayMod](#unitpowerdisplaymod) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPowerMax](#unitpowermax) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPowerMissing](#unitpowermissing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPowerPercent](#unitpowerpercent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPowerType](#unitpowertype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitPvpClassification](#unitpvpclassification) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitQuestTrivialLevelRange](#unitquesttriviallevelrange) | ✓ | ✓ | · | · | · |
| [UnitQuestTrivialLevelRangeScaling](#unitquesttriviallevelrangescaling) | ✓ | ✓ | · | · | · |
| [UnitRace](#unitrace) | ✓ | ✓ | · | · | · |
| [UnitRangedAttackPower](#unitrangedattackpower) | ✓ | ✓ | · | · | · |
| [UnitRangedDamage](#unitrangeddamage) | ✓ | ✓ | · | · | · |
| [UnitReaction](#unitreaction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitRealmRelationship](#unitrealmrelationship) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitResistance](#unitresistance) | ✓ | ✓ | · | · | · |
| [UnitSelectionColor](#unitselectioncolor) | ✓ | ✓ | · | · | · |
| [UnitSelectionType](#unitselectiontype) | ✓ | ✓ | · | · | · |
| [UnitSex](#unitsex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitSexBase](#unitsexbase) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitShouldDisplayName](#unitshoulddisplayname) | ✓ | ✓ | · | · | · |
| [UnitShouldDisplaySpellTargetName](#unitshoulddisplayspelltargetname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitSpellHaste](#unitspellhaste) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitSpellTargetClass](#unitspelltargetclass) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitSpellTargetName](#unitspelltargetname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitStagger](#unitstagger) | ✓ | ✓ | · | · | · |
| [UnitStat](#unitstat) | ✓ | ✓ | · | · | · |
| [UnitSwitchToVehicleSeat](#unitswitchtovehicleseat) | ✓ | ✓ | · | · | · |
| [UnitTargetsVehicleInRaidUI](#unittargetsvehicleinraidui) | ✓ | ✓ | · | · | · |
| [UnitThreatLeadSituation](#unitthreatleadsituation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitThreatPercentageOfLead](#unitthreatpercentageoflead) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitThreatSituation](#unitthreatsituation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitTokenFromGUID](#unittokenfromguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitTreatAsPlayerForDisplay](#unittreatasplayerfordisplay) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitTrialBankedLevels](#unittrialbankedlevels) | ✓ | ✓ | · | · | · |
| [UnitTrialXP](#unittrialxp) | ✓ | ✓ | · | · | · |
| [UnitUsesAmmo](#unitusesammo) | ✓ | ✓ | · | · | · |
| [UnitUsingVehicle](#unitusingvehicle) | ✓ | ✓ | · | · | · |
| [UnitVehicleSeatCount](#unitvehicleseatcount) | ✓ | ✓ | · | · | · |
| [UnitVehicleSeatInfo](#unitvehicleseatinfo) | ✓ | ✓ | · | · | · |
| [UnitVehicleSkin](#unitvehicleskin) | ✓ | ✓ | · | · | · |
| [UnitWeaponAttackPower](#unitweaponattackpower) | ✓ | ✓ | · | · | · |
| [UnitWidgetSet](#unitwidgetset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnitXP](#unitxp) | ✓ | ✓ | · | · | · |
| [UnitXPMax](#unitxpmax) | ✓ | ✓ | · | · | · |
| [WorldLootObjectExists](#worldlootobjectexists) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CanEjectPassengerFromSeat

**Versions:** Forever, Retail `[FR---]`

```lua
result = CanEjectPassengerFromSeat(virtualSeatIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `virtualSeatIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### CanSwitchVehicleSeat

**Versions:** Forever, Retail `[FR---]`

```lua
result = CanSwitchVehicleSeat()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ClosestGameObjectPosition

**Versions:** Forever, Retail `[FR---]`

```lua
xPos, yPos, distance = ClosestGameObjectPosition(gameObjectID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameObjectID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `xPos` | `number` |  |
| `yPos` | `number` |  |
| `distance` | `number` |  |

Flags: `MayReturnNothing`, `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

### ClosestUnitPosition

**Versions:** Forever, Retail `[FR---]`

```lua
xPos, yPos, distance = ClosestUnitPosition(creatureID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `xPos` | `number` |  |
| `yPos` | `number` |  |
| `distance` | `number` |  |

Flags: `MayReturnNothing`, `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

### CreateUnitHealPredictionCalculator

**Versions:** all flavors `[FRETM]`

```lua
healPredictionCalculator = CreateUnitHealPredictionCalculator()
```

| Return | Type | Notes |
|---|---|---|
| `healPredictionCalculator` | `UnitHealPredictionCalculator` |  |

### EjectPassengerFromSeat

**Versions:** Forever, Retail `[FR---]`

```lua
EjectPassengerFromSeat(virtualSeatIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `virtualSeatIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetComboPoints

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetComboPoints(unit, target)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |
| `target` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitPowerRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetNegativeCorruptionEffectInfo

**Versions:** Forever, Retail `[FR---]`

```lua
corruptionEffects = GetNegativeCorruptionEffectInfo()
```

| Return | Type | Notes |
|---|---|---|
| `corruptionEffects` | [`CorruptionEffectInfo[]`](#corruptioneffectinfo) |  |

### GetUnitChargedPowerPoints

**Versions:** Forever, Retail `[FR---]`

```lua
pointIndices = GetUnitChargedPowerPoints(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `pointIndices` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretWhenUnitPowerRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetUnitEmpowerHoldAtMaxTime

**Versions:** all flavors `[FRETM]`

```lua
holdAtMaxTime = GetUnitEmpowerHoldAtMaxTime(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `holdAtMaxTime` | `number` |  |

Flags: `SecretWhenUnitSpellCastRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("target").**

### GetUnitEmpowerMinHoldTime

**Versions:** all flavors `[FRETM]`

```lua
minHoldTime = GetUnitEmpowerMinHoldTime(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `minHoldTime` | `number` |  |

Flags: `SecretWhenUnitSpellCastRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("target").**

### GetUnitEmpowerStageDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = GetUnitEmpowerStageDuration(unit, index)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `index` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `number` |  |

Flags: `SecretWhenUnitSpellCastRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetUnitHealthModifier

**Versions:** all flavors `[FRETM]`

```lua
result = GetUnitHealthModifier(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetUnitMaxHealthModifier

**Versions:** all flavors `[FRETM]`

```lua
result = GetUnitMaxHealthModifier(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetUnitPowerBarInfo

**Versions:** all flavors `[FRETM]`

```lua
info = GetUnitPowerBarInfo(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`UnitPowerBarInfo`](#unitpowerbarinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### GetUnitPowerBarInfoByID

**Versions:** all flavors `[FRETM]`

```lua
info = GetUnitPowerBarInfoByID(barID)
```

| Argument | Type | Notes |
|---|---|---|
| `barID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`UnitPowerBarInfo`](#unitpowerbarinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### GetUnitPowerBarStrings

**Versions:** all flavors `[FRETM]`

```lua
name, tooltip, cost = GetUnitPowerBarStrings(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |
| `tooltip` | `cstring?` |  |
| `cost` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetUnitPowerBarStringsByID

**Versions:** all flavors `[FRETM]`

```lua
name, tooltip, cost = GetUnitPowerBarStringsByID(barID)
```

| Argument | Type | Notes |
|---|---|---|
| `barID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |
| `tooltip` | `cstring?` |  |
| `cost` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetUnitPowerBarTextureInfo

**Versions:** all flavors `[FRETM]`

```lua
texture, colorR, colorG, colorB, colorA = GetUnitPowerBarTextureInfo(unitToken, textureIndex, timerIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `textureIndex` | `luaIndex` |  |
| `timerIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `texture` | `fileID` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetUnitPowerBarTextureInfoByID

**Versions:** all flavors `[FRETM]`

```lua
texture, colorR, colorG, colorB, colorA = GetUnitPowerBarTextureInfoByID(barID, textureIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `barID` | `number` |  |
| `textureIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `texture` | `fileID` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetUnitPowerModifier

**Versions:** all flavors `[FRETM]`

```lua
result = GetUnitPowerModifier(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetUnitSpeed

**Versions:** Forever, Retail `[FR---]`

```lua
currentSpeed, runSpeed, flightSpeed, swimSpeed = GetUnitSpeed(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `currentSpeed` | `number` |  |
| `runSpeed` | `number` |  |
| `flightSpeed` | `number` |  |
| `swimSpeed` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target").**

### GetUnitTotalModifiedMaxHealthPercent

**Versions:** all flavors `[FRETM]`

```lua
result = GetUnitTotalModifiedMaxHealthPercent(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetVehicleUIIndicator

**Versions:** Forever, Retail `[FR---]`

```lua
backgroundTextureID, numSeatIndicators = GetVehicleUIIndicator(vehicleIndicatorID)
```

| Argument | Type | Notes |
|---|---|---|
| `vehicleIndicatorID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `backgroundTextureID` | `fileID` |  |
| `numSeatIndicators` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### GetVehicleUIIndicatorSeat

**Versions:** Forever, Retail `[FR---]`

```lua
virtualSeatIndex, xPos, yPos = GetVehicleUIIndicatorSeat(vehicleIndicatorID, indicatorSeatIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `vehicleIndicatorID` | `number` |  |
| `indicatorSeatIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `virtualSeatIndex` | `number` |  |
| `xPos` | `number` |  |
| `yPos` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### IsFalling

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsFalling(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsFlying

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsFlying(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsPlayerInGuildFromGUID

**Versions:** all flavors `[FRETM]`

```lua
IsInGuild = IsPlayerInGuildFromGUID(playerGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `IsInGuild` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsSubmerged

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsSubmerged(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsSwimming

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsSwimming(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsUnitModelReadyForUI

**Versions:** all flavors `[FRETM]`

```lua
isReady = IsUnitModelReadyForUI(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isReady` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### PlayerIsPVPInactive

**Versions:** Forever, Retail `[FR---]`

```lua
result = PlayerIsPVPInactive(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### PlayerIsSpellTarget

**Versions:** all flavors `[FRETM]`

```lua
result = PlayerIsSpellTarget(unit)
```

> If the unit is currently casting a spell, returns whether spell's target unit is the player. Returns false if the unit is not casting a spell or the spell has no target.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

### PlayerVehicleHasComboPoints

**Versions:** Forever, Retail `[FR---]`

```lua
vehicleHasComboPoints = PlayerVehicleHasComboPoints()
```

| Return | Type | Notes |
|---|---|---|
| `vehicleHasComboPoints` | `bool` |  |

### RegionalUniqueNamesEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
result = RegionalUniqueNamesEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ReportPlayerIsPVPAFK

**Versions:** Forever, Retail `[FR---]`

```lua
ReportPlayerIsPVPAFK(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### ResistancePercent

**Versions:** Forever, Retail `[FR---]`

```lua
result = ResistancePercent(resistance, casterLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `resistance` | `number` |  |
| `casterLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPortraitTexture

**Versions:** all flavors `[FRETM]`

```lua
SetPortraitTexture(textureObject, unitToken, disableMasking)
```

| Argument | Type | Notes |
|---|---|---|
| `textureObject` | `SimpleTexture` |  |
| `unitToken` | `UnitToken` |  |
| `disableMasking` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPortraitTextureFromCreatureDisplayID

**Versions:** all flavors `[FRETM]`

```lua
SetPortraitTextureFromCreatureDisplayID(textureObject, creatureDisplayID)
```

| Argument | Type | Notes |
|---|---|---|
| `textureObject` | `SimpleTexture` |  |
| `creatureDisplayID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUnitCursorTexture

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
hasCursor = SetUnitCursorTexture(textureObject, unit, style?, includeLowPriority?, preferGamepadIcon?)
```

| Argument | Type | Notes |
|---|---|---|
| `textureObject` | `SimpleTexture` |  |
| `unit` | `UnitToken` |  |
| `style` | [`CursorStyle?`](CursorConst.md#cursorstyle) |  |
| `includeLowPriority` | `bool?` |  |
| `preferGamepadIcon` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `hasCursor` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
hasCursor = SetUnitCursorTexture(textureObject, unit, style?, includeLowPriority?)
```

| Argument | Type | Notes |
|---|---|---|
| `textureObject` | `SimpleTexture` |  |
| `unit` | `UnitToken` |  |
| `style` | [`CursorStyle?`](CursorConst.md#cursorstyle) |  |
| `includeLowPriority` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `hasCursor` | `bool` |  |

### ShouldKnowUnitHealth

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
shouldKnowUnitHealth = ShouldKnowUnitHealth(unit)
```

> Whether the player would have been able to know the unit's exact health value in the original game release.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `shouldKnowUnitHealth` | `bool` |  |

### UnitAffectingCombat

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitAffectingCombat(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitAlliedRaceInfo

**Versions:** Forever, Retail `[FR---]`

```lua
isAlliedRace, hasHeritageArmorUnlocked = UnitAlliedRaceInfo(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isAlliedRace` | `bool` |  |
| `hasHeritageArmorUnlocked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitArmor

**Versions:** Forever, Retail `[FR---]`

```lua
base, effective, real, bonus = UnitArmor(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `base` | `number` |  |
| `effective` | `number` |  |
| `real` | `number` |  |
| `bonus` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target").**

### UnitAttackPower

**Versions:** Forever, Retail `[FR---]`

```lua
attackPower, posBuff, negBuff = UnitAttackPower(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `attackPower` | `number` |  |
| `posBuff` | `number` |  |
| `negBuff` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target").**

### UnitAttackSpeed

**Versions:** Forever, Retail `[FR---]`

```lua
attackSpeed, offhandAttackSpeed, rangedAttackSpeed = UnitAttackSpeed(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `attackSpeed` | `number` |  |
| `offhandAttackSpeed` | `number?` |  |
| `rangedAttackSpeed` | `number?` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target").**

### UnitBattlePetLevel

**Versions:** all flavors `[FRETM]`

```lua
result = UnitBattlePetLevel(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitBattlePetSpeciesID

**Versions:** all flavors `[FRETM]`

```lua
result = UnitBattlePetSpeciesID(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitBattlePetType

**Versions:** all flavors `[FRETM]`

```lua
result = UnitBattlePetType(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitCanAssist

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
result = UnitCanAssist(unit, target, canAssistImmunePC, canAssistUninteractable)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `target` | `UnitToken` |  |
| `canAssistImmunePC` | `bool` | default `False` |
| `canAssistUninteractable` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
result = UnitCanAssist(unit, target)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `target` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### UnitCanAttack

**Versions:** all flavors `[FRETM]`

```lua
result = UnitCanAttack(unit, target)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `target` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitCanCooperate

**Versions:** all flavors `[FRETM]`

```lua
result = UnitCanCooperate(unit, target)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `target` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitCanPetBattle

**Versions:** all flavors `[FRETM]`

```lua
result = UnitCanPetBattle(unit, target)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `target` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitCastingDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = UnitCastingDuration(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing`, `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

### UnitCastingInfo

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
name, displayName, textureID, startTimeMs, endTimeMs, isTradeskill, castID, notInterruptible, castingSpellID, castBarID, delayTimeMs = UnitCastingInfo(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `displayName` | `string` |  |
| `textureID` | `fileID` |  |
| `startTimeMs` | `number` |  |
| `endTimeMs` | `number` |  |
| `isTradeskill` | `bool` | NeverSecret |
| `castID` | `WOWGUID` |  |
| `notInterruptible` | `bool?` |  |
| `castingSpellID` | `number` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |
| `delayTimeMs` | `number` | NeverSecret |

Flags: `SecretWhenUnitSpellCastRestricted`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
name, displayName, textureID, startTimeMs, endTimeMs, isTradeskill, castID, notInterruptible, castingSpellID, castBarID, delayTimeMs = UnitCastingInfo(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `displayName` | `string` |  |
| `textureID` | `fileID` |  |
| `startTimeMs` | `number` |  |
| `endTimeMs` | `number` |  |
| `isTradeskill` | `bool` |  |
| `castID` | `WOWGUID` |  |
| `notInterruptible` | `bool?` |  |
| `castingSpellID` | `number` |  |
| `castBarID` | `number?` |  |
| `delayTimeMs` | `number` |  |

### UnitChannelDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = UnitChannelDuration(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### UnitChannelInfo

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
name, displayName, textureID, startTimeMs, endTimeMs, isTradeskill, notInterruptible, spellID, isEmpowered, numEmpowerStages, castBarID = UnitChannelInfo(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `displayName` | `cstring` |  |
| `textureID` | `fileID` |  |
| `startTimeMs` | `number` |  |
| `endTimeMs` | `number` |  |
| `isTradeskill` | `bool` | NeverSecret |
| `notInterruptible` | `bool?` |  |
| `spellID` | `number` |  |
| `isEmpowered` | `bool` | NeverSecret |
| `numEmpowerStages` | `number` | NeverSecret |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SecretWhenUnitSpellCastRestricted`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
name, displayName, textureID, startTimeMs, endTimeMs, isTradeskill, notInterruptible, spellID, isEmpowered, numEmpowerStages, castBarID = UnitChannelInfo(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `displayName` | `cstring` |  |
| `textureID` | `fileID` |  |
| `startTimeMs` | `number` |  |
| `endTimeMs` | `number` |  |
| `isTradeskill` | `bool` |  |
| `notInterruptible` | `bool?` |  |
| `spellID` | `number` |  |
| `isEmpowered` | `bool` |  |
| `numEmpowerStages` | `number` |  |
| `castBarID` | `number?` |  |

### UnitChromieTimeID

**Versions:** Forever, Retail `[FR---]`

```lua
ID = UnitChromieTimeID(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `ID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitClass

**Versions:** all flavors `[FRETM]`

```lua
className, classFilename, classID = UnitClass(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `className` | `cstring` | ConditionalSecret |
| `classFilename` | `cstring` |  |
| `classID` | `number` |  |

Flags: `MayReturnNothing`, `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitClassBase

**Versions:** all flavors `[FRETM]`

```lua
classFilename, classID = UnitClassBase(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `classFilename` | `cstring` |  |
| `classID` | `number` |  |

Flags: `MayReturnNothing`, `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitClassFromGUID

**Versions:** all flavors `[FRETM]`

```lua
className, classFilename, classID = UnitClassFromGUID(unitGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `unitGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `className` | `cstring` | ConditionalSecret |
| `classFilename` | `cstring` |  |
| `classID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### UnitClassification

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitClassification(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitControllingVehicle

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitControllingVehicle(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitCreatureFamily

**Versions:** all flavors `[FRETM]`

```lua
name, id = UnitCreatureFamily(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `id` | `number` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitCreatureID

**Versions:** all flavors `[FRETM]`

```lua
creatureID = UnitCreatureID(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `creatureID` | `number?` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `RequiresUnitIdentityAccess`, `SecretArguments=AllowedWhenUntainted`

### UnitCreatureType

**Versions:** all flavors `[FRETM]`

```lua
name, id = UnitCreatureType(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `id` | `number` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitDamage

**Versions:** Forever, Retail `[FR---]`

```lua
minDamage, maxDamage, offhandMinDamage, offhandMaxDamage, posBuff, negBuff, percent = UnitDamage(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `minDamage` | `number` |  |
| `maxDamage` | `number` |  |
| `offhandMinDamage` | `number` |  |
| `offhandMaxDamage` | `number` |  |
| `posBuff` | `number` |  |
| `negBuff` | `number` |  |
| `percent` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target").**

### UnitDefenseSkill

**Versions:** Forever, Retail `[FR---]`

```lua
base, modifier = UnitDefenseSkill(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `base` | `number` |  |
| `modifier` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target").**

### UnitDetailedThreatSituation

**Versions:** all flavors `[FRETM]`

```lua
isTanking, status, scaledPercentage, rawPercentage, rawThreat = UnitDetailedThreatSituation(unit, mobGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `mobGUID` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isTanking` | `bool` |  |
| `status` | `number` |  |
| `scaledPercentage` | `number` |  |
| `rawPercentage` | `number` |  |
| `rawThreat` | `number` |  |

Flags: `MayReturnNothing`, `SecretWhenUnitThreatValuesRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitDistanceSquared

**Versions:** all flavors `[FRETM]`

```lua
distance, checkedDistance = UnitDistanceSquared(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `distance` | `number` |  |
| `checkedDistance` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitEffectiveLevel

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitEffectiveLevel(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitEmpoweredChannelDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = UnitEmpoweredChannelDuration(unit, includeHoldAtMaxTime)
```

> Returns a duration object that includes the duration of an empowered cast channel.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `includeHoldAtMaxTime` | `bool` | default `True`; If true, include the hold-at-max time of the empowered channel in the total duration. |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### UnitEmpoweredStageDurations

**Versions:** all flavors `[FRETM]`

```lua
duration = UnitEmpoweredStageDurations(unit)
```

> Returns a vector of duration objects that measure the time spans for each individual stage in an empowered channel, with hold-at-max time included as the last element.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### UnitEmpoweredStagePercentages

**Versions:** all flavors `[FRETM]`

```lua
percentages = UnitEmpoweredStagePercentages(unit, includeHoldAtMaxTime)
```

> Returns a vector of percentages that describe how much of the total duration of an empowered channel is occupied by a stage.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `includeHoldAtMaxTime` | `bool` | default `True`; If true, include the hold-at-max time of the empowered channel in the total duration and add a percentage value for it. |

| Return | Type | Notes |
|---|---|---|
| `percentages` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### UnitExists

**Versions:** all flavors `[FRETM]`

```lua
result = UnitExists(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitFactionGroup

**Versions:** all flavors `[FRETM]`

```lua
factionGroupTag, localized = UnitFactionGroup(unitName, checkDisplayRace)
```

| Argument | Type | Notes |
|---|---|---|
| `unitName` | `cstring` |  |
| `checkDisplayRace` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `factionGroupTag` | `cstring` |  |
| `localized` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitFullName

**Versions:** all flavors `[FRETM]`

```lua
unitName, unitServer = UnitFullName(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `unitName` | `cstring` |  |
| `unitServer` | `cstring` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitGUID

**Versions:** all flavors `[FRETM]`

```lua
result = UnitGUID(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `WOWGUID?` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitGetDetailedHealPrediction

**Versions:** all flavors `[FRETM]`

```lua
UnitGetDetailedHealPrediction(unit, healerUnit?, healPredictionCalculator)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |
| `healerUnit` | `UnitTokenPvPRestrictedForAddOns?` | If specified, a unit to evaluate as the 'healer' for incoming heal values. If nil, healer values will be zero. |
| `healPredictionCalculator` | `UnitHealPredictionCalculator` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitGetIncomingHeals

**Versions:** all flavors `[FRETM]`

```lua
result = UnitGetIncomingHeals(unit, healerGUID?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |
| `healerGUID` | `UnitTokenPvPRestrictedForAddOns?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

Flags: `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player").**

### UnitGetTotalAbsorbs

**Versions:** all flavors `[FRETM]`

```lua
result = UnitGetTotalAbsorbs(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target").**

### UnitGetTotalHealAbsorbs

**Versions:** all flavors `[FRETM]`

```lua
result = UnitGetTotalHealAbsorbs(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target").**

### UnitGroupRolesAssigned

**Versions:** all flavors `[FRETM]`

```lua
result = UnitGroupRolesAssigned(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitGroupRolesAssignedEnum

**Versions:** all flavors `[FRETM]`

```lua
result = UnitGroupRolesAssignedEnum(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitHPPerStamina

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitHPPerStamina(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitHasEffectivelyTankAura

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitHasEffectivelyTankAura(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitHasLootInteraction

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitHasLootInteraction(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitHasMouseoverHighlight

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitHasMouseoverHighlight(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitHasPowerType

**Versions:** all flavors `[FRETM]`

```lua
hasPower = UnitHasPowerType(unitToken, powerType)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenPvPRestrictedForAddOns` |  |
| `powerType` | [`PowerType`](PowerTypeConstants.md#powertype) |  |

| Return | Type | Notes |
|---|---|---|
| `hasPower` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitHasRelicSlot

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitHasRelicSlot(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitHasVehiclePlayerFrameUI

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitHasVehiclePlayerFrameUI(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitHasVehicleUI

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitHasVehicleUI(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitHealth

**Versions:** all flavors `[FRETM]`

```lua
result = UnitHealth(unit, usePredicted)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |
| `usePredicted` | `bool` | default `True` |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target").**

### UnitHealthMax

**Versions:** all flavors `[FRETM]`

```lua
result = UnitHealthMax(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitHealthMaxRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("target").**

### UnitHealthMissing

**Versions:** all flavors `[FRETM]`

```lua
result = UnitHealthMissing(unit, usePredicted)
```

> Result of UnitHealthMax() - UnitHealth()

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |
| `usePredicted` | `bool` | default `True` |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target").**

### UnitHealthPercent

**Versions:** all flavors `[FRETM]`

```lua
result = UnitHealthPercent(unit, usePredicted, curve?)
```

> Returns percent of health remaining - can be scaled via a curve for display purposes

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |
| `usePredicted` | `bool` | default `True` |
| `curve` | `LuaCurveObjectBase?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` | If no curve is specified, a floating point percentage value. Else, the result of evaluating the curve with the percentage as the input. |

Flags: `SecretWhenCurveSecret`, `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target").**

### UnitHonor

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitHonor(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitHonorLevel

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitHonorLevel(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitHonorMax

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitHonorMax(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitInAnyGroup

**Versions:** all flavors `[FRETM]`

```lua
result = UnitInAnyGroup(unit?, partyIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |
| `partyIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitInBattleground

**Versions:** all flavors `[FRETM]`

```lua
result = UnitInBattleground(unit?, partyIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |
| `partyIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `luaIndex?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitInOtherParty

**Versions:** all flavors `[FRETM]`

```lua
inOtherParty = UnitInOtherParty(unit)
```

> Checks whether this unit cannot see your party chat because it is in an instance group

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `inOtherParty` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitInParty

**Versions:** all flavors `[FRETM]`

```lua
result = UnitInParty(unit?, partyIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |
| `partyIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitInPartyIsAI

**Versions:** all flavors `[FRETM]`

```lua
result = UnitInPartyIsAI(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitInPartyShard

**Versions:** Forever, Retail `[FR---]`

```lua
inPartyShard = UnitInPartyShard(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `inPartyShard` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitInRaid

**Versions:** all flavors `[FRETM]`

```lua
result = UnitInRaid(unit?, partyIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |
| `partyIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `luaIndex?` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitInRange

**Versions:** all flavors `[FRETM]`

```lua
inRange, checkedRange = UnitInRange(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `inRange` | `bool` |  |
| `checkedRange` | `bool` |  |

Flags: `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target").**

### UnitInSubgroup

**Versions:** all flavors `[FRETM]`

```lua
result = UnitInSubgroup(unit?, partyIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |
| `partyIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitInVehicle

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitInVehicle(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitInVehicleControlSeat

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitInVehicleControlSeat(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitInVehicleHidesPetFrame

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitInVehicleHidesPetFrame(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsAFK

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsAFK(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### UnitIsBattlePet

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsBattlePet(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsBattlePetCompanion

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsBattlePetCompanion(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsBossMob

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsBossMob(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsCharmed

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsCharmed(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretWhenUnitPossessionRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitIsConnected

**Versions:** all flavors `[FRETM]`

```lua
isConnected = UnitIsConnected(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isConnected` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsControlling

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsControlling(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsCorpse

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsCorpse(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsDND

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsDND(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### UnitIsDead

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsDead(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsDeadOrGhost

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsDeadOrGhost(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsEnemy

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsEnemy(unit, target)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `target` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsFeignDeath

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsFeignDeath(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsFriend

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsFriend(unit, target)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `target` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsGameObject

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsGameObject(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsGhost

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsGhost(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsGroupAssistant

**Versions:** all flavors `[FRETM]`

```lua
isAssistant = UnitIsGroupAssistant(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isAssistant` | `bool` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitIsGroupLeader

**Versions:** all flavors `[FRETM]`

```lua
isLeader = UnitIsGroupLeader(unit, partyCategory?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `partyCategory` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `isLeader` | `bool` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitIsHumanPlayer

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsHumanPlayer(unit?, partyIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |
| `partyIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsInInteractRange

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsInInteractRange(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsInMyGuild

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsInMyGuild(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsInteractable

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsInteractable(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsLieutenant

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsLieutenant(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsMercenary

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsMercenary(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsMinion

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsMinion(unit)
```

> Returns whether the unit is considered a minion of a player, such as a pet, totem, or guardian.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsNPCAsPlayer

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsNPCAsPlayer(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsOtherPlayersBattlePet

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsOtherPlayersBattlePet(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsOtherPlayersPet

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsOtherPlayersPet(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsOwnerOrControllerOfUnit

**Versions:** all flavors `[FRETM]`

```lua
unitIsOwnerOrControllerOfUnit = UnitIsOwnerOrControllerOfUnit(controllingUnit, controlledUnit)
```

| Argument | Type | Notes |
|---|---|---|
| `controllingUnit` | `UnitToken` |  |
| `controlledUnit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `unitIsOwnerOrControllerOfUnit` | `bool` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitIsPVP

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsPVP(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitIsPVPFreeForAll

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsPVPFreeForAll(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsPVPSanctuary

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsPVPSanctuary(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsPlayer

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsPlayer(unit?, partyIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |
| `partyIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsPlayerControlledOrGroupMember

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsPlayerControlledOrGroupMember(unit)
```

> Returns true for 'player', 'pet', 'vehicle', or any of 'partyn', 'partypetn', 'raidn', 'raidpetn'

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsPossessed

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsPossessed(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretWhenUnitPossessionRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitIsQuestBoss

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsQuestBoss(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsRaidOfficer

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsRaidOfficer(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitIsSameServer

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsSameServer(unitName)
```

| Argument | Type | Notes |
|---|---|---|
| `unitName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsTapDenied

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsTapDenied(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsTrivial

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsTrivial(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsUnconscious

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitIsUnconscious(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsUnit

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsUnit(unit1, unit2)
```

| Argument | Type | Notes |
|---|---|---|
| `unit1` | `UnitToken` |  |
| `unit2` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `RequiresComparableUnitTokens`, `SecretWhenUnitComparisonRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitIsVisible

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsVisible(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitIsWildBattlePet

**Versions:** all flavors `[FRETM]`

```lua
result = UnitIsWildBattlePet(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitLeadsAnyGroup

**Versions:** all flavors `[FRETM]`

```lua
isLeader = UnitLeadsAnyGroup(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isLeader` | `bool` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitLevel

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitLevel(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitName

**Versions:** all flavors `[FRETM]`

```lua
unitName, unitServer = UnitName(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `unitName` | `cstring` |  |
| `unitServer` | `cstring` |  |

Flags: `SecretWhenUnitNameIdentityRestricted`, `SecretArguments=AllowedWhenTainted`

### UnitNameFromGUID

**Versions:** Forever, Retail `[FR---]`

```lua
unitName, unitServer = UnitNameFromGUID(unitGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `unitGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `unitName` | `cstring` |  |
| `unitServer` | `cstring` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenTainted`

### UnitNameUnmodified

**Versions:** all flavors `[FRETM]`

```lua
unitName, unitServer = UnitNameUnmodified(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `unitName` | `cstring` |  |
| `unitServer` | `cstring` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitNameplateShowsWidgetsOnly

**Versions:** all flavors `[FRETM]`

```lua
nameplateShowsWidgetsOnly = UnitNameplateShowsWidgetsOnly(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `nameplateShowsWidgetsOnly` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitNumPowerBarTimers

**Versions:** all flavors `[FRETM]`

```lua
result = UnitNumPowerBarTimers(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitOnTaxi

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitOnTaxi(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitOwnerGUID

**Versions:** all flavors `[FRETM]`

```lua
ownerGUID = UnitOwnerGUID(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `ownerGUID` | `WOWGUID` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitPVPName

**Versions:** all flavors `[FRETM]`

```lua
result = UnitPVPName(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitPartialPower

**Versions:** all flavors `[FRETM]`

```lua
partialPower = UnitPartialPower(unitToken, powerType?, unmodified)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenPvPRestrictedForAddOns` |  |
| `powerType` | [`PowerType?`](PowerTypeConstants.md#powertype) |  |
| `unmodified` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `partialPower` | `number` |  |

Flags: `SecretWhenUnitPowerRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player"); returned a secret value in combat ("player", "target").**

### UnitPercentHealthFromGUID

**Versions:** all flavors `[FRETM]`

```lua
percentHealth = UnitPercentHealthFromGUID(unitGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `unitGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `percentHealth` | `number?` |  |

Flags: `SecretReturns`, `SecretArguments=AllowedWhenTainted`

### UnitPhaseReason

**Versions:** all flavors `[FRETM]`

```lua
reason = UnitPhaseReason(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `reason` | [`PhaseReason?`](#phasereason) |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitPlayerControlled

**Versions:** all flavors `[FRETM]`

```lua
result = UnitPlayerControlled(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitPlayerOrPetInParty

**Versions:** all flavors `[FRETM]`

```lua
result = UnitPlayerOrPetInParty(unit?, partyIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |
| `partyIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitPlayerOrPetInRaid

**Versions:** all flavors `[FRETM]`

```lua
result = UnitPlayerOrPetInRaid(unit?, partyIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |
| `partyIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitPosition

**Versions:** Forever, Retail `[FR---]`

```lua
positionX, positionY, positionZ, mapID = UnitPosition(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |
| `mapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitPower

**Versions:** all flavors `[FRETM]`

```lua
power = UnitPower(unitToken, powerType?, unmodified)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenPvPRestrictedForAddOns` |  |
| `powerType` | [`PowerType?`](PowerTypeConstants.md#powertype) |  |
| `unmodified` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `power` | `number` |  |

Flags: `SecretWhenUnitPowerRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player"); returned a secret value in combat ("player", "target").**

### UnitPowerBarID

**Versions:** all flavors `[FRETM]`

```lua
barID = UnitPowerBarID(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `barID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitPowerBarTimerInfo

**Versions:** all flavors `[FRETM]`

```lua
duration, expiration, barID, auraID = UnitPowerBarTimerInfo(unit, index)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `index` | `luaIndex` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `duration` | `number` |  |
| `expiration` | `number` |  |
| `barID` | `number` |  |
| `auraID` | `number` |  |

Flags: `MayReturnNothing`, `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

### UnitPowerDisplayMod

**Versions:** all flavors `[FRETM]`

```lua
displayMod = UnitPowerDisplayMod(powerType)
```

| Argument | Type | Notes |
|---|---|---|
| `powerType` | [`PowerType`](PowerTypeConstants.md#powertype) |  |

| Return | Type | Notes |
|---|---|---|
| `displayMod` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitPowerMax

**Versions:** all flavors `[FRETM]`

```lua
maxPower = UnitPowerMax(unitToken, powerType?, unmodified)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenPvPRestrictedForAddOns` |  |
| `powerType` | [`PowerType?`](PowerTypeConstants.md#powertype) |  |
| `unmodified` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `maxPower` | `number` |  |

Flags: `SecretWhenUnitPowerMaxRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("target").**

### UnitPowerMissing

**Versions:** all flavors `[FRETM]`

```lua
result = UnitPowerMissing(unitToken, powerType?, unmodified)
```

> Result of UnitPowerMax() - UnitPower()

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenPvPRestrictedForAddOns` |  |
| `powerType` | [`PowerType?`](PowerTypeConstants.md#powertype) |  |
| `unmodified` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitPowerRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player"); returned a secret value in combat ("player", "target").**

### UnitPowerPercent

**Versions:** all flavors `[FRETM]`

```lua
result = UnitPowerPercent(unitToken, powerType?, unmodified, curve?)
```

> Queries the percent of power remaining, optionally evaluating it against a supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenPvPRestrictedForAddOns` |  |
| `powerType` | [`PowerType?`](PowerTypeConstants.md#powertype) |  |
| `unmodified` | `bool` | default `False` |
| `curve` | `LuaCurveObjectBase?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` | If no curve is specified, a floating point percentage value. Else, the result of evaluating the curve with the percentage as the input. |

Flags: `SecretWhenUnitPowerRestricted`, `SecretWhenCurveSecret`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player"); returned a secret value in combat ("player", "target").**

### UnitPowerType

**Versions:** all flavors `[FRETM]`

```lua
powerType, powerTypeToken, rgbX, rgbY, rgbZ = UnitPowerType(unit, index)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |
| `index` | `number` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `powerType` | [`PowerType`](PowerTypeConstants.md#powertype) |  |
| `powerTypeToken` | `string` |  |
| `rgbX` | `number` |  |
| `rgbY` | `number` |  |
| `rgbZ` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### UnitPvpClassification

**Versions:** all flavors `[FRETM]`

```lua
classification = UnitPvpClassification(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `classification` | [`PvPUnitClassification?`](#pvpunitclassification) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitQuestTrivialLevelRange

**Versions:** Forever, Retail `[FR---]`

```lua
levelRange = UnitQuestTrivialLevelRange(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `levelRange` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitQuestTrivialLevelRangeScaling

**Versions:** Forever, Retail `[FR---]`

```lua
levelRange = UnitQuestTrivialLevelRangeScaling(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `levelRange` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitRace

**Versions:** Forever, Retail `[FR---]`

```lua
localizedRaceName, englishRaceName, raceID = UnitRace(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `localizedRaceName` | `cstring` |  |
| `englishRaceName` | `cstring` |  |
| `raceID` | `number` |  |

Flags: `MayReturnNothing`, `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitRangedAttackPower

**Versions:** Forever, Retail `[FR---]`

```lua
attackPower, posBuff, negBuff = UnitRangedAttackPower(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `attackPower` | `number` |  |
| `posBuff` | `number` |  |
| `negBuff` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target").**

### UnitRangedDamage

**Versions:** Forever, Retail `[FR---]`

```lua
speed, minDamage, maxDamage, posBuff, negBuff, percent = UnitRangedDamage(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `speed` | `number` |  |
| `minDamage` | `number` |  |
| `maxDamage` | `number` |  |
| `posBuff` | `number` |  |
| `negBuff` | `number` |  |
| `percent` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target").**

### UnitReaction

**Versions:** all flavors `[FRETM]`

```lua
result = UnitReaction(unit, target)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `target` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `luaIndex?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitRealmRelationship

**Versions:** all flavors `[FRETM]`

```lua
realmRelationship = UnitRealmRelationship(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `realmRelationship` | `luaIndex?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitResistance

**Versions:** Forever, Retail `[FR---]`

```lua
baseResistance, realResistance, effectiveResistance, bonusResistance = UnitResistance(unit, damageClass)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `damageClass` | [`Damageclass`](DamageConstants.md#damageclass) |  |

| Return | Type | Notes |
|---|---|---|
| `baseResistance` | `number` |  |
| `realResistance` | `number` |  |
| `effectiveResistance` | `number` |  |
| `bonusResistance` | `number` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitSelectionColor

**Versions:** Forever, Retail `[FR---]`

```lua
resultR, resultG, resultB, resultA = UnitSelectionColor(unit, useExtendedColors)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `useExtendedColors` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `resultR` | `number` |  |
| `resultG` | `number` |  |
| `resultB` | `number` |  |
| `resultA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitSelectionType

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitSelectionType(unit, useExtendedColors)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `useExtendedColors` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitSex

**Versions:** all flavors `[FRETM]`

```lua
sex = UnitSex(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `sex` | `number?` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitSexBase

**Versions:** all flavors `[FRETM]`

```lua
sex = UnitSexBase(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `sex` | [`UnitSex?`](UnitSexConstants.md#unitsex) |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitShouldDisplayName

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitShouldDisplayName(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitShouldDisplaySpellTargetName

**Versions:** all flavors `[FRETM]`

```lua
result = UnitShouldDisplaySpellTargetName(unit)
```

> If the unit is currently casting a spell, returns whether the target's name should be displayed. Returns false if the unit is not casting a spell or the spell has no target.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitSpellHaste

**Versions:** all flavors `[FRETM]`

```lua
result = UnitSpellHaste(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target").**

### UnitSpellTargetClass

**Versions:** all flavors `[FRETM]`

```lua
classFilename = UnitSpellTargetClass(unit)
```

> If the unit is currently casting a spell, returns the class of the spell's target unit. Returns nil if the unit is not casting a spell or the spell has no target.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `classFilename` | `cstring` |  |

Flags: `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

### UnitSpellTargetName

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
targetName = UnitSpellTargetName(unit)
```

> If the unit is currently casting a spell, returns the name of the spell's target unit. Returns nil if the unit is not casting a spell or the spell has no target.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `targetName` | `string` |  |

Flags: `MayReturnNothing`, `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
targetName = UnitSpellTargetName(unit)
```

> If the unit is currently casting a spell, returns the name of the spell's target unit. Returns nil if the unit is not casting a spell or the spell has no target.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |

### UnitStagger

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitStagger(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` | ConditionalSecret |

Flags: `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("target").**

### UnitStat

**Versions:** Forever, Retail `[FR---]`

```lua
currentStat, effectiveStat, statPositiveBuff, statNegativeBuff = UnitStat(unit, index)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `currentStat` | `number` |  |
| `effectiveStat` | `number` |  |
| `statPositiveBuff` | `number` |  |
| `statNegativeBuff` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitSwitchToVehicleSeat

**Versions:** Forever, Retail `[FR---]`

```lua
UnitSwitchToVehicleSeat(unit, virtualSeatIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `virtualSeatIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitTargetsVehicleInRaidUI

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitTargetsVehicleInRaidUI(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitThreatLeadSituation

**Versions:** all flavors `[FRETM]`

```lua
result = UnitThreatLeadSituation(unit, mobGUID)
```

> Returns a threat state (0-3; representing none, yellow, orange, red) that indicates how far the provided unit is above the secondmost threat on the provided mob. If the unit is not first on threat, will always return red. Can return nil if the provided mob does not exist.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `mobGUID` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

Flags: `SecretWhenUnitThreatStateRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitThreatPercentageOfLead

**Versions:** all flavors `[FRETM]`

```lua
result = UnitThreatPercentageOfLead(unit, mobGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `mobGUID` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

Flags: `SecretWhenUnitThreatValuesRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value even before combat ("player", "target").**

### UnitThreatSituation

**Versions:** all flavors `[FRETM]`

```lua
result = UnitThreatSituation(unit, mobGUID?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `mobGUID` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

Flags: `SecretWhenUnitThreatStateRestricted`, `SecretArguments=AllowedWhenUntainted`

### UnitTokenFromGUID

**Versions:** all flavors `[FRETM]`

```lua
unitToken = UnitTokenFromGUID(unitGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `unitGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `unitToken` | `string?` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenTainted`

### UnitTreatAsPlayerForDisplay

**Versions:** all flavors `[FRETM]`

```lua
treatAsPlayer = UnitTreatAsPlayerForDisplay(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `treatAsPlayer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitTrialBankedLevels

**Versions:** Forever, Retail `[FR---]`

```lua
bankedLevels, xpIntoCurrentLevel, xpForNextLevel = UnitTrialBankedLevels(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `bankedLevels` | `number` |  |
| `xpIntoCurrentLevel` | `number` |  |
| `xpForNextLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitTrialXP

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitTrialXP(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitUsesAmmo

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitUsesAmmo(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitUsingVehicle

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitUsingVehicle(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitVehicleSeatCount

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitVehicleSeatCount(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitVehicleSeatInfo

**Versions:** Forever, Retail `[FR---]`

```lua
controlType, occupantName, serverName, ejectable, canSwitchSeats = UnitVehicleSeatInfo(unit, virtualSeatIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `virtualSeatIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `controlType` | `cstring` |  |
| `occupantName` | `cstring` |  |
| `serverName` | `cstring` |  |
| `ejectable` | `bool` |  |
| `canSwitchSeats` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### UnitVehicleSkin

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitVehicleSkin(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `fileID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitWeaponAttackPower

**Versions:** Forever, Retail `[FR---]`

```lua
mainHandWeaponAttackPower, offHandWeaponAttackPower, rangedWeaponAttackPower = UnitWeaponAttackPower(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `mainHandWeaponAttackPower` | `number` |  |
| `offHandWeaponAttackPower` | `number` |  |
| `rangedWeaponAttackPower` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): returned a secret value in combat ("player", "target").**

### UnitWidgetSet

**Versions:** all flavors `[FRETM]`

```lua
uiWidgetSet = UnitWidgetSet(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `uiWidgetSet` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### UnitXP

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitXP(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitXPMax

**Versions:** Forever, Retail `[FR---]`

```lua
result = UnitXPMax(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### WorldLootObjectExists

**Versions:** all flavors `[FRETM]`

```lua
result = WorldLootObjectExists(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ACTIVE_PLAYER_SPECIALIZATION_CHANGED](#active_player_specialization_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ARENA_COOLDOWNS_UPDATE](#arena_cooldowns_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ARENA_CROWD_CONTROL_SPELL_UPDATE](#arena_crowd_control_spell_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUTOFOLLOW_BEGIN](#autofollow_begin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUTOFOLLOW_END](#autofollow_end) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CANCEL_SUMMON](#cancel_summon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMBO_TARGET_CHANGED](#combo_target_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONFIRM_BINDER](#confirm_binder) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONFIRM_SUMMON](#confirm_summon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ECLIPSE_DIRECTION_CHANGE](#eclipse_direction_change) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HEARTHSTONE_BOUND](#hearthstone_bound) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HONOR_XP_UPDATE](#honor_xp_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INCOMING_RESURRECT_CHANGED](#incoming_resurrect_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INCOMING_SUMMON_CHANGED](#incoming_summon_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [KNOWN_TITLES_UPDATE](#known_titles_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LOCALPLAYER_PET_RENAMED](#localplayer_pet_renamed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MIRROR_TIMER_PAUSE](#mirror_timer_pause) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MIRROR_TIMER_START](#mirror_timer_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MIRROR_TIMER_STOP](#mirror_timer_stop) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEUTRAL_FACTION_SELECT_RESULT](#neutral_faction_select_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OBJECT_ENTERED_AOI](#object_entered_aoi) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OBJECT_LEFT_AOI](#object_left_aoi) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PARTY_KILL](#party_kill) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BAR_UPDATE_USABLE](#pet_bar_update_usable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_UI_UPDATE](#pet_ui_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_CAN_GLIDE_CHANGED](#player_can_glide_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_DAMAGE_DONE_MODS](#player_damage_done_mods) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_ENTER_COMBAT](#player_enter_combat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_FARSIGHT_FOCUS_CHANGED](#player_farsight_focus_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_FLAGS_CHANGED](#player_flags_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_FOCUS_CHANGED](#player_focus_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_IMPULSE_APPLIED](#player_impulse_applied) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_IS_GLIDING_CHANGED](#player_is_gliding_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_LEAVE_COMBAT](#player_leave_combat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_LEVEL_CHANGED](#player_level_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_LEVEL_UP](#player_level_up) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_MAX_LEVEL_UPDATE](#player_max_level_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_MOUNT_DISPLAY_CHANGED](#player_mount_display_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_PVP_KILLS_CHANGED](#player_pvp_kills_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_PVP_RANK_CHANGED](#player_pvp_rank_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_REGEN_DISABLED](#player_regen_disabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_REGEN_ENABLED](#player_regen_enabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_SOFT_ENEMY_CHANGED](#player_soft_enemy_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_SOFT_FRIEND_CHANGED](#player_soft_friend_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_SOFT_INTERACT_CHANGED](#player_soft_interact_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_SOFT_TARGET_INTERACTION](#player_soft_target_interaction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_SPECIALIZATION_CHANGED](#player_specialization_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_STARTED_LOOKING](#player_started_looking) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_STARTED_MOVING](#player_started_moving) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_STARTED_TURNING](#player_started_turning) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_STOPPED_LOOKING](#player_stopped_looking) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_STOPPED_MOVING](#player_stopped_moving) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_STOPPED_TURNING](#player_stopped_turning) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_TARGET_CHANGED](#player_target_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_TARGET_SET_ATTACKING](#player_target_set_attacking) | · | · | ✓ | ✓ | ✓ |
| [PLAYER_TRIAL_XP_UPDATE](#player_trial_xp_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_UPDATE_RESTING](#player_update_resting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_XP_UPDATE](#player_xp_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PORTRAITS_UPDATED](#portraits_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PROVING_GROUNDS_SCORE_UPDATE](#proving_grounds_score_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PVP_TIMER_UPDATE](#pvp_timer_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RUNE_POWER_UPDATE](#rune_power_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RUNE_TYPE_UPDATE](#rune_type_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHOW_FACTION_SELECT_UI](#show_faction_select_ui) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_CONFIRMATION_PROMPT](#spell_confirmation_prompt) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_CONFIRMATION_TIMEOUT](#spell_confirmation_timeout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_ABSORB_AMOUNT_CHANGED](#unit_absorb_amount_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_AREA_CHANGED](#unit_area_changed) | ✓ | ✓ | · | · | · |
| [UNIT_ARENA_COOLDOWNS_UPDATE](#unit_arena_cooldowns_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_ATTACK](#unit_attack) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_ATTACK_POWER](#unit_attack_power) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_ATTACK_SPEED](#unit_attack_speed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_CHEAT_TOGGLE_EVENT](#unit_cheat_toggle_event) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_CLASSIFICATION_CHANGED](#unit_classification_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_COMBAT](#unit_combat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_CONNECTION](#unit_connection) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_CTR_OPTIONS](#unit_ctr_options) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_DAMAGE](#unit_damage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_DEFENSE](#unit_defense) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_DIED](#unit_died) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_DISPLAYPOWER](#unit_displaypower) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_DISTANCE_CHECK_UPDATE](#unit_distance_check_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_FACTION](#unit_faction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_FLAGS](#unit_flags) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_FORM_CHANGED](#unit_form_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_HAPPINESS](#unit_happiness) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_HEALTH](#unit_health) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_HEALTH_FREQUENT](#unit_health_frequent) | · | · | ✓ | ✓ | ✓ |
| [UNIT_HEAL_ABSORB_AMOUNT_CHANGED](#unit_heal_absorb_amount_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_HEAL_PREDICTION](#unit_heal_prediction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_INVENTORY_CHANGED](#unit_inventory_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_IN_RANGE_UPDATE](#unit_in_range_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_LEVEL](#unit_level) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_LOOT](#unit_loot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_MANA](#unit_mana) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_MAXHEALTH](#unit_maxhealth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_MAXPOWER](#unit_maxpower) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_MAX_HEALTH_MODIFIERS_CHANGED](#unit_max_health_modifiers_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_MODEL_CHANGED](#unit_model_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_NAME_UPDATE](#unit_name_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_OTHER_PARTY_CHANGED](#unit_other_party_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_PET](#unit_pet) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_PET_EXPERIENCE](#unit_pet_experience) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_PET_TRAINING_POINTS](#unit_pet_training_points) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_PHASE](#unit_phase) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_PORTRAIT_UPDATE](#unit_portrait_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_POWER_BAR_HIDE](#unit_power_bar_hide) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_POWER_BAR_SHOW](#unit_power_bar_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_POWER_BAR_TIMER_UPDATE](#unit_power_bar_timer_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_POWER_FREQUENT](#unit_power_frequent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_POWER_POINT_CHARGE](#unit_power_point_charge) | ✓ | ✓ | · | · | · |
| [UNIT_POWER_UPDATE](#unit_power_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_QUEST_LOG_CHANGED](#unit_quest_log_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_RANGEDDAMAGE](#unit_rangeddamage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_RANGED_ATTACK_POWER](#unit_ranged_attack_power) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_RESISTANCES](#unit_resistances) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_CHANNEL_START](#unit_spellcast_channel_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_CHANNEL_STOP](#unit_spellcast_channel_stop) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_CHANNEL_UPDATE](#unit_spellcast_channel_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_DELAYED](#unit_spellcast_delayed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_EMPOWER_START](#unit_spellcast_empower_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_EMPOWER_STOP](#unit_spellcast_empower_stop) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_EMPOWER_UPDATE](#unit_spellcast_empower_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_FAILED](#unit_spellcast_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_FAILED_QUIET](#unit_spellcast_failed_quiet) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_INTERRUPTED](#unit_spellcast_interrupted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_INTERRUPTIBLE](#unit_spellcast_interruptible) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_NOT_INTERRUPTIBLE](#unit_spellcast_not_interruptible) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_RETICLE_CLEAR](#unit_spellcast_reticle_clear) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_RETICLE_TARGET](#unit_spellcast_reticle_target) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_SENT](#unit_spellcast_sent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_START](#unit_spellcast_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_STOP](#unit_spellcast_stop) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELLCAST_SUCCEEDED](#unit_spellcast_succeeded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_SPELL_HASTE](#unit_spell_haste) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_STATS](#unit_stats) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_TARGET](#unit_target) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_TARGETABLE_CHANGED](#unit_targetable_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_THREAT_LIST_UPDATE](#unit_threat_list_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_THREAT_SITUATION_UPDATE](#unit_threat_situation_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_EXHAUSTION](#update_exhaustion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_MOUSEOVER_UNIT](#update_mouseover_unit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_STEALTH](#update_stealth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VEHICLE_ANGLE_UPDATE](#vehicle_angle_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ACTIVE_PLAYER_SPECIALIZATION_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ARENA_COOLDOWNS_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ARENA_CROWD_CONTROL_SPELL_UPDATE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `spellID` | `number` |  |

Flags: `SynchronousEvent`, `SecretWhenLossOfControlInfoRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `spellID` | `number` |  |
| `itemID` | `number` |  |

Flags: `SynchronousEvent`

### AUTOFOLLOW_BEGIN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SynchronousEvent`

### AUTOFOLLOW_END

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CANCEL_SUMMON

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### COMBO_TARGET_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CONFIRM_BINDER

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `areaName` | `cstring` |  |

Flags: `SynchronousEvent`

### CONFIRM_SUMMON

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `summonReason` | `number` |  |
| `skippingStartExperience` | `bool` |  |

Flags: `SynchronousEvent`

### ECLIPSE_DIRECTION_CHANGE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `direction` | `cstring` |  |

Flags: `SynchronousEvent`

### HEARTHSTONE_BOUND

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HONOR_XP_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### INCOMING_RESURRECT_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### INCOMING_SUMMON_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### KNOWN_TITLES_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### LOCALPLAYER_PET_RENAMED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### MIRROR_TIMER_PAUSE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `timerName` | `cstring` |  |
| `paused` | `number` |  |

Flags: `SynchronousEvent`

### MIRROR_TIMER_START

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `timerName` | `cstring` |  |
| `value` | `number` |  |
| `maxValue` | `number` |  |
| `scale` | `number` |  |
| `paused` | `number` |  |
| `timerLabel` | `cstring` |  |

Flags: `SynchronousEvent`

### MIRROR_TIMER_STOP

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `timerName` | `cstring` |  |

Flags: `SynchronousEvent`

### NEUTRAL_FACTION_SELECT_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### OBJECT_ENTERED_AOI

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### OBJECT_LEFT_AOI

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### PARTY_KILL

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `attackerGUID` | `WOWGUID` |  |
| `targetGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`, `SecretWhenUnitIdentityRestricted`

### PET_BAR_UPDATE_USABLE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_UI_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_CAN_GLIDE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `canGlide` | `bool` |  |

Flags: `SynchronousEvent`

### PLAYER_DAMAGE_DONE_MODS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### PLAYER_ENTER_COMBAT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_FARSIGHT_FOCUS_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_FLAGS_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### PLAYER_FOCUS_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_IMPULSE_APPLIED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_IS_GLIDING_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isGliding` | `bool` |  |

Flags: `SynchronousEvent`

### PLAYER_LEAVE_COMBAT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_LEVEL_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `oldLevel` | `number` |  |
| `newLevel` | `number` |  |
| `real` | `bool` |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `oldLevel` | `number` |  |
| `newLevel` | `number` |  |

Flags: `SynchronousEvent`

### PLAYER_LEVEL_UP

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `healthDelta` | `number` |  |
| `powerDelta` | `number` |  |
| `numNewTalents` | `number` |  |
| `numNewPvpTalentSlots` | `number` |  |
| `strengthDelta` | `number` |  |
| `agilityDelta` | `number` |  |
| `staminaDelta` | `number` |  |
| `intellectDelta` | `number` |  |
| `spiritDelta` | `number` |  |

Flags: `SynchronousEvent`

### PLAYER_MAX_LEVEL_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### PLAYER_MOUNT_DISPLAY_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_PVP_KILLS_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### PLAYER_PVP_RANK_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### PLAYER_REGEN_DISABLED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_REGEN_ENABLED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_SOFT_ENEMY_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_SOFT_FRIEND_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_SOFT_INTERACT_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `oldTarget` | `WOWGUID` |  |
| `newTarget` | `WOWGUID` |  |

Flags: `SynchronousEvent`, `SecretWhenUnitIdentityRestricted`

### PLAYER_SOFT_TARGET_INTERACTION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_SPECIALIZATION_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### PLAYER_STARTED_LOOKING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_STARTED_MOVING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_STARTED_TURNING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_STOPPED_LOOKING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_STOPPED_MOVING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_STOPPED_TURNING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_TARGET_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_TARGET_SET_ATTACKING

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `UniqueEvent`

### PLAYER_TRIAL_XP_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### PLAYER_UPDATE_RESTING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_XP_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### PORTRAITS_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### PROVING_GROUNDS_SCORE_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `points` | `number` |  |

Flags: `SynchronousEvent`

### PVP_TIMER_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### RUNE_POWER_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `runeIndex` | `number` |  |
| `added` | `bool?` |  |

Flags: `SynchronousEvent`, `SecretPayloads`

### RUNE_TYPE_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `runeIndex` | `number` |  |

Flags: `SynchronousEvent`, `SecretPayloads`

### SHOW_FACTION_SELECT_UI

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SPELL_CONFIRMATION_PROMPT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `effectValue` | `number` |  |
| `message` | `cstring` |  |
| `duration` | `number` |  |
| `currencyTypesID` | `number` |  |
| `currencyCost` | `number` |  |
| `currentDifficulty` | `number` |  |
| `displayItemID` | `number` |  |
| `itemContext` | `number` |  |
| `treasureContextLevel` | `number` |  |

Flags: `SynchronousEvent`

### SPELL_CONFIRMATION_TIMEOUT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `effectValue` | `number` |  |

Flags: `SynchronousEvent`

### UNIT_ABSORB_AMOUNT_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_AREA_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_ARENA_COOLDOWNS_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

> Only signaled when the active player is a commentator or spectator.
Flags: `SynchronousEvent`, `UniqueEvent`

### UNIT_ATTACK

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_ATTACK_POWER

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_ATTACK_SPEED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_CHEAT_TOGGLE_EVENT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UNIT_CLASSIFICATION_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_COMBAT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `event` | `cstring` |  |
| `flagText` | `cstring` |  |
| `amount` | `number` | SecretValue |
| `schoolMask` | `number` |  |

Flags: `SynchronousEvent`

### UNIT_CONNECTION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `isConnected` | `bool` |  |

Flags: `SynchronousEvent`

### UNIT_CTR_OPTIONS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_DAMAGE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_DEFENSE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_DIED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`, `SecretWhenUnitIdentityRestricted`

### UNIT_DISPLAYPOWER

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_DISTANCE_CHECK_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `isInDistance` | `bool` |  |

Flags: `SynchronousEvent`, `SecretPayloads`

### UNIT_FACTION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_FLAGS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_FORM_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### UNIT_HAPPINESS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_HEALTH

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### UNIT_HEALTH_FREQUENT

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### UNIT_HEAL_ABSORB_AMOUNT_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_HEAL_PREDICTION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_INVENTORY_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_IN_RANGE_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `isInRange` | `bool` |  |

Flags: `SynchronousEvent`, `SecretPayloads`

### UNIT_LEVEL

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### UNIT_LOOT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitGUID` | `WOWGUID` |  |
| `hasLoot` | `bool` |  |

Flags: `SynchronousEvent`

### UNIT_MANA

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_MAXHEALTH

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### UNIT_MAXPOWER

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `powerType` | `cstring` |  |

Flags: `SynchronousEvent`

### UNIT_MAX_HEALTH_MODIFIERS_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `percentMaxHealthAdjusted` | `number` |  |

Flags: `SynchronousEvent`, `SecretPayloads`, `UniqueEvent`

### UNIT_MODEL_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### UNIT_NAME_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_OTHER_PARTY_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_PET

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_PET_EXPERIENCE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_PET_TRAINING_POINTS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_PHASE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_PORTRAIT_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### UNIT_POWER_BAR_HIDE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_POWER_BAR_SHOW

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_POWER_BAR_TIMER_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `UniqueEvent`

### UNIT_POWER_FREQUENT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `powerType` | `cstring` |  |

Flags: `SynchronousEvent`

### UNIT_POWER_POINT_CHARGE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SecretWhenUnitPowerRestricted`, `UniqueEvent`

### UNIT_POWER_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `powerType` | `cstring` |  |

Flags: `SynchronousEvent`

### UNIT_QUEST_LOG_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_RANGEDDAMAGE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_RANGED_ATTACK_POWER

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_RESISTANCES

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_CHANNEL_START

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `number?` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_CHANNEL_STOP

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `interruptedBy` | `WOWGUID` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `interruptedBy` | `WOWGUID` |  |
| `castBarID` | `number?` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_CHANNEL_UPDATE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `number?` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_DELAYED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `number?` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_EMPOWER_START

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `number?` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_EMPOWER_STOP

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `complete` | `bool` |  |
| `interruptedBy` | `WOWGUID` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `complete` | `bool` |  |
| `interruptedBy` | `WOWGUID` |  |
| `castBarID` | `number?` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_EMPOWER_UPDATE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `number?` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_FAILED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `number?` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_FAILED_QUIET

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `number?` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_INTERRUPTED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `interruptedBy` | `WOWGUID` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `interruptedBy` | `WOWGUID` |  |
| `castBarID` | `number?` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_INTERRUPTIBLE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_NOT_INTERRUPTIBLE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_RETICLE_CLEAR

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

### UNIT_SPELLCAST_RETICLE_TARGET

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

### UNIT_SPELLCAST_SENT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `target` | `cstring` | ConditionalSecret |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

### UNIT_SPELLCAST_START

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `number?` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_STOP

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `number?` |  |

Flags: `SynchronousEvent`

### UNIT_SPELLCAST_SUCCEEDED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

Flags: `SynchronousEvent`, `SecretWhenUnitSpellCastRestricted`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `number?` |  |

Flags: `SynchronousEvent`

### UNIT_SPELL_HASTE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_STATS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_TARGET

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### UNIT_TARGETABLE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `UniqueEvent`

### UNIT_THREAT_LIST_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### UNIT_THREAT_SITUATION_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### UPDATE_EXHAUSTION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_MOUSEOVER_UNIT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_STEALTH

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VEHICLE_ANGLE_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `normalizedPitch` | `number` |  |
| `radians` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CorruptionEffectInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |
| `minCorruption` | `number` |  |

### PhaseReason

Lua: `Enum.PhaseReason`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `Phasing` | 0 |
| `Sharding` | 1 |
| `WarMode` | 2 |
| `ChromieTime` | 3 |
| `TimerunningHwt` | 4 |
| `RuleSet` | 5 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Phasing` | 0 |
| `Sharding` | 1 |
| `WarMode` | 2 |
| `ChromieTime` | 3 |
| `TimerunningHwt` | 4 |

### PvPUnitClassification

Lua: `Enum.PvPUnitClassification`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `FlagCarrierHorde` | 0 |
| `FlagCarrierAlliance` | 1 |
| `FlagCarrierNeutral` | 2 |
| `CartRunnerHorde` | 3 |
| `CartRunnerAlliance` | 4 |
| `AssassinHorde` | 5 |
| `AssassinAlliance` | 6 |
| `OrbCarrierBlue` | 7 |
| `OrbCarrierGreen` | 8 |
| `OrbCarrierOrange` | 9 |
| `OrbCarrierPurple` | 10 |

### UnitCastingInfoResult

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `displayName` | `string` |  |
| `textureID` | `fileID` |  |
| `startTimeMs` | `number` |  |
| `endTimeMs` | `number` |  |
| `isTradeskill` | `bool` | NeverSecret |
| `castID` | `WOWGUID` |  |
| `notInterruptible` | `bool?` |  |
| `castingSpellID` | `number` |  |
| `castBarID` | `UnitCastBarID?` | NeverSecret |
| `delayTimeMs` | `number` | NeverSecret |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `displayName` | `string` |  |
| `textureID` | `fileID` |  |
| `startTimeMs` | `number` |  |
| `endTimeMs` | `number` |  |
| `isTradeskill` | `bool` |  |
| `castID` | `WOWGUID` |  |
| `notInterruptible` | `bool?` |  |
| `castingSpellID` | `number` |  |
| `castBarID` | `number?` |  |
| `delayTimeMs` | `number` |  |

### UnitChannelInfoResult

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `displayName` | `cstring` |  |
| `textureID` | `fileID` |  |
| `startTimeMs` | `number` |  |
| `endTimeMs` | `number` |  |
| `isTradeskill` | `bool` | NeverSecret |
| `notInterruptible` | `bool?` |  |
| `spellID` | `number` |  |
| `isEmpowered` | `bool` | NeverSecret |
| `numEmpowerStages` | `number` | NeverSecret |
| `castBarID` | `UnitCastBarID?` | NeverSecret |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `displayName` | `cstring` |  |
| `textureID` | `fileID` |  |
| `startTimeMs` | `number` |  |
| `endTimeMs` | `number` |  |
| `isTradeskill` | `bool` |  |
| `notInterruptible` | `bool?` |  |
| `spellID` | `number` |  |
| `isEmpowered` | `bool` |  |
| `numEmpowerStages` | `number` |  |
| `castBarID` | `number?` |  |

### UnitCreatureFamilyResult

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `id` | `number` |  |

### UnitCreatureTypeResult

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `id` | `number` |  |

### UnitPowerBarInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `barType` | `number` |  |
| `minPower` | `number` |  |
| `startInset` | `number` |  |
| `endInset` | `number` |  |
| `smooth` | `bool` |  |
| `hideFromOthers` | `bool` |  |
| `showOnRaid` | `bool` |  |
| `opaqueSpark` | `bool` |  |
| `opaqueFlash` | `bool` |  |
| `anchorTop` | `bool` |  |
| `forcePercentage` | `bool` |  |
| `sparkUnderFrame` | `bool` |  |
| `flashAtMinPower` | `bool` |  |
| `fractionalCounter` | `bool` |  |
| `animateNumbers` | `bool` |  |
| `attachTooltipToBar` | `bool` |  |
