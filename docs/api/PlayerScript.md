# PlayerScript

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PlayerScript
- **Source file(s):** `PlayerScriptDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AcceptAreaSpiritHeal](#acceptareaspiritheal) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AcceptGuild](#acceptguild) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AcceptResurrect](#acceptresurrect) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Ambiguate](#ambiguate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AutoEquipCursorItem](#autoequipcursoritem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BeginTrade](#begintrade) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanDualWield](#candualwield) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanInspect](#caninspect) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanLootUnit](#canlootunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanPortGraveyard](#canportgraveyard) | ✓ | · | · | · | · |
| [CancelAreaSpiritHeal](#cancelareaspiritheal) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CancelPendingEquip](#cancelpendingequip) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CancelTrade](#canceltrade) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CheckInteractDistance](#checkinteractdistance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CheckTalentMasterDist](#checktalentmasterdist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearPendingBindConversionItem](#clearpendingbindconversionitem) | ✓ | ✓ | · | · | · |
| [ConfirmBarbersChoice](#confirmbarberschoice) | · | · | ✓ | ✓ | ✓ |
| [ConfirmBinder](#confirmbinder) | · | · | ✓ | ✓ | ✓ |
| [ConfirmPetUnlearn](#confirmpetunlearn) | · | · | ✓ | ✓ | ✓ |
| [ConfirmTalentWipe](#confirmtalentwipe) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConvertItemToBindToAccount](#convertitemtobindtoaccount) | ✓ | ✓ | · | · | · |
| [DeclineGuild](#declineguild) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeclineResurrect](#declineresurrect) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Dismount](#dismount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EquipPendingItem](#equippendingitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FollowUnit](#followunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllowLowLevelRaid](#getallowlowlevelraid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllowRecentAlliesSeeLocation](#getallowrecentalliesseelocation) | ✓ | ✓ | · | · | · |
| [GetAreaSpiritHealerTime](#getareaspirithealertime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetArmorPenetration](#getarmorpenetration) | ✓ | · | · | · | · |
| [GetAttackPowerForStat](#getattackpowerforstat) | ✓ | ✓ | · | · | · |
| [GetAutoDeclineGuildInvites](#getautodeclineguildinvites) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAutoDeclineNeighborhoodInvites](#getautodeclineneighborhoodinvites) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAvoidance](#getavoidance) | ✓ | ✓ | · | · | · |
| [GetBindLocation](#getbindlocation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBlockChance](#getblockchance) | ✓ | ✓ | · | · | · |
| [GetCemeteryPreference](#getcemeterypreference) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCollapsingStarCost](#getcollapsingstarcost) | ✓ | ✓ | · | · | · |
| [GetCombatRating](#getcombatrating) | ✓ | ✓ | · | · | · |
| [GetCombatRatingBonus](#getcombatratingbonus) | ✓ | ✓ | · | · | · |
| [GetCombatRatingBonusForCombatRatingValue](#getcombatratingbonusforcombatratingvalue) | ✓ | ✓ | · | · | · |
| [GetCorpseRecoveryDelay](#getcorpserecoverydelay) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCorruption](#getcorruption) | ✓ | ✓ | · | · | · |
| [GetCorruptionResistance](#getcorruptionresistance) | ✓ | ✓ | · | · | · |
| [GetCritChance](#getcritchance) | ✓ | ✓ | · | · | · |
| [GetCritChanceFromStat](#getcritchancefromstat) | ✓ | · | · | · | · |
| [GetCritChanceProvidesParryEffect](#getcritchanceprovidesparryeffect) | ✓ | ✓ | · | · | · |
| [GetDodgeChance](#getdodgechance) | ✓ | ✓ | · | · | · |
| [GetDodgeChanceFromAttribute](#getdodgechancefromattribute) | ✓ | ✓ | · | · | · |
| [GetEvictionTimeRemaining](#getevictiontimeremaining) | ✓ | · | · | · | · |
| [GetExpertise](#getexpertise) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetExpertisePercent](#getexpertisepercent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGlancingBlowChance](#getglancingblowchance) | ✓ | · | · | · | · |
| [GetGlancingBlowPenalty](#getglancingblowpenalty) | ✓ | · | · | · | · |
| [GetHaste](#gethaste) | ✓ | ✓ | · | · | · |
| [GetHealthRegen](#gethealthregen) | ✓ | · | · | · | · |
| [GetHealthRegenFromSpirit](#gethealthregenfromspirit) | ✓ | · | · | · | · |
| [GetHitModifier](#gethitmodifier) | ✓ | ✓ | · | · | · |
| [GetJailersTowerLevel](#getjailerstowerlevel) | ✓ | ✓ | · | · | · |
| [GetLifesteal](#getlifesteal) | ✓ | ✓ | · | · | · |
| [GetLootSpecialization](#getlootspecialization) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetManaRegen](#getmanaregen) | ✓ | ✓ | · | · | · |
| [GetManaRegenFromSpirit](#getmanaregenfromspirit) | ✓ | · | · | · | · |
| [GetMastery](#getmastery) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMasteryEffect](#getmasteryeffect) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxPlayerLevel](#getmaxplayerlevel) | ✓ | ✓ | · | · | · |
| [GetMeleeHaste](#getmeleehaste) | ✓ | ✓ | · | · | · |
| [GetModResilienceDamageReduction](#getmodresiliencedamagereduction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMoney](#getmoney) | ✓ | ✓ | · | · | · |
| [GetNormalizedRealmName](#getnormalizedrealmname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOffhandHitModifier](#getoffhandhitmodifier) | ✓ | · | · | · | · |
| [GetOverrideAPBySpellPower](#getoverrideapbyspellpower) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOverrideSpellPowerByAP](#getoverridespellpowerbyap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPVPDesired](#getpvpdesired) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPVPGearStatRules](#getpvpgearstatrules) | ✓ | ✓ | · | · | · |
| [GetPVPLifetimeStats](#getpvplifetimestats) | ✓ | ✓ | · | · | · |
| [GetPVPSessionStats](#getpvpsessionstats) | ✓ | ✓ | · | · | · |
| [GetPVPTimer](#getpvptimer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPVPYesterdayStats](#getpvpyesterdaystats) | ✓ | ✓ | · | · | · |
| [GetParryChance](#getparrychance) | ✓ | ✓ | · | · | · |
| [GetParryChanceFromAttribute](#getparrychancefromattribute) | ✓ | ✓ | · | · | · |
| [GetPetCritChance](#getpetcritchance) | ✓ | · | · | · | · |
| [GetPetDodgeChance](#getpetdodgechance) | ✓ | · | · | · | · |
| [GetPetHitChanceModifier](#getpethitchancemodifier) | ✓ | · | · | · | · |
| [GetPetMeleeHaste](#getpetmeleehaste) | ✓ | ✓ | · | · | · |
| [GetPetSpellBonusDamage](#getpetspellbonusdamage) | ✓ | ✓ | · | · | · |
| [GetPetSpellHitChanceModifier](#getpetspellhitchancemodifier) | ✓ | · | · | · | · |
| [GetPlayerFacing](#getplayerfacing) | ✓ | ✓ | · | · | · |
| [GetPlayerInfoByGUID](#getplayerinfobyguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPowerRegen](#getpowerregen) | ✓ | ✓ | · | · | · |
| [GetPowerRegenForPowerType](#getpowerregenforpowertype) | ✓ | ✓ | · | · | · |
| [GetPvpPowerDamage](#getpvppowerdamage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPvpPowerHealing](#getpvppowerhealing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRangedAttackPowerForStat](#getrangedattackpowerforstat) | ✓ | · | · | · | · |
| [GetRangedCritChance](#getrangedcritchance) | ✓ | ✓ | · | · | · |
| [GetRangedHaste](#getrangedhaste) | ✓ | ✓ | · | · | · |
| [GetRangedHitModifier](#getrangedhitmodifier) | ✓ | · | · | · | · |
| [GetReleaseTimeRemaining](#getreleasetimeremaining) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetResSicknessDuration](#getressicknessduration) | ✓ | ✓ | · | · | · |
| [GetRestState](#getreststate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRestrictedAccountData](#getrestrictedaccountdata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRuneCooldown](#getrunecooldown) | ✓ | ✓ | · | · | · |
| [GetRuneCount](#getrunecount) | ✓ | ✓ | · | · | · |
| [GetSheathState](#getsheathstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetShieldBlock](#getshieldblock) | ✓ | ✓ | · | · | · |
| [GetSpeed](#getspeed) | ✓ | ✓ | · | · | · |
| [GetSpellBonusDamage](#getspellbonusdamage) | ✓ | ✓ | · | · | · |
| [GetSpellBonusHealing](#getspellbonushealing) | ✓ | ✓ | · | · | · |
| [GetSpellCritChance](#getspellcritchance) | ✓ | ✓ | · | · | · |
| [GetSpellCritChanceFromStat](#getspellcritchancefromstat) | ✓ | · | · | · | · |
| [GetSpellHitModifier](#getspellhitmodifier) | ✓ | ✓ | · | · | · |
| [GetSpellPenetration](#getspellpenetration) | ✓ | ✓ | · | · | · |
| [GetSturdiness](#getsturdiness) | ✓ | ✓ | · | · | · |
| [GetTaxiBenchmarkMode](#gettaxibenchmarkmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetVersatilityBonus](#getversatilitybonus) | ✓ | ✓ | · | · | · |
| [GetXPExhaustion](#getxpexhaustion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasAPEffectsSpellPower](#hasapeffectsspellpower) | ✓ | ✓ | · | · | · |
| [HasDualWieldPenalty](#hasdualwieldpenalty) | ✓ | ✓ | · | · | · |
| [HasFullControl](#hasfullcontrol) | ✓ | ✓ | · | · | · |
| [HasIgnoreDualWieldWeapon](#hasignoredualwieldweapon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasKey](#haskey) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasNoReleaseAura](#hasnoreleaseaura) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasSPEffectsAttackPower](#hasspeffectsattackpower) | ✓ | ✓ | · | · | · |
| [InitiateTrade](#initiatetrade) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAccountSecured](#isaccountsecured) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAdvancedFlyableArea](#isadvancedflyablearea) | ✓ | ✓ | · | · | · |
| [IsCemeterySelectionAvailable](#iscemeteryselectionavailable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsCharacterNewlyBoosted](#ischaracternewlyboosted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDrivableArea](#isdrivablearea) | ✓ | ✓ | · | · | · |
| [IsDualWielding](#isdualwielding) | ✓ | ✓ | · | · | · |
| [IsFlyableArea](#isflyablearea) | ✓ | ✓ | · | · | · |
| [IsGuildLeader](#isguildleader) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInGuild](#isinguild) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInJailersTower](#isinjailerstower) | ✓ | ✓ | · | · | · |
| [IsIndoors](#isindoors) | ✓ | ✓ | · | · | · |
| [IsInsane](#isinsane) | ✓ | ✓ | · | · | · |
| [IsItemPreferredArmorType](#isitempreferredarmortype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsJailersTowerLayerTimeLocked](#isjailerstowerlayertimelocked) | ✓ | ✓ | · | · | · |
| [IsLoggedIn](#isloggedin) | ✓ | ✓ | · | · | · |
| [IsMounted](#ismounted) | ✓ | ✓ | · | · | · |
| [IsOnGroundFloorInJailersTower](#isongroundfloorinjailerstower) | ✓ | ✓ | · | · | · |
| [IsOutOfBounds](#isoutofbounds) | ✓ | ✓ | · | · | · |
| [IsOutdoors](#isoutdoors) | ✓ | ✓ | · | · | · |
| [IsPVPTimerRunning](#ispvptimerrunning) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPlayerInWorld](#isplayerinworld) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPlayerMoving](#isplayermoving) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRangedWeapon](#israngedweapon) | ✓ | ✓ | · | · | · |
| [IsResting](#isresting) | ✓ | ✓ | · | · | · |
| [IsRestrictedAccount](#isrestrictedaccount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsStealthed](#isstealthed) | ✓ | ✓ | · | · | · |
| [IsXPUserDisabled](#isxpuserdisabled) | ✓ | ✓ | · | · | · |
| [NoPlayTime](#noplaytime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NotifyInspect](#notifyinspect) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PartialPlayTime](#partialplaytime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerCanTeleport](#playercanteleport) | ✓ | ✓ | · | · | · |
| [PlayerEffectiveAttackPower](#playereffectiveattackpower) | ✓ | ✓ | · | · | · |
| [PlayerGetTimerunningSeasonID](#playergettimerunningseasonid) | ✓ | ✓ | · | · | · |
| [PlayerIsInCombat](#playerisincombat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerIsTimerunning](#playeristimerunning) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PortGraveyard](#portgraveyard) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RandomRoll](#randomroll) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReagentsFromBankAllowed](#reagentsfrombankallowed) | ✓ | · | · | · | · |
| [RepopMe](#repopme) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestTimePlayed](#requesttimeplayed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RespondInstanceLock](#respondinstancelock) | ✓ | ✓ | · | · | · |
| [ResurrectGetOfferer](#resurrectgetofferer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResurrectHasSickness](#resurrecthassickness) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResurrectHasTimer](#resurrecthastimer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RetrieveCorpse](#retrievecorpse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAllowLowLevelRaid](#setallowlowlevelraid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAllowRecentAlliesSeeLocation](#setallowrecentalliesseelocation) | ✓ | ✓ | · | · | · |
| [SetAutoDeclineGuildInvites](#setautodeclineguildinvites) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAutoDeclineNeighborhoodInvites](#setautodeclineneighborhoodinvites) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCemeteryPreference](#setcemeterypreference) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetLootSpecialization](#setlootspecialization) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTaxiBenchmarkMode](#settaxibenchmarkmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldDisplayRaidRolesInSocialFrame](#shoulddisplayraidrolesinsocialframe) | ✓ | · | · | · | · |
| [ShouldDisplayStoryModeTooltipInSocialFrame](#shoulddisplaystorymodetooltipinsocialframe) | ✓ | · | · | · | · |
| [ShouldShowIslandsWeeklyPOI](#shouldshowislandsweeklypoi) | ✓ | ✓ | · | · | · |
| [ShouldShowSpecialSplashScreen](#shouldshowspecialsplashscreen) | ✓ | ✓ | · | · | · |
| [ShowCloak](#showcloak) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShowHelm](#showhelm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShowingCloak](#showingcloak) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShowingHelm](#showinghelm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SitStandOrDescendStart](#sitstandordescendstart) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SplashFrameCanBeShown](#splashframecanbeshown) | ✓ | ✓ | · | · | · |
| [StartAttack](#startattack) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StopAttack](#stopattack) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Stuck](#stuck) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TimeoutResurrect](#timeoutresurrect) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ToggleSelfHighlight](#toggleselfhighlight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ToggleSheath](#togglesheath) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ToggleSit](#togglesit) | ✓ | · | · | · | · |

### AcceptAreaSpiritHeal

**Versions:** all flavors `[FRETM]`

```lua
AcceptAreaSpiritHeal()
```

### AcceptGuild

**Versions:** all flavors `[FRETM]`

```lua
AcceptGuild()
```

### AcceptResurrect

**Versions:** all flavors `[FRETM]`

```lua
AcceptResurrect()
```

### Ambiguate

**Versions:** all flavors `[FRETM]`

```lua
result = Ambiguate(fullName, context)
```

| Argument | Type | Notes |
|---|---|---|
| `fullName` | `cstring` |  |
| `context` | `cstring` | NeverSecret |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### AutoEquipCursorItem

**Versions:** all flavors `[FRETM]`

```lua
AutoEquipCursorItem()
```

### BeginTrade

**Versions:** all flavors `[FRETM]`

```lua
BeginTrade()
```

### CanDualWield

**Versions:** all flavors `[FRETM]`

```lua
result = CanDualWield()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### CanInspect

**Versions:** all flavors `[FRETM]`

```lua
result = CanInspect(targetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `targetGUID` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### CanLootUnit

**Versions:** all flavors `[FRETM]`

```lua
hasLoot, canLoot = CanLootUnit(targetUnit)
```

| Argument | Type | Notes |
|---|---|---|
| `targetUnit` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `hasLoot` | `bool` |  |
| `canLoot` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### CanPortGraveyard

**Versions:** Forever `[F----]`

```lua
canPortGraveyard = CanPortGraveyard()
```

| Return | Type | Notes |
|---|---|---|
| `canPortGraveyard` | `bool` |  |

### CancelAreaSpiritHeal

**Versions:** all flavors `[FRETM]`

```lua
CancelAreaSpiritHeal()
```

### CancelPendingEquip

**Versions:** all flavors `[FRETM]`

```lua
CancelPendingEquip(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### CancelTrade

**Versions:** all flavors `[FRETM]`

```lua
CancelTrade()
```

### CheckInteractDistance

**Versions:** all flavors `[FRETM]`

```lua
result = CheckInteractDistance(unitGUID, distIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `unitGUID` | `UnitToken` |  |
| `distIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### CheckTalentMasterDist

**Versions:** all flavors `[FRETM]`

```lua
result = CheckTalentMasterDist()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ClearPendingBindConversionItem

**Versions:** Forever, Retail `[FR---]`

```lua
ClearPendingBindConversionItem()
```

### ConfirmBarbersChoice

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
ConfirmBarbersChoice()
```

### ConfirmBinder

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
ConfirmBinder()
```

### ConfirmPetUnlearn

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
ConfirmPetUnlearn()
```

### ConfirmTalentWipe

**Versions:** all flavors `[FRETM]`

```lua
ConfirmTalentWipe()
```

### ConvertItemToBindToAccount

**Versions:** Forever, Retail `[FR---]`

```lua
ConvertItemToBindToAccount()
```

### DeclineGuild

**Versions:** all flavors `[FRETM]`

```lua
DeclineGuild()
```

### DeclineResurrect

**Versions:** all flavors `[FRETM]`

```lua
DeclineResurrect()
```

### Dismount

**Versions:** all flavors `[FRETM]`

```lua
Dismount()
```

### EquipPendingItem

**Versions:** all flavors `[FRETM]`

```lua
EquipPendingItem(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FollowUnit

**Versions:** all flavors `[FRETM]`

```lua
FollowUnit(name, exactMatch)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `0` |
| `exactMatch` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetAllowLowLevelRaid

**Versions:** all flavors `[FRETM]`

```lua
result = GetAllowLowLevelRaid()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetAllowRecentAlliesSeeLocation

**Versions:** Forever, Retail `[FR---]`

```lua
allowRecentAlliesSeeLocation = GetAllowRecentAlliesSeeLocation()
```

| Return | Type | Notes |
|---|---|---|
| `allowRecentAlliesSeeLocation` | `bool` |  |

### GetAreaSpiritHealerTime

**Versions:** all flavors `[FRETM]`

```lua
result = GetAreaSpiritHealerTime()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetArmorPenetration

**Versions:** Forever `[F----]`

```lua
result = GetArmorPenetration()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetAttackPowerForStat

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetAttackPowerForStat(stat, value)
```

| Argument | Type | Notes |
|---|---|---|
| `stat` | `luaIndex` |  |
| `value` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetAutoDeclineGuildInvites

**Versions:** all flavors `[FRETM]`

```lua
result = GetAutoDeclineGuildInvites()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetAutoDeclineNeighborhoodInvites

**Versions:** all flavors `[FRETM]`

```lua
result = GetAutoDeclineNeighborhoodInvites()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetAvoidance

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetAvoidance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetBindLocation

**Versions:** all flavors `[FRETM]`

```lua
result = GetBindLocation()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

### GetBlockChance

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetBlockChance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetCemeteryPreference

**Versions:** all flavors `[FRETM]`

```lua
result = GetCemeteryPreference()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetCollapsingStarCost

**Versions:** Forever, Retail `[FR---]`

```lua
cost = GetCollapsingStarCost()
```

| Return | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

### GetCombatRating

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetCombatRating(ratingIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `ratingIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetCombatRatingBonus

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetCombatRatingBonus(ratingIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `ratingIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetCombatRatingBonusForCombatRatingValue

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetCombatRatingBonusForCombatRatingValue(ratingIndex, value)
```

| Argument | Type | Notes |
|---|---|---|
| `ratingIndex` | `luaIndex` |  |
| `value` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetCorpseRecoveryDelay

**Versions:** all flavors `[FRETM]`

```lua
result = GetCorpseRecoveryDelay()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetCorruption

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetCorruption()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetCorruptionResistance

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetCorruptionResistance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetCritChance

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetCritChance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetCritChanceFromStat

**Versions:** Forever `[F----]`

```lua
critChance = GetCritChanceFromStat(stat, value)
```

| Argument | Type | Notes |
|---|---|---|
| `stat` | `luaIndex` |  |
| `value` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `critChance` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetCritChanceProvidesParryEffect

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetCritChanceProvidesParryEffect()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetDodgeChance

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetDodgeChance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetDodgeChanceFromAttribute

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetDodgeChanceFromAttribute()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetEvictionTimeRemaining

**Versions:** Forever `[F----]`

```lua
result = GetEvictionTimeRemaining()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetExpertise

**Versions:** all flavors `[FRETM]`

```lua
mainhandExpertise, offhandExpertise, rangedExpertise = GetExpertise()
```

| Return | Type | Notes |
|---|---|---|
| `mainhandExpertise` | `number` |  |
| `offhandExpertise` | `number` |  |
| `rangedExpertise` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetExpertisePercent

**Versions:** all flavors `[FRETM]`

```lua
mainhandExpertisePercent, offhandExpertisePercent, rangedExpertisePercent = GetExpertisePercent()
```

| Return | Type | Notes |
|---|---|---|
| `mainhandExpertisePercent` | `number` |  |
| `offhandExpertisePercent` | `number` |  |
| `rangedExpertisePercent` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetGlancingBlowChance

**Versions:** Forever `[F----]`

```lua
result = GetGlancingBlowChance(playerWeaponSkill?, targetDefenseSkill)
```

> If no playerWeaponSkill value is provided, uses the skill value for the player's main hand weapon/shapeshift form.

| Argument | Type | Notes |
|---|---|---|
| `playerWeaponSkill` | `number?` |  |
| `targetDefenseSkill` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetGlancingBlowPenalty

**Versions:** Forever `[F----]`

```lua
result = GetGlancingBlowPenalty(playerWeaponSkill?, targetDefenseSkill)
```

> If no playerWeaponSkill value is provided, uses the skill value for the player's main hand weapon/shapeshift form.

| Argument | Type | Notes |
|---|---|---|
| `playerWeaponSkill` | `number?` |  |
| `targetDefenseSkill` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetHaste

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetHaste()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetHealthRegen

**Versions:** Forever `[F----]`

```lua
healthRegen, combatHealthRegen = GetHealthRegen()
```

| Return | Type | Notes |
|---|---|---|
| `healthRegen` | `number` |  |
| `combatHealthRegen` | `number` |  |

### GetHealthRegenFromSpirit

**Versions:** Forever `[F----]`

```lua
healthRegen, combatHealthRegen = GetHealthRegenFromSpirit()
```

| Return | Type | Notes |
|---|---|---|
| `healthRegen` | `number` |  |
| `combatHealthRegen` | `number` |  |

### GetHitModifier

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetHitModifier()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetJailersTowerLevel

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetJailersTowerLevel()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetLifesteal

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetLifesteal()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetLootSpecialization

**Versions:** all flavors `[FRETM]`

```lua
specializationID = GetLootSpecialization()
```

| Return | Type | Notes |
|---|---|---|
| `specializationID` | `number` |  |

### GetManaRegen

**Versions:** Forever, Retail `[FR---]`

```lua
baseManaRegen, castingManaRegen = GetManaRegen()
```

| Return | Type | Notes |
|---|---|---|
| `baseManaRegen` | `number` |  |
| `castingManaRegen` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetManaRegenFromSpirit

**Versions:** Forever `[F----]`

```lua
powerRegen, combatPowerRegen = GetManaRegenFromSpirit()
```

| Return | Type | Notes |
|---|---|---|
| `powerRegen` | `number` |  |
| `combatPowerRegen` | `number` |  |

### GetMastery

**Versions:** all flavors `[FRETM]`

```lua
result = GetMastery()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetMasteryEffect

**Versions:** all flavors `[FRETM]`

```lua
masteryEffect, bonusCoefficient = GetMasteryEffect()
```

| Return | Type | Notes |
|---|---|---|
| `masteryEffect` | `number` |  |
| `bonusCoefficient` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetMaxPlayerLevel

**Versions:** Forever, Retail `[FR---]`

```lua
maxPlayerLevel = GetMaxPlayerLevel()
```

| Return | Type | Notes |
|---|---|---|
| `maxPlayerLevel` | `number` |  |

### GetMeleeHaste

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetMeleeHaste()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetModResilienceDamageReduction

**Versions:** all flavors `[FRETM]`

```lua
result = GetModResilienceDamageReduction()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetMoney

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetMoney()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetNormalizedRealmName

**Versions:** all flavors `[FRETM]`

```lua
result = GetNormalizedRealmName()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

### GetOffhandHitModifier

**Versions:** Forever `[F----]`

```lua
result = GetOffhandHitModifier()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetOverrideAPBySpellPower

**Versions:** all flavors `[FRETM]`

```lua
result = GetOverrideAPBySpellPower()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetOverrideSpellPowerByAP

**Versions:** all flavors `[FRETM]`

```lua
result = GetOverrideSpellPowerByAP()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPVPDesired

**Versions:** all flavors `[FRETM]`

```lua
result = GetPVPDesired()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetPVPGearStatRules

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetPVPGearStatRules()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetPVPLifetimeStats

**Versions:** Forever, Retail `[FR---]`

```lua
lifetimeHonorableKills, lifetimeMaxPVPRank = GetPVPLifetimeStats()
```

| Return | Type | Notes |
|---|---|---|
| `lifetimeHonorableKills` | `number` |  |
| `lifetimeMaxPVPRank` | [`PvPRanks`](PvpInfoConstants.md#pvpranks) |  |

### GetPVPSessionStats

**Versions:** Forever, Retail `[FR---]`

```lua
honorableKills, dishonorableKills = GetPVPSessionStats()
```

| Return | Type | Notes |
|---|---|---|
| `honorableKills` | `number` |  |
| `dishonorableKills` | `number` |  |

### GetPVPTimer

**Versions:** all flavors `[FRETM]`

```lua
result = GetPVPTimer()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetPVPYesterdayStats

**Versions:** Forever, Retail `[FR---]`

```lua
honorableKills, dishonorableKills = GetPVPYesterdayStats()
```

| Return | Type | Notes |
|---|---|---|
| `honorableKills` | `number` |  |
| `dishonorableKills` | `number` |  |

### GetParryChance

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetParryChance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetParryChanceFromAttribute

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetParryChanceFromAttribute()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPetCritChance

**Versions:** Forever `[F----]`

```lua
meleeCrit, spellCrit = GetPetCritChance()
```

| Return | Type | Notes |
|---|---|---|
| `meleeCrit` | `number` |  |
| `spellCrit` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPetDodgeChance

**Versions:** Forever `[F----]`

```lua
result = GetPetDodgeChance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPetHitChanceModifier

**Versions:** Forever `[F----]`

```lua
result = GetPetHitChanceModifier()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPetMeleeHaste

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetPetMeleeHaste()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPetSpellBonusDamage

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetPetSpellBonusDamage()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPetSpellHitChanceModifier

**Versions:** Forever `[F----]`

```lua
result = GetPetSpellHitChanceModifier()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPlayerFacing

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetPlayerFacing()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

### GetPlayerInfoByGUID

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
localizedClass, englishClass, localizedRace, englishRace, sex, name, realmName, level = GetPlayerInfoByGUID(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `localizedClass` | `cstring` |  |
| `englishClass` | `cstring` |  |
| `localizedRace` | `cstring` |  |
| `englishRace` | `cstring` |  |
| `sex` | `number` |  |
| `name` | `string` |  |
| `realmName` | `cstring` |  |
| `level` | `number?` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

**Signature in Retail:**

```lua
localizedClass, englishClass, localizedRace, englishRace, sex, name, realmName, level = GetPlayerInfoByGUID(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `localizedClass` | `cstring` |  |
| `englishClass` | `cstring` |  |
| `localizedRace` | `cstring` |  |
| `englishRace` | `cstring` |  |
| `sex` | `number` |  |
| `name` | `cstring` |  |
| `realmName` | `cstring` |  |
| `level` | `number?` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

**Signature in Era, TBC, MoP:**

```lua
localizedClass, englishClass, localizedRace, englishRace, sex, name, realmName = GetPlayerInfoByGUID(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `localizedClass` | `cstring` |  |
| `englishClass` | `cstring` |  |
| `localizedRace` | `cstring` |  |
| `englishRace` | `cstring` |  |
| `sex` | `number` |  |
| `name` | `cstring` |  |
| `realmName` | `cstring` |  |

Flags: `MayReturnNothing`

### GetPowerRegen

**Versions:** Forever, Retail `[FR---]`

```lua
basePowerRegen, castingPowerRegen = GetPowerRegen()
```

| Return | Type | Notes |
|---|---|---|
| `basePowerRegen` | `number` |  |
| `castingPowerRegen` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPowerRegenForPowerType

**Versions:** Forever, Retail `[FR---]`

```lua
basePowerRegen, castingPowerRegen = GetPowerRegenForPowerType(powerType)
```

| Argument | Type | Notes |
|---|---|---|
| `powerType` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `basePowerRegen` | `number` |  |
| `castingPowerRegen` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetPvpPowerDamage

**Versions:** all flavors `[FRETM]`

```lua
result = GetPvpPowerDamage()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPvpPowerHealing

**Versions:** all flavors `[FRETM]`

```lua
result = GetPvpPowerHealing()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetRangedAttackPowerForStat

**Versions:** Forever `[F----]`

```lua
result = GetRangedAttackPowerForStat(stat, value)
```

| Argument | Type | Notes |
|---|---|---|
| `stat` | `luaIndex` |  |
| `value` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetRangedCritChance

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetRangedCritChance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetRangedHaste

**Versions:** Forever, Retail `[FR---]`

**Signature in Forever:**

```lua
result, quiverHaste = GetRangedHaste()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |
| `quiverHaste` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

**Signature in Retail:**

```lua
result = GetRangedHaste()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetRangedHitModifier

**Versions:** Forever `[F----]`

```lua
result = GetRangedHitModifier()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetReleaseTimeRemaining

**Versions:** all flavors `[FRETM]`

```lua
result = GetReleaseTimeRemaining()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetResSicknessDuration

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetResSicknessDuration()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `string?` |  |

### GetRestState

**Versions:** all flavors `[FRETM]`

```lua
exhaustionID, name, factor = GetRestState()
```

| Return | Type | Notes |
|---|---|---|
| `exhaustionID` | `number` |  |
| `name` | `cstring` |  |
| `factor` | `number` |  |

Flags: `MayReturnNothing`

### GetRestrictedAccountData

**Versions:** all flavors `[FRETM]`

```lua
maxLevel, maxMoney, professionCap = GetRestrictedAccountData()
```

| Return | Type | Notes |
|---|---|---|
| `maxLevel` | `number` |  |
| `maxMoney` | `WOWMONEY` |  |
| `professionCap` | `number` |  |

### GetRuneCooldown

**Versions:** Forever, Retail `[FR---]`

```lua
startTime, duration, isRuneReady = GetRuneCooldown(runeIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `runeIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `isRuneReady` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### GetRuneCount

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetRuneCount(runeIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `runeIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### GetSheathState

**Versions:** all flavors `[FRETM]`

```lua
result = GetSheathState()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

### GetShieldBlock

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetShieldBlock()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetSpeed

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetSpeed()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetSpellBonusDamage

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetSpellBonusDamage(school)
```

| Argument | Type | Notes |
|---|---|---|
| `school` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetSpellBonusHealing

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetSpellBonusHealing()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetSpellCritChance

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetSpellCritChance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetSpellCritChanceFromStat

**Versions:** Forever `[F----]`

```lua
spellCritChance = GetSpellCritChanceFromStat(stat, value)
```

| Argument | Type | Notes |
|---|---|---|
| `stat` | `luaIndex` |  |
| `value` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `spellCritChance` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetSpellHitModifier

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetSpellHitModifier()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetSpellPenetration

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetSpellPenetration()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetSturdiness

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetSturdiness()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetTaxiBenchmarkMode

**Versions:** all flavors `[FRETM]`

```lua
result = GetTaxiBenchmarkMode()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetVersatilityBonus

**Versions:** Forever, Retail `[FR---]`

```lua
result = GetVersatilityBonus(combatRating)
```

| Argument | Type | Notes |
|---|---|---|
| `combatRating` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`, `SecretArguments=AllowedWhenUntainted`

### GetXPExhaustion

**Versions:** all flavors `[FRETM]`

```lua
result = GetXPExhaustion()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

### HasAPEffectsSpellPower

**Versions:** Forever, Retail `[FR---]`

```lua
result = HasAPEffectsSpellPower()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### HasDualWieldPenalty

**Versions:** Forever, Retail `[FR---]`

```lua
result = HasDualWieldPenalty()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### HasFullControl

**Versions:** Forever, Retail `[FR---]`

```lua
result = HasFullControl()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### HasIgnoreDualWieldWeapon

**Versions:** all flavors `[FRETM]`

```lua
result = HasIgnoreDualWieldWeapon()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### HasKey

**Versions:** all flavors `[FRETM]`

```lua
hasKey = HasKey()
```

| Return | Type | Notes |
|---|---|---|
| `hasKey` | `bool` |  |

### HasNoReleaseAura

**Versions:** all flavors `[FRETM]`

```lua
hasCannotReleaseEffect, longestDuration, hasUntilCancelledDuration = HasNoReleaseAura()
```

| Return | Type | Notes |
|---|---|---|
| `hasCannotReleaseEffect` | `bool` |  |
| `longestDuration` | `number` |  |
| `hasUntilCancelledDuration` | `bool` |  |

### HasSPEffectsAttackPower

**Versions:** Forever, Retail `[FR---]`

```lua
result = HasSPEffectsAttackPower()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### InitiateTrade

**Versions:** all flavors `[FRETM]`

```lua
InitiateTrade(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsAccountSecured

**Versions:** all flavors `[FRETM]`

```lua
result = IsAccountSecured()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsAdvancedFlyableArea

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsAdvancedFlyableArea()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsCemeterySelectionAvailable

**Versions:** all flavors `[FRETM]`

```lua
result = IsCemeterySelectionAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsCharacterNewlyBoosted

**Versions:** all flavors `[FRETM]`

```lua
newlyBoosted = IsCharacterNewlyBoosted()
```

| Return | Type | Notes |
|---|---|---|
| `newlyBoosted` | `bool` |  |

### IsDrivableArea

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsDrivableArea()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsDualWielding

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsDualWielding()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsFlyableArea

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsFlyableArea()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsGuildLeader

**Versions:** all flavors `[FRETM]`

```lua
result = IsGuildLeader()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsInGuild

**Versions:** all flavors `[FRETM]`

```lua
result = IsInGuild()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsInJailersTower

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsInJailersTower()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsIndoors

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsIndoors()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsInsane

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsInsane()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsItemPreferredArmorType

**Versions:** all flavors `[FRETM]`

```lua
isItemPreferredArmorType = IsItemPreferredArmorType(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isItemPreferredArmorType` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsJailersTowerLayerTimeLocked

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsJailersTowerLayerTimeLocked(layerLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `layerLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsLoggedIn

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsLoggedIn()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsMounted

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsMounted()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsOnGroundFloorInJailersTower

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsOnGroundFloorInJailersTower()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsOutOfBounds

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsOutOfBounds()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsOutdoors

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsOutdoors()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsPVPTimerRunning

**Versions:** all flavors `[FRETM]`

```lua
result = IsPVPTimerRunning()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsPlayerInWorld

**Versions:** all flavors `[FRETM]`

```lua
result = IsPlayerInWorld()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsPlayerMoving

**Versions:** all flavors `[FRETM]`

```lua
result = IsPlayerMoving()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsRangedWeapon

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsRangedWeapon()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsResting

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsResting()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsRestrictedAccount

**Versions:** all flavors `[FRETM]`

```lua
result = IsRestrictedAccount()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsStealthed

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsStealthed()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsXPUserDisabled

**Versions:** Forever, Retail `[FR---]`

```lua
result = IsXPUserDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### NoPlayTime

**Versions:** all flavors `[FRETM]`

```lua
result = NoPlayTime()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool?` |  |

### NotifyInspect

**Versions:** all flavors `[FRETM]`

```lua
NotifyInspect(targetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `targetGUID` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### PartialPlayTime

**Versions:** all flavors `[FRETM]`

```lua
result = PartialPlayTime()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool?` |  |

### PlayerCanTeleport

**Versions:** Forever, Retail `[FR---]`

```lua
result = PlayerCanTeleport()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### PlayerEffectiveAttackPower

**Versions:** Forever, Retail `[FR---]`

```lua
mainHandAttackPower, offHandAttackPower, rangedAttackPower, baseAttackPower, baseRangedAttackPower = PlayerEffectiveAttackPower()
```

| Return | Type | Notes |
|---|---|---|
| `mainHandAttackPower` | `number` |  |
| `offHandAttackPower` | `number` |  |
| `rangedAttackPower` | `number` |  |
| `baseAttackPower` | `number` |  |
| `baseRangedAttackPower` | `number` |  |

Flags: `MayReturnNothing`, `SecretWhenUnitStatsRestricted`

### PlayerGetTimerunningSeasonID

**Versions:** Forever, Retail `[FR---]`

```lua
timerunningSeasonID = PlayerGetTimerunningSeasonID()
```

| Return | Type | Notes |
|---|---|---|
| `timerunningSeasonID` | `number?` |  |

### PlayerIsInCombat

**Versions:** all flavors `[FRETM]`

```lua
playerIsInCombat = PlayerIsInCombat()
```

| Return | Type | Notes |
|---|---|---|
| `playerIsInCombat` | `bool` |  |

### PlayerIsTimerunning

**Versions:** all flavors `[FRETM]`

```lua
playerIsTimerunning = PlayerIsTimerunning()
```

| Return | Type | Notes |
|---|---|---|
| `playerIsTimerunning` | `bool` |  |

### PortGraveyard

**Versions:** all flavors `[FRETM]`

```lua
PortGraveyard()
```

### RandomRoll

**Versions:** all flavors `[FRETM]`

```lua
RandomRoll(min, max)
```

| Argument | Type | Notes |
|---|---|---|
| `min` | `number` |  |
| `max` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ReagentsFromBankAllowed

**Versions:** Forever `[F----]`

```lua
allowed = ReagentsFromBankAllowed()
```

| Return | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

### RepopMe

**Versions:** all flavors `[FRETM]`

```lua
RepopMe()
```

### RequestTimePlayed

**Versions:** all flavors `[FRETM]`

```lua
RequestTimePlayed()
```

### RespondInstanceLock

**Versions:** Forever, Retail `[FR---]`

```lua
RespondInstanceLock(acceptLock)
```

| Argument | Type | Notes |
|---|---|---|
| `acceptLock` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ResurrectGetOfferer

**Versions:** all flavors `[FRETM]`

```lua
name = ResurrectGetOfferer()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

### ResurrectHasSickness

**Versions:** all flavors `[FRETM]`

```lua
result = ResurrectHasSickness()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ResurrectHasTimer

**Versions:** all flavors `[FRETM]`

```lua
result = ResurrectHasTimer()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### RetrieveCorpse

**Versions:** all flavors `[FRETM]`

```lua
RetrieveCorpse()
```

### SetAllowLowLevelRaid

**Versions:** all flavors `[FRETM]`

```lua
SetAllowLowLevelRaid(allow)
```

| Argument | Type | Notes |
|---|---|---|
| `allow` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAllowRecentAlliesSeeLocation

**Versions:** Forever, Retail `[FR---]`

```lua
SetAllowRecentAlliesSeeLocation(allowRecentAlliesSeeLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `allowRecentAlliesSeeLocation` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAutoDeclineGuildInvites

**Versions:** all flavors `[FRETM]`

```lua
SetAutoDeclineGuildInvites(allow)
```

| Argument | Type | Notes |
|---|---|---|
| `allow` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAutoDeclineNeighborhoodInvites

**Versions:** all flavors `[FRETM]`

```lua
SetAutoDeclineNeighborhoodInvites(allow)
```

| Argument | Type | Notes |
|---|---|---|
| `allow` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCemeteryPreference

**Versions:** all flavors `[FRETM]`

```lua
SetCemeteryPreference(cemetaryID)
```

| Argument | Type | Notes |
|---|---|---|
| `cemetaryID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetLootSpecialization

**Versions:** all flavors `[FRETM]`

```lua
SetLootSpecialization(specializationID)
```

| Argument | Type | Notes |
|---|---|---|
| `specializationID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaxiBenchmarkMode

**Versions:** all flavors `[FRETM]`

```lua
SetTaxiBenchmarkMode(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### ShouldDisplayRaidRolesInSocialFrame

**Versions:** Forever `[F----]`

```lua
result = ShouldDisplayRaidRolesInSocialFrame()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ShouldDisplayStoryModeTooltipInSocialFrame

**Versions:** Forever `[F----]`

```lua
result = ShouldDisplayStoryModeTooltipInSocialFrame()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ShouldShowIslandsWeeklyPOI

**Versions:** Forever, Retail `[FR---]`

```lua
result = ShouldShowIslandsWeeklyPOI()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ShouldShowSpecialSplashScreen

**Versions:** Forever, Retail `[FR---]`

```lua
result = ShouldShowSpecialSplashScreen()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ShowCloak

**Versions:** all flavors `[FRETM]`

```lua
ShowCloak(show)
```

| Argument | Type | Notes |
|---|---|---|
| `show` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ShowHelm

**Versions:** all flavors `[FRETM]`

```lua
ShowHelm(show)
```

| Argument | Type | Notes |
|---|---|---|
| `show` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ShowingCloak

**Versions:** all flavors `[FRETM]`

```lua
result = ShowingCloak()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ShowingHelm

**Versions:** all flavors `[FRETM]`

```lua
result = ShowingHelm()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### SitStandOrDescendStart

**Versions:** all flavors `[FRETM]`

```lua
SitStandOrDescendStart()
```

Flags: `HasRestrictions`

### SplashFrameCanBeShown

**Versions:** Forever, Retail `[FR---]`

```lua
result = SplashFrameCanBeShown()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### StartAttack

**Versions:** all flavors `[FRETM]`

```lua
StartAttack(name, exactMatch)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `0` |
| `exactMatch` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### StopAttack

**Versions:** all flavors `[FRETM]`

```lua
StopAttack()
```

### Stuck

**Versions:** all flavors `[FRETM]`

```lua
Stuck()
```

### TimeoutResurrect

**Versions:** all flavors `[FRETM]`

```lua
TimeoutResurrect()
```

### ToggleSelfHighlight

**Versions:** all flavors `[FRETM]`

```lua
enabled = ToggleSelfHighlight()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### ToggleSheath

**Versions:** all flavors `[FRETM]`

```lua
ToggleSheath()
```

### ToggleSit

**Versions:** Forever `[F----]`

```lua
ToggleSit()
```

Flags: `HasRestrictions`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [PLAYER_IN_COMBAT_CHANGED](#player_in_combat_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_TARGET_DIED](#player_target_died) | ✓ | ✓ | ✓ | ✓ | ✓ |

### PLAYER_IN_COMBAT_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `inCombat` | `bool` |  |

Flags: `SynchronousEvent`

### PLAYER_TARGET_DIED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### PlayerAttackPowerInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `mainHandAttackPower` | `number` |  |
| `offHandAttackPower` | `number` |  |
| `rangedAttackPower` | `number` |  |
| `baseAttackPower` | `number` |  |
| `baseRangedAttackPower` | `number` |  |
