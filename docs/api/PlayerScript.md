# PlayerScript

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PlayerScript
- **Source file(s):** `PlayerScriptDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AcceptAreaSpiritHeal](#acceptareaspiritheal) | ✓ | ✓ | ✓ | ✓ |
| [AcceptGuild](#acceptguild) | ✓ | ✓ | ✓ | ✓ |
| [AcceptResurrect](#acceptresurrect) | ✓ | ✓ | ✓ | ✓ |
| [Ambiguate](#ambiguate) | ✓ | ✓ | ✓ | ✓ |
| [AutoEquipCursorItem](#autoequipcursoritem) | ✓ | ✓ | ✓ | ✓ |
| [BeginTrade](#begintrade) | ✓ | ✓ | ✓ | ✓ |
| [CanDualWield](#candualwield) | ✓ | ✓ | ✓ | ✓ |
| [CanInspect](#caninspect) | ✓ | ✓ | ✓ | ✓ |
| [CanLootUnit](#canlootunit) | ✓ | ✓ | ✓ | ✓ |
| [CancelAreaSpiritHeal](#cancelareaspiritheal) | ✓ | ✓ | ✓ | ✓ |
| [CancelPendingEquip](#cancelpendingequip) | ✓ | ✓ | ✓ | ✓ |
| [CancelTrade](#canceltrade) | ✓ | ✓ | ✓ | ✓ |
| [CheckInteractDistance](#checkinteractdistance) | ✓ | ✓ | ✓ | ✓ |
| [CheckTalentMasterDist](#checktalentmasterdist) | ✓ | ✓ | ✓ | ✓ |
| [ClearPendingBindConversionItem](#clearpendingbindconversionitem) | ✓ | · | · | · |
| [ConfirmBarbersChoice](#confirmbarberschoice) | · | ✓ | ✓ | ✓ |
| [ConfirmBinder](#confirmbinder) | · | ✓ | ✓ | ✓ |
| [ConfirmPetUnlearn](#confirmpetunlearn) | · | ✓ | ✓ | ✓ |
| [ConfirmTalentWipe](#confirmtalentwipe) | ✓ | ✓ | ✓ | ✓ |
| [ConvertItemToBindToAccount](#convertitemtobindtoaccount) | ✓ | · | · | · |
| [DeclineGuild](#declineguild) | ✓ | ✓ | ✓ | ✓ |
| [DeclineResurrect](#declineresurrect) | ✓ | ✓ | ✓ | ✓ |
| [Dismount](#dismount) | ✓ | ✓ | ✓ | ✓ |
| [EquipPendingItem](#equippendingitem) | ✓ | ✓ | ✓ | ✓ |
| [FollowUnit](#followunit) | ✓ | ✓ | ✓ | ✓ |
| [GetAllowLowLevelRaid](#getallowlowlevelraid) | ✓ | ✓ | ✓ | ✓ |
| [GetAllowRecentAlliesSeeLocation](#getallowrecentalliesseelocation) | ✓ | · | · | · |
| [GetAreaSpiritHealerTime](#getareaspirithealertime) | ✓ | ✓ | ✓ | ✓ |
| [GetAttackPowerForStat](#getattackpowerforstat) | ✓ | · | · | · |
| [GetAutoDeclineGuildInvites](#getautodeclineguildinvites) | ✓ | ✓ | ✓ | ✓ |
| [GetAutoDeclineNeighborhoodInvites](#getautodeclineneighborhoodinvites) | ✓ | ✓ | ✓ | ✓ |
| [GetAvoidance](#getavoidance) | ✓ | · | · | · |
| [GetBindLocation](#getbindlocation) | ✓ | ✓ | ✓ | ✓ |
| [GetBlockChance](#getblockchance) | ✓ | · | · | · |
| [GetCemeteryPreference](#getcemeterypreference) | ✓ | ✓ | ✓ | ✓ |
| [GetCollapsingStarCost](#getcollapsingstarcost) | ✓ | · | · | · |
| [GetCombatRating](#getcombatrating) | ✓ | · | · | · |
| [GetCombatRatingBonus](#getcombatratingbonus) | ✓ | · | · | · |
| [GetCombatRatingBonusForCombatRatingValue](#getcombatratingbonusforcombatratingvalue) | ✓ | · | · | · |
| [GetCorpseRecoveryDelay](#getcorpserecoverydelay) | ✓ | ✓ | ✓ | ✓ |
| [GetCorruption](#getcorruption) | ✓ | · | · | · |
| [GetCorruptionResistance](#getcorruptionresistance) | ✓ | · | · | · |
| [GetCritChance](#getcritchance) | ✓ | · | · | · |
| [GetCritChanceProvidesParryEffect](#getcritchanceprovidesparryeffect) | ✓ | · | · | · |
| [GetDodgeChance](#getdodgechance) | ✓ | · | · | · |
| [GetDodgeChanceFromAttribute](#getdodgechancefromattribute) | ✓ | · | · | · |
| [GetExpertise](#getexpertise) | ✓ | ✓ | ✓ | ✓ |
| [GetExpertisePercent](#getexpertisepercent) | ✓ | ✓ | ✓ | ✓ |
| [GetHaste](#gethaste) | ✓ | · | · | · |
| [GetHitModifier](#gethitmodifier) | ✓ | · | · | · |
| [GetJailersTowerLevel](#getjailerstowerlevel) | ✓ | · | · | · |
| [GetLifesteal](#getlifesteal) | ✓ | · | · | · |
| [GetLootSpecialization](#getlootspecialization) | ✓ | ✓ | ✓ | ✓ |
| [GetManaRegen](#getmanaregen) | ✓ | · | · | · |
| [GetMastery](#getmastery) | ✓ | ✓ | ✓ | ✓ |
| [GetMasteryEffect](#getmasteryeffect) | ✓ | ✓ | ✓ | ✓ |
| [GetMaxPlayerLevel](#getmaxplayerlevel) | ✓ | · | · | · |
| [GetMeleeHaste](#getmeleehaste) | ✓ | · | · | · |
| [GetModResilienceDamageReduction](#getmodresiliencedamagereduction) | ✓ | ✓ | ✓ | ✓ |
| [GetMoney](#getmoney) | ✓ | · | · | · |
| [GetNormalizedRealmName](#getnormalizedrealmname) | ✓ | ✓ | ✓ | ✓ |
| [GetOverrideAPBySpellPower](#getoverrideapbyspellpower) | ✓ | ✓ | ✓ | ✓ |
| [GetOverrideSpellPowerByAP](#getoverridespellpowerbyap) | ✓ | ✓ | ✓ | ✓ |
| [GetPVPDesired](#getpvpdesired) | ✓ | ✓ | ✓ | ✓ |
| [GetPVPGearStatRules](#getpvpgearstatrules) | ✓ | · | · | · |
| [GetPVPLifetimeStats](#getpvplifetimestats) | ✓ | · | · | · |
| [GetPVPSessionStats](#getpvpsessionstats) | ✓ | · | · | · |
| [GetPVPTimer](#getpvptimer) | ✓ | ✓ | ✓ | ✓ |
| [GetPVPYesterdayStats](#getpvpyesterdaystats) | ✓ | · | · | · |
| [GetParryChance](#getparrychance) | ✓ | · | · | · |
| [GetParryChanceFromAttribute](#getparrychancefromattribute) | ✓ | · | · | · |
| [GetPetMeleeHaste](#getpetmeleehaste) | ✓ | · | · | · |
| [GetPetSpellBonusDamage](#getpetspellbonusdamage) | ✓ | · | · | · |
| [GetPlayerFacing](#getplayerfacing) | ✓ | · | · | · |
| [GetPlayerInfoByGUID](#getplayerinfobyguid) | ✓ | ✓ | ✓ | ✓ |
| [GetPowerRegen](#getpowerregen) | ✓ | · | · | · |
| [GetPowerRegenForPowerType](#getpowerregenforpowertype) | ✓ | · | · | · |
| [GetPvpPowerDamage](#getpvppowerdamage) | ✓ | ✓ | ✓ | ✓ |
| [GetPvpPowerHealing](#getpvppowerhealing) | ✓ | ✓ | ✓ | ✓ |
| [GetRangedCritChance](#getrangedcritchance) | ✓ | · | · | · |
| [GetRangedHaste](#getrangedhaste) | ✓ | · | · | · |
| [GetReleaseTimeRemaining](#getreleasetimeremaining) | ✓ | ✓ | ✓ | ✓ |
| [GetResSicknessDuration](#getressicknessduration) | ✓ | · | · | · |
| [GetRestState](#getreststate) | ✓ | ✓ | ✓ | ✓ |
| [GetRestrictedAccountData](#getrestrictedaccountdata) | ✓ | ✓ | ✓ | ✓ |
| [GetRuneCooldown](#getrunecooldown) | ✓ | · | · | · |
| [GetRuneCount](#getrunecount) | ✓ | · | · | · |
| [GetSheathState](#getsheathstate) | ✓ | ✓ | ✓ | ✓ |
| [GetShieldBlock](#getshieldblock) | ✓ | · | · | · |
| [GetSpeed](#getspeed) | ✓ | · | · | · |
| [GetSpellBonusDamage](#getspellbonusdamage) | ✓ | · | · | · |
| [GetSpellBonusHealing](#getspellbonushealing) | ✓ | · | · | · |
| [GetSpellCritChance](#getspellcritchance) | ✓ | · | · | · |
| [GetSpellHitModifier](#getspellhitmodifier) | ✓ | · | · | · |
| [GetSpellPenetration](#getspellpenetration) | ✓ | · | · | · |
| [GetSturdiness](#getsturdiness) | ✓ | · | · | · |
| [GetTaxiBenchmarkMode](#gettaxibenchmarkmode) | ✓ | ✓ | ✓ | ✓ |
| [GetVersatilityBonus](#getversatilitybonus) | ✓ | · | · | · |
| [GetXPExhaustion](#getxpexhaustion) | ✓ | ✓ | ✓ | ✓ |
| [HasAPEffectsSpellPower](#hasapeffectsspellpower) | ✓ | · | · | · |
| [HasDualWieldPenalty](#hasdualwieldpenalty) | ✓ | · | · | · |
| [HasFullControl](#hasfullcontrol) | ✓ | · | · | · |
| [HasIgnoreDualWieldWeapon](#hasignoredualwieldweapon) | ✓ | ✓ | ✓ | ✓ |
| [HasKey](#haskey) | ✓ | ✓ | ✓ | ✓ |
| [HasNoReleaseAura](#hasnoreleaseaura) | ✓ | ✓ | ✓ | ✓ |
| [HasSPEffectsAttackPower](#hasspeffectsattackpower) | ✓ | · | · | · |
| [InitiateTrade](#initiatetrade) | ✓ | ✓ | ✓ | ✓ |
| [IsAccountSecured](#isaccountsecured) | ✓ | ✓ | ✓ | ✓ |
| [IsAdvancedFlyableArea](#isadvancedflyablearea) | ✓ | · | · | · |
| [IsCemeterySelectionAvailable](#iscemeteryselectionavailable) | ✓ | ✓ | ✓ | ✓ |
| [IsCharacterNewlyBoosted](#ischaracternewlyboosted) | ✓ | ✓ | ✓ | ✓ |
| [IsDrivableArea](#isdrivablearea) | ✓ | · | · | · |
| [IsDualWielding](#isdualwielding) | ✓ | · | · | · |
| [IsFlyableArea](#isflyablearea) | ✓ | · | · | · |
| [IsGuildLeader](#isguildleader) | ✓ | ✓ | ✓ | ✓ |
| [IsInGuild](#isinguild) | ✓ | ✓ | ✓ | ✓ |
| [IsInJailersTower](#isinjailerstower) | ✓ | · | · | · |
| [IsIndoors](#isindoors) | ✓ | · | · | · |
| [IsInsane](#isinsane) | ✓ | · | · | · |
| [IsItemPreferredArmorType](#isitempreferredarmortype) | ✓ | ✓ | ✓ | ✓ |
| [IsJailersTowerLayerTimeLocked](#isjailerstowerlayertimelocked) | ✓ | · | · | · |
| [IsLoggedIn](#isloggedin) | ✓ | · | · | · |
| [IsMounted](#ismounted) | ✓ | · | · | · |
| [IsOnGroundFloorInJailersTower](#isongroundfloorinjailerstower) | ✓ | · | · | · |
| [IsOutOfBounds](#isoutofbounds) | ✓ | · | · | · |
| [IsOutdoors](#isoutdoors) | ✓ | · | · | · |
| [IsPVPTimerRunning](#ispvptimerrunning) | ✓ | ✓ | ✓ | ✓ |
| [IsPlayerInWorld](#isplayerinworld) | ✓ | ✓ | ✓ | ✓ |
| [IsPlayerMoving](#isplayermoving) | ✓ | ✓ | ✓ | ✓ |
| [IsRangedWeapon](#israngedweapon) | ✓ | · | · | · |
| [IsResting](#isresting) | ✓ | · | · | · |
| [IsRestrictedAccount](#isrestrictedaccount) | ✓ | ✓ | ✓ | ✓ |
| [IsStealthed](#isstealthed) | ✓ | · | · | · |
| [IsXPUserDisabled](#isxpuserdisabled) | ✓ | · | · | · |
| [NoPlayTime](#noplaytime) | ✓ | ✓ | ✓ | ✓ |
| [NotifyInspect](#notifyinspect) | ✓ | ✓ | ✓ | ✓ |
| [PartialPlayTime](#partialplaytime) | ✓ | ✓ | ✓ | ✓ |
| [PlayerCanTeleport](#playercanteleport) | ✓ | · | · | · |
| [PlayerEffectiveAttackPower](#playereffectiveattackpower) | ✓ | · | · | · |
| [PlayerGetTimerunningSeasonID](#playergettimerunningseasonid) | ✓ | · | · | · |
| [PlayerIsInCombat](#playerisincombat) | ✓ | ✓ | ✓ | ✓ |
| [PlayerIsTimerunning](#playeristimerunning) | ✓ | ✓ | ✓ | ✓ |
| [PortGraveyard](#portgraveyard) | ✓ | ✓ | ✓ | ✓ |
| [RandomRoll](#randomroll) | ✓ | ✓ | ✓ | ✓ |
| [RepopMe](#repopme) | ✓ | ✓ | ✓ | ✓ |
| [RequestTimePlayed](#requesttimeplayed) | ✓ | ✓ | ✓ | ✓ |
| [RespondInstanceLock](#respondinstancelock) | ✓ | · | · | · |
| [ResurrectGetOfferer](#resurrectgetofferer) | ✓ | ✓ | ✓ | ✓ |
| [ResurrectHasSickness](#resurrecthassickness) | ✓ | ✓ | ✓ | ✓ |
| [ResurrectHasTimer](#resurrecthastimer) | ✓ | ✓ | ✓ | ✓ |
| [RetrieveCorpse](#retrievecorpse) | ✓ | ✓ | ✓ | ✓ |
| [SetAllowLowLevelRaid](#setallowlowlevelraid) | ✓ | ✓ | ✓ | ✓ |
| [SetAllowRecentAlliesSeeLocation](#setallowrecentalliesseelocation) | ✓ | · | · | · |
| [SetAutoDeclineGuildInvites](#setautodeclineguildinvites) | ✓ | ✓ | ✓ | ✓ |
| [SetAutoDeclineNeighborhoodInvites](#setautodeclineneighborhoodinvites) | ✓ | ✓ | ✓ | ✓ |
| [SetCemeteryPreference](#setcemeterypreference) | ✓ | ✓ | ✓ | ✓ |
| [SetLootSpecialization](#setlootspecialization) | ✓ | ✓ | ✓ | ✓ |
| [SetTaxiBenchmarkMode](#settaxibenchmarkmode) | ✓ | ✓ | ✓ | ✓ |
| [ShouldShowIslandsWeeklyPOI](#shouldshowislandsweeklypoi) | ✓ | · | · | · |
| [ShouldShowSpecialSplashScreen](#shouldshowspecialsplashscreen) | ✓ | · | · | · |
| [ShowCloak](#showcloak) | ✓ | ✓ | ✓ | ✓ |
| [ShowHelm](#showhelm) | ✓ | ✓ | ✓ | ✓ |
| [ShowingCloak](#showingcloak) | ✓ | ✓ | ✓ | ✓ |
| [ShowingHelm](#showinghelm) | ✓ | ✓ | ✓ | ✓ |
| [SitStandOrDescendStart](#sitstandordescendstart) | ✓ | ✓ | ✓ | ✓ |
| [SplashFrameCanBeShown](#splashframecanbeshown) | ✓ | · | · | · |
| [StartAttack](#startattack) | ✓ | ✓ | ✓ | ✓ |
| [StopAttack](#stopattack) | ✓ | ✓ | ✓ | ✓ |
| [Stuck](#stuck) | ✓ | ✓ | ✓ | ✓ |
| [TimeoutResurrect](#timeoutresurrect) | ✓ | ✓ | ✓ | ✓ |
| [ToggleSelfHighlight](#toggleselfhighlight) | ✓ | ✓ | ✓ | ✓ |
| [ToggleSheath](#togglesheath) | ✓ | ✓ | ✓ | ✓ |

### AcceptAreaSpiritHeal

**Versions:** all flavors `[RETM]`

```lua
AcceptAreaSpiritHeal()
```

### AcceptGuild

**Versions:** all flavors `[RETM]`

```lua
AcceptGuild()
```

### AcceptResurrect

**Versions:** all flavors `[RETM]`

```lua
AcceptResurrect()
```

### Ambiguate

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
AutoEquipCursorItem()
```

### BeginTrade

**Versions:** all flavors `[RETM]`

```lua
BeginTrade()
```

### CanDualWield

**Versions:** all flavors `[RETM]`

```lua
result = CanDualWield()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### CanInspect

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

### CancelAreaSpiritHeal

**Versions:** all flavors `[RETM]`

```lua
CancelAreaSpiritHeal()
```

### CancelPendingEquip

**Versions:** all flavors `[RETM]`

```lua
CancelPendingEquip(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### CancelTrade

**Versions:** all flavors `[RETM]`

```lua
CancelTrade()
```

### CheckInteractDistance

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
result = CheckTalentMasterDist()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ClearPendingBindConversionItem

**Versions:** Retail `[R---]`

```lua
ClearPendingBindConversionItem()
```

### ConfirmBarbersChoice

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
ConfirmBarbersChoice()
```

### ConfirmBinder

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
ConfirmBinder()
```

### ConfirmPetUnlearn

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
ConfirmPetUnlearn()
```

### ConfirmTalentWipe

**Versions:** all flavors `[RETM]`

```lua
ConfirmTalentWipe()
```

### ConvertItemToBindToAccount

**Versions:** Retail `[R---]`

```lua
ConvertItemToBindToAccount()
```

### DeclineGuild

**Versions:** all flavors `[RETM]`

```lua
DeclineGuild()
```

### DeclineResurrect

**Versions:** all flavors `[RETM]`

```lua
DeclineResurrect()
```

### Dismount

**Versions:** all flavors `[RETM]`

```lua
Dismount()
```

### EquipPendingItem

**Versions:** all flavors `[RETM]`

```lua
EquipPendingItem(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FollowUnit

**Versions:** all flavors `[RETM]`

```lua
FollowUnit(name, exactMatch)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `0` |
| `exactMatch` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetAllowLowLevelRaid

**Versions:** all flavors `[RETM]`

```lua
result = GetAllowLowLevelRaid()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetAllowRecentAlliesSeeLocation

**Versions:** Retail `[R---]`

```lua
allowRecentAlliesSeeLocation = GetAllowRecentAlliesSeeLocation()
```

| Return | Type | Notes |
|---|---|---|
| `allowRecentAlliesSeeLocation` | `bool` |  |

### GetAreaSpiritHealerTime

**Versions:** all flavors `[RETM]`

```lua
result = GetAreaSpiritHealerTime()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetAttackPowerForStat

**Versions:** Retail `[R---]`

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

**Versions:** all flavors `[RETM]`

```lua
result = GetAutoDeclineGuildInvites()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetAutoDeclineNeighborhoodInvites

**Versions:** all flavors `[RETM]`

```lua
result = GetAutoDeclineNeighborhoodInvites()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetAvoidance

**Versions:** Retail `[R---]`

```lua
result = GetAvoidance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetBindLocation

**Versions:** all flavors `[RETM]`

```lua
result = GetBindLocation()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

### GetBlockChance

**Versions:** Retail `[R---]`

```lua
result = GetBlockChance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetCemeteryPreference

**Versions:** all flavors `[RETM]`

```lua
result = GetCemeteryPreference()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetCollapsingStarCost

**Versions:** Retail `[R---]`

```lua
cost = GetCollapsingStarCost()
```

| Return | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

### GetCombatRating

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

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

**Versions:** all flavors `[RETM]`

```lua
result = GetCorpseRecoveryDelay()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetCorruption

**Versions:** Retail `[R---]`

```lua
result = GetCorruption()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetCorruptionResistance

**Versions:** Retail `[R---]`

```lua
result = GetCorruptionResistance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetCritChance

**Versions:** Retail `[R---]`

```lua
result = GetCritChance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetCritChanceProvidesParryEffect

**Versions:** Retail `[R---]`

```lua
result = GetCritChanceProvidesParryEffect()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetDodgeChance

**Versions:** Retail `[R---]`

```lua
result = GetDodgeChance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetDodgeChanceFromAttribute

**Versions:** Retail `[R---]`

```lua
result = GetDodgeChanceFromAttribute()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetExpertise

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
mainhandExpertisePercent, offhandExpertisePercent, rangedExpertisePercent = GetExpertisePercent()
```

| Return | Type | Notes |
|---|---|---|
| `mainhandExpertisePercent` | `number` |  |
| `offhandExpertisePercent` | `number` |  |
| `rangedExpertisePercent` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetHaste

**Versions:** Retail `[R---]`

```lua
result = GetHaste()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetHitModifier

**Versions:** Retail `[R---]`

```lua
result = GetHitModifier()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetJailersTowerLevel

**Versions:** Retail `[R---]`

```lua
result = GetJailersTowerLevel()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetLifesteal

**Versions:** Retail `[R---]`

```lua
result = GetLifesteal()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetLootSpecialization

**Versions:** all flavors `[RETM]`

```lua
specializationID = GetLootSpecialization()
```

| Return | Type | Notes |
|---|---|---|
| `specializationID` | `number` |  |

### GetManaRegen

**Versions:** Retail `[R---]`

```lua
baseManaRegen, castingManaRegen = GetManaRegen()
```

| Return | Type | Notes |
|---|---|---|
| `baseManaRegen` | `number` |  |
| `castingManaRegen` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetMastery

**Versions:** all flavors `[RETM]`

```lua
result = GetMastery()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetMasteryEffect

**Versions:** all flavors `[RETM]`

```lua
masteryEffect, bonusCoefficient = GetMasteryEffect()
```

| Return | Type | Notes |
|---|---|---|
| `masteryEffect` | `number` |  |
| `bonusCoefficient` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetMaxPlayerLevel

**Versions:** Retail `[R---]`

```lua
maxPlayerLevel = GetMaxPlayerLevel()
```

| Return | Type | Notes |
|---|---|---|
| `maxPlayerLevel` | `number` |  |

### GetMeleeHaste

**Versions:** Retail `[R---]`

```lua
result = GetMeleeHaste()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetModResilienceDamageReduction

**Versions:** all flavors `[RETM]`

```lua
result = GetModResilienceDamageReduction()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetMoney

**Versions:** Retail `[R---]`

```lua
result = GetMoney()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetNormalizedRealmName

**Versions:** all flavors `[RETM]`

```lua
result = GetNormalizedRealmName()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

### GetOverrideAPBySpellPower

**Versions:** all flavors `[RETM]`

```lua
result = GetOverrideAPBySpellPower()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetOverrideSpellPowerByAP

**Versions:** all flavors `[RETM]`

```lua
result = GetOverrideSpellPowerByAP()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPVPDesired

**Versions:** all flavors `[RETM]`

```lua
result = GetPVPDesired()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetPVPGearStatRules

**Versions:** Retail `[R---]`

```lua
result = GetPVPGearStatRules()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetPVPLifetimeStats

**Versions:** Retail `[R---]`

```lua
lifetimeHonorableKills, lifetimeMaxPVPRank = GetPVPLifetimeStats()
```

| Return | Type | Notes |
|---|---|---|
| `lifetimeHonorableKills` | `number` |  |
| `lifetimeMaxPVPRank` | [`PvPRanks`](PvpInfoConstants.md#pvpranks) |  |

### GetPVPSessionStats

**Versions:** Retail `[R---]`

```lua
honorableKills, dishonorableKills = GetPVPSessionStats()
```

| Return | Type | Notes |
|---|---|---|
| `honorableKills` | `number` |  |
| `dishonorableKills` | `number` |  |

### GetPVPTimer

**Versions:** all flavors `[RETM]`

```lua
result = GetPVPTimer()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetPVPYesterdayStats

**Versions:** Retail `[R---]`

```lua
honorableKills, dishonorableKills = GetPVPYesterdayStats()
```

| Return | Type | Notes |
|---|---|---|
| `honorableKills` | `number` |  |
| `dishonorableKills` | `number` |  |

### GetParryChance

**Versions:** Retail `[R---]`

```lua
result = GetParryChance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetParryChanceFromAttribute

**Versions:** Retail `[R---]`

```lua
result = GetParryChanceFromAttribute()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPetMeleeHaste

**Versions:** Retail `[R---]`

```lua
result = GetPetMeleeHaste()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPetSpellBonusDamage

**Versions:** Retail `[R---]`

```lua
result = GetPetSpellBonusDamage()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPlayerFacing

**Versions:** Retail `[R---]`

```lua
result = GetPlayerFacing()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

### GetPlayerInfoByGUID

**Versions:** all flavors `[RETM]`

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

**Versions:** Retail `[R---]`

```lua
basePowerRegen, castingPowerRegen = GetPowerRegen()
```

| Return | Type | Notes |
|---|---|---|
| `basePowerRegen` | `number` |  |
| `castingPowerRegen` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPowerRegenForPowerType

**Versions:** Retail `[R---]`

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

**Versions:** all flavors `[RETM]`

```lua
result = GetPvpPowerDamage()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetPvpPowerHealing

**Versions:** all flavors `[RETM]`

```lua
result = GetPvpPowerHealing()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetRangedCritChance

**Versions:** Retail `[R---]`

```lua
result = GetRangedCritChance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetRangedHaste

**Versions:** Retail `[R---]`

```lua
result = GetRangedHaste()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetReleaseTimeRemaining

**Versions:** all flavors `[RETM]`

```lua
result = GetReleaseTimeRemaining()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetResSicknessDuration

**Versions:** Retail `[R---]`

```lua
result = GetResSicknessDuration()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `string?` |  |

### GetRestState

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
maxLevel, maxMoney, professionCap = GetRestrictedAccountData()
```

| Return | Type | Notes |
|---|---|---|
| `maxLevel` | `number` |  |
| `maxMoney` | `WOWMONEY` |  |
| `professionCap` | `number` |  |

### GetRuneCooldown

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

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

**Versions:** all flavors `[RETM]`

```lua
result = GetSheathState()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

### GetShieldBlock

**Versions:** Retail `[R---]`

```lua
result = GetShieldBlock()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetSpeed

**Versions:** Retail `[R---]`

```lua
result = GetSpeed()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetSpellBonusDamage

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

```lua
result = GetSpellBonusHealing()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetSpellCritChance

**Versions:** Retail `[R---]`

```lua
result = GetSpellCritChance()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetSpellHitModifier

**Versions:** Retail `[R---]`

```lua
result = GetSpellHitModifier()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetSpellPenetration

**Versions:** Retail `[R---]`

```lua
result = GetSpellPenetration()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetSturdiness

**Versions:** Retail `[R---]`

```lua
result = GetSturdiness()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted`

### GetTaxiBenchmarkMode

**Versions:** all flavors `[RETM]`

```lua
result = GetTaxiBenchmarkMode()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### GetVersatilityBonus

**Versions:** Retail `[R---]`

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

**Versions:** all flavors `[RETM]`

```lua
result = GetXPExhaustion()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

### HasAPEffectsSpellPower

**Versions:** Retail `[R---]`

```lua
result = HasAPEffectsSpellPower()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### HasDualWieldPenalty

**Versions:** Retail `[R---]`

```lua
result = HasDualWieldPenalty()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### HasFullControl

**Versions:** Retail `[R---]`

```lua
result = HasFullControl()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### HasIgnoreDualWieldWeapon

**Versions:** all flavors `[RETM]`

```lua
result = HasIgnoreDualWieldWeapon()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### HasKey

**Versions:** all flavors `[RETM]`

```lua
hasKey = HasKey()
```

| Return | Type | Notes |
|---|---|---|
| `hasKey` | `bool` |  |

### HasNoReleaseAura

**Versions:** all flavors `[RETM]`

```lua
hasCannotReleaseEffect, longestDuration, hasUntilCancelledDuration = HasNoReleaseAura()
```

| Return | Type | Notes |
|---|---|---|
| `hasCannotReleaseEffect` | `bool` |  |
| `longestDuration` | `number` |  |
| `hasUntilCancelledDuration` | `bool` |  |

### HasSPEffectsAttackPower

**Versions:** Retail `[R---]`

```lua
result = HasSPEffectsAttackPower()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### InitiateTrade

**Versions:** all flavors `[RETM]`

```lua
InitiateTrade(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsAccountSecured

**Versions:** all flavors `[RETM]`

```lua
result = IsAccountSecured()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsAdvancedFlyableArea

**Versions:** Retail `[R---]`

```lua
result = IsAdvancedFlyableArea()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsCemeterySelectionAvailable

**Versions:** all flavors `[RETM]`

```lua
result = IsCemeterySelectionAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsCharacterNewlyBoosted

**Versions:** all flavors `[RETM]`

```lua
newlyBoosted = IsCharacterNewlyBoosted()
```

| Return | Type | Notes |
|---|---|---|
| `newlyBoosted` | `bool` |  |

### IsDrivableArea

**Versions:** Retail `[R---]`

```lua
result = IsDrivableArea()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsDualWielding

**Versions:** Retail `[R---]`

```lua
result = IsDualWielding()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsFlyableArea

**Versions:** Retail `[R---]`

```lua
result = IsFlyableArea()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsGuildLeader

**Versions:** all flavors `[RETM]`

```lua
result = IsGuildLeader()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsInGuild

**Versions:** all flavors `[RETM]`

```lua
result = IsInGuild()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsInJailersTower

**Versions:** Retail `[R---]`

```lua
result = IsInJailersTower()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsIndoors

**Versions:** Retail `[R---]`

```lua
result = IsIndoors()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsInsane

**Versions:** Retail `[R---]`

```lua
result = IsInsane()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsItemPreferredArmorType

**Versions:** all flavors `[RETM]`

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

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

```lua
result = IsLoggedIn()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsMounted

**Versions:** Retail `[R---]`

```lua
result = IsMounted()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsOnGroundFloorInJailersTower

**Versions:** Retail `[R---]`

```lua
result = IsOnGroundFloorInJailersTower()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsOutOfBounds

**Versions:** Retail `[R---]`

```lua
result = IsOutOfBounds()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsOutdoors

**Versions:** Retail `[R---]`

```lua
result = IsOutdoors()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsPVPTimerRunning

**Versions:** all flavors `[RETM]`

```lua
result = IsPVPTimerRunning()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsPlayerInWorld

**Versions:** all flavors `[RETM]`

```lua
result = IsPlayerInWorld()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsPlayerMoving

**Versions:** all flavors `[RETM]`

```lua
result = IsPlayerMoving()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsRangedWeapon

**Versions:** Retail `[R---]`

```lua
result = IsRangedWeapon()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsResting

**Versions:** Retail `[R---]`

```lua
result = IsResting()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsRestrictedAccount

**Versions:** all flavors `[RETM]`

```lua
result = IsRestrictedAccount()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsStealthed

**Versions:** Retail `[R---]`

```lua
result = IsStealthed()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### IsXPUserDisabled

**Versions:** Retail `[R---]`

```lua
result = IsXPUserDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### NoPlayTime

**Versions:** all flavors `[RETM]`

```lua
result = NoPlayTime()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool?` |  |

### NotifyInspect

**Versions:** all flavors `[RETM]`

```lua
NotifyInspect(targetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `targetGUID` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### PartialPlayTime

**Versions:** all flavors `[RETM]`

```lua
result = PartialPlayTime()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool?` |  |

### PlayerCanTeleport

**Versions:** Retail `[R---]`

```lua
result = PlayerCanTeleport()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### PlayerEffectiveAttackPower

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

```lua
timerunningSeasonID = PlayerGetTimerunningSeasonID()
```

| Return | Type | Notes |
|---|---|---|
| `timerunningSeasonID` | `number?` |  |

### PlayerIsInCombat

**Versions:** all flavors `[RETM]`

```lua
playerIsInCombat = PlayerIsInCombat()
```

| Return | Type | Notes |
|---|---|---|
| `playerIsInCombat` | `bool` |  |

### PlayerIsTimerunning

**Versions:** all flavors `[RETM]`

```lua
playerIsTimerunning = PlayerIsTimerunning()
```

| Return | Type | Notes |
|---|---|---|
| `playerIsTimerunning` | `bool` |  |

### PortGraveyard

**Versions:** all flavors `[RETM]`

```lua
PortGraveyard()
```

### RandomRoll

**Versions:** all flavors `[RETM]`

```lua
RandomRoll(min, max)
```

| Argument | Type | Notes |
|---|---|---|
| `min` | `number` |  |
| `max` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### RepopMe

**Versions:** all flavors `[RETM]`

```lua
RepopMe()
```

### RequestTimePlayed

**Versions:** all flavors `[RETM]`

```lua
RequestTimePlayed()
```

### RespondInstanceLock

**Versions:** Retail `[R---]`

```lua
RespondInstanceLock(acceptLock)
```

| Argument | Type | Notes |
|---|---|---|
| `acceptLock` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ResurrectGetOfferer

**Versions:** all flavors `[RETM]`

```lua
name = ResurrectGetOfferer()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

### ResurrectHasSickness

**Versions:** all flavors `[RETM]`

```lua
result = ResurrectHasSickness()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ResurrectHasTimer

**Versions:** all flavors `[RETM]`

```lua
result = ResurrectHasTimer()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### RetrieveCorpse

**Versions:** all flavors `[RETM]`

```lua
RetrieveCorpse()
```

### SetAllowLowLevelRaid

**Versions:** all flavors `[RETM]`

```lua
SetAllowLowLevelRaid(allow)
```

| Argument | Type | Notes |
|---|---|---|
| `allow` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAllowRecentAlliesSeeLocation

**Versions:** Retail `[R---]`

```lua
SetAllowRecentAlliesSeeLocation(allowRecentAlliesSeeLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `allowRecentAlliesSeeLocation` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAutoDeclineGuildInvites

**Versions:** all flavors `[RETM]`

```lua
SetAutoDeclineGuildInvites(allow)
```

| Argument | Type | Notes |
|---|---|---|
| `allow` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAutoDeclineNeighborhoodInvites

**Versions:** all flavors `[RETM]`

```lua
SetAutoDeclineNeighborhoodInvites(allow)
```

| Argument | Type | Notes |
|---|---|---|
| `allow` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCemeteryPreference

**Versions:** all flavors `[RETM]`

```lua
SetCemeteryPreference(cemetaryID)
```

| Argument | Type | Notes |
|---|---|---|
| `cemetaryID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetLootSpecialization

**Versions:** all flavors `[RETM]`

```lua
SetLootSpecialization(specializationID)
```

| Argument | Type | Notes |
|---|---|---|
| `specializationID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaxiBenchmarkMode

**Versions:** all flavors `[RETM]`

```lua
SetTaxiBenchmarkMode(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### ShouldShowIslandsWeeklyPOI

**Versions:** Retail `[R---]`

```lua
result = ShouldShowIslandsWeeklyPOI()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ShouldShowSpecialSplashScreen

**Versions:** Retail `[R---]`

```lua
result = ShouldShowSpecialSplashScreen()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ShowCloak

**Versions:** all flavors `[RETM]`

```lua
ShowCloak(show)
```

| Argument | Type | Notes |
|---|---|---|
| `show` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ShowHelm

**Versions:** all flavors `[RETM]`

```lua
ShowHelm(show)
```

| Argument | Type | Notes |
|---|---|---|
| `show` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ShowingCloak

**Versions:** all flavors `[RETM]`

```lua
result = ShowingCloak()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### ShowingHelm

**Versions:** all flavors `[RETM]`

```lua
result = ShowingHelm()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### SitStandOrDescendStart

**Versions:** all flavors `[RETM]`

```lua
SitStandOrDescendStart()
```

Flags: `HasRestrictions`

### SplashFrameCanBeShown

**Versions:** Retail `[R---]`

```lua
result = SplashFrameCanBeShown()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### StartAttack

**Versions:** all flavors `[RETM]`

```lua
StartAttack(name, exactMatch)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `0` |
| `exactMatch` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### StopAttack

**Versions:** all flavors `[RETM]`

```lua
StopAttack()
```

### Stuck

**Versions:** all flavors `[RETM]`

```lua
Stuck()
```

### TimeoutResurrect

**Versions:** all flavors `[RETM]`

```lua
TimeoutResurrect()
```

### ToggleSelfHighlight

**Versions:** all flavors `[RETM]`

```lua
enabled = ToggleSelfHighlight()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### ToggleSheath

**Versions:** all flavors `[RETM]`

```lua
ToggleSheath()
```

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [PLAYER_IN_COMBAT_CHANGED](#player_in_combat_changed) | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_TARGET_DIED](#player_target_died) | ✓ | ✓ | ✓ | ✓ |

### PLAYER_IN_COMBAT_CHANGED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `inCombat` | `bool` |  |

Flags: `SynchronousEvent`

### PLAYER_TARGET_DIED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### PlayerAttackPowerInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `mainHandAttackPower` | `number` |  |
| `offHandAttackPower` | `number` |  |
| `rangedAttackPower` | `number` |  |
| `baseAttackPower` | `number` |  |
| `baseRangedAttackPower` | `number` |  |
