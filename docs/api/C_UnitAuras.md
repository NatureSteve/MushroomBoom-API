# C_UnitAuras

- **Present in:** all flavors
- **Namespace:** `C_UnitAuras` (functions are called as `C_UnitAuras.Name(...)`)
- **Blizzard system name(s):** UnitAuras
- **Source file(s):** `UnitAuraDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddAuraSound](#c_unitaurasaddaurasound) | ✓ | ✓ | · | · | · |
| [AddBlockedAura](#c_unitaurasaddblockedaura) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AddPrivateAuraAnchor](#c_unitaurasaddprivateauraanchor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AddPrivateAuraAppliedSound](#c_unitaurasaddprivateauraappliedsound) | · | · | ✓ | ✓ | ✓ |
| [AuraIsBigDefensive](#c_unitaurasauraisbigdefensive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AuraIsPrivate](#c_unitaurasauraisprivate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CancelAuraByInstanceID](#c_unitaurascancelaurabyinstanceid) | ✓ | ✓ | · | · | · |
| [ClearBlockedAuras](#c_unitaurasclearblockedauras) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesAuraHaveExpirationTime](#c_unitaurasdoesaurahaveexpirationtime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAuraApplicationDisplayCount](#c_unitaurasgetauraapplicationdisplaycount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAuraBaseDuration](#c_unitaurasgetaurabaseduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAuraCasterGUID](#c_unitaurasgetauracasterguid) | ✓ | ✓ | · | · | · |
| [GetAuraDataByAuraInstanceID](#c_unitaurasgetauradatabyaurainstanceid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAuraDataByIndex](#c_unitaurasgetauradatabyindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAuraDataBySlot](#c_unitaurasgetauradatabyslot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAuraDataBySpellName](#c_unitaurasgetauradatabyspellname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAuraDispelTypeColor](#c_unitaurasgetauradispeltypecolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAuraDuration](#c_unitaurasgetauraduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAuraSlots](#c_unitaurasgetauraslots) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBuffDataByIndex](#c_unitaurasgetbuffdatabyindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCooldownAuraBySpellID](#c_unitaurasgetcooldownaurabyspellid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDebuffDataByIndex](#c_unitaurasgetdebuffdatabyindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGroupBuffVisualAlerts](#c_unitaurasgetgroupbuffvisualalerts) | ✓ | ✓ | · | · | · |
| [GetHiddenGroupBuffs](#c_unitaurasgethiddengroupbuffs) | ✓ | ✓ | · | · | · |
| [GetPlayerAuraBySpellID](#c_unitaurasgetplayeraurabyspellid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRefreshCarryOverDuration](#c_unitaurasgetrefreshcarryoverduration) | ✓ | ✓ | · | · | · |
| [GetRefreshExtendedDuration](#c_unitaurasgetrefreshextendedduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitAuraBySpellID](#c_unitaurasgetunitaurabyspellid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitAuraInstanceIDs](#c_unitaurasgetunitaurainstanceids) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitAuras](#c_unitaurasgetunitauras) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAuraFilteredOutByInstanceID](#c_unitaurasisaurafilteredoutbyinstanceid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveAuraSound](#c_unitaurasremoveaurasound) | ✓ | ✓ | · | · | · |
| [RemovePrivateAuraAnchor](#c_unitaurasremoveprivateauraanchor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemovePrivateAuraAppliedSound](#c_unitaurasremoveprivateauraappliedsound) | · | · | ✓ | ✓ | ✓ |
| [ResetAuraDataProvider](#c_unitaurasresetauradataprovider) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetGroupBuffVisualAlerts](#c_unitaurassetgroupbuffvisualalerts) | ✓ | ✓ | · | · | · |
| [SetHiddenGroupBuffs](#c_unitaurassethiddengroupbuffs) | ✓ | ✓ | · | · | · |
| [SetPrivateWarningTextAnchor](#c_unitaurassetprivatewarningtextanchor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SwitchAuraDataProvider](#c_unitaurasswitchauradataprovider) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TriggerPrivateAuraShowDispelType](#c_unitaurastriggerprivateaurashowdispeltype) | · | · | ✓ | ✓ | ✓ |
| [WantsAlteredForm](#c_unitauraswantsalteredform) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_UnitAuras.AddAuraSound

**Versions:** Forever, Retail `[FR---]`

```lua
auraSoundID = C_UnitAuras.AddAuraSound(trigger, sound)
```

> Registers a sound for an aura event. The sound is stopped after five seconds of playback. The throttleSeconds value must be between 0 and 5 seconds, inclusive.

| Argument | Type | Notes |
|---|---|---|
| `trigger` | [`UnitAuraSoundTrigger`](UnitAuraConstants.md#unitaurasoundtrigger) |  |
| `sound` | [`UnitAuraSoundInfo`](UnitConstants.md#unitaurasoundinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `auraSoundID` | `number?` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.AddBlockedAura

**Versions:** all flavors `[FRETM]`

```lua
C_UnitAuras.AddBlockedAura(unit, auraInstanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |
| `auraInstanceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.AddPrivateAuraAnchor

**Versions:** all flavors `[FRETM]`

```lua
anchorID = C_UnitAuras.AddPrivateAuraAnchor(args)
```

| Argument | Type | Notes |
|---|---|---|
| `args` | [`AddPrivateAuraAnchorArgs`](UnitConstants.md#addprivateauraanchorargs) |  |

| Return | Type | Notes |
|---|---|---|
| `anchorID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.AddPrivateAuraAppliedSound

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
privateAuraSoundID = C_UnitAuras.AddPrivateAuraAppliedSound(sound)
```

| Argument | Type | Notes |
|---|---|---|
| `sound` | [`UnitPrivateAuraAppliedSoundInfo`](UnitConstants.md#unitprivateauraappliedsoundinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `privateAuraSoundID` | `number?` |  |

Flags: `HasRestrictions`

### C_UnitAuras.AuraIsBigDefensive

**Versions:** all flavors `[FRETM]`

```lua
isBigDefensive = C_UnitAuras.AuraIsBigDefensive(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isBigDefensive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.AuraIsPrivate

**Versions:** all flavors `[FRETM]`

```lua
isPrivate = C_UnitAuras.AuraIsPrivate(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isPrivate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.CancelAuraByInstanceID

**Versions:** Forever, Retail `[FR---]`

```lua
C_UnitAuras.CancelAuraByInstanceID(unit, auraInstanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | NeverSecret |
| `auraInstanceID` | `number` |  |

Flags: `RequiresUnitAuraAccess`, `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.ClearBlockedAuras

**Versions:** all flavors `[FRETM]`

```lua
C_UnitAuras.ClearBlockedAuras(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.DoesAuraHaveExpirationTime

**Versions:** all flavors `[FRETM]`

```lua
hasExpirationTime = C_UnitAuras.DoesAuraHaveExpirationTime(auraInstanceUnit, auraInstanceID)
```

> Returns true if an aura instance will expire after a certain amount of time.

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasExpirationTime` | `bool` |  |

Flags: `RequiresUnitAuraAccess`, `RequiresValidUnitAuraInstance`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraApplicationDisplayCount

**Versions:** all flavors `[FRETM]`

```lua
count = C_UnitAuras.GetAuraApplicationDisplayCount(auraInstanceUnit, auraInstanceID, minDisplayCount, maxDisplayCount?)
```

> Formats a string for displaying the number of applications an aura has present.

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |
| `minDisplayCount` | `number` | default `2`; Minimum number of applications required; if the application count is below this figure an empty string will be returned.; NeverSecret |
| `maxDisplayCount` | `number?` | Maximum number of applications allowed; if the application count is above this figure then the string '*' will be returned.; NeverSecret |

| Return | Type | Notes |
|---|---|---|
| `count` | `string` |  |

Flags: `RequiresUnitAuraAccess`, `RequiresValidUnitAuraInstance`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraBaseDuration

**Versions:** all flavors `[FRETM]`

```lua
newDuration = C_UnitAuras.GetAuraBaseDuration(auraInstanceUnit, auraInstanceID, spellID?)
```

> Returns the base duration of the given spell (or aura). Takes an optional spellID to use as the new duration if that cannot be derived from the aura, if that value isn't supplied the aura's spellID will be used

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |
| `spellID` | `SpellIdentifier?` |  |

| Return | Type | Notes |
|---|---|---|
| `newDuration` | `number?` |  |

Flags: `RequiresUnitAuraAccess`, `RequiresValidUnitAuraInstance`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetAuraCasterGUID

**Versions:** Forever, Retail `[FR---]`

```lua
casterGUID = C_UnitAuras.GetAuraCasterGUID(auraInstanceUnit, auraInstanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `casterGUID` | `WOWGUID?` |  |

Flags: `RequiresUnitAuraAccess`, `RequiresValidUnitAuraInstance`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetAuraDataByAuraInstanceID

**Versions:** all flavors `[FRETM]`

```lua
aura = C_UnitAuras.GetAuraDataByAuraInstanceID(unit, auraInstanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | NeverSecret |
| `auraInstanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `aura` | `AuraData?` |  |

Flags: `RequiresUnitAuraAccess`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraDataByIndex

**Versions:** all flavors `[FRETM]`

```lua
aura = C_UnitAuras.GetAuraDataByIndex(unit, index, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters?` |  |

| Return | Type | Notes |
|---|---|---|
| `aura` | `AuraData?` |  |

Flags: `RequiresUnitAuraAccess`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraDataBySlot

**Versions:** all flavors `[FRETM]`

```lua
aura = C_UnitAuras.GetAuraDataBySlot(unit, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | NeverSecret |
| `slot` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `aura` | `AuraData?` |  |

Flags: `RequiresUnitAuraAccess`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraDataBySpellName

**Versions:** all flavors `[FRETM]`

```lua
aura = C_UnitAuras.GetAuraDataBySpellName(unit, spellName, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | NeverSecret |
| `spellName` | `cstring` |  |
| `filter` | `AuraFilters?` |  |

| Return | Type | Notes |
|---|---|---|
| `aura` | `AuraData?` |  |

Flags: `SecretWhenUnitAuraRestricted`, `RequiresNonSecretAura`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraDispelTypeColor

**Versions:** all flavors `[FRETM]`

```lua
dispelTypeColor = C_UnitAuras.GetAuraDispelTypeColor(auraInstanceUnit, auraInstanceID, curve)
```

> Queries the dispel type associated with an aura instance and remaps it to a color via a curve, with the dispel type ID used as the 'x' value.

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |
| `curve` | `LuaColorCurveObject` |  |

| Return | Type | Notes |
|---|---|---|
| `dispelTypeColor` | `colorRGBA (ColorMixin)` |  |

Flags: `RequiresUnitAuraAccess`, `RequiresValidUnitAuraInstance`, `SecretWhenUnitAuraRestricted`, `SecretWhenCurveSecret`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = C_UnitAuras.GetAuraDuration(auraInstanceUnit, auraInstanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `RequiresUnitAuraAccess`, `RequiresValidUnitAuraInstance`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraSlots

**Versions:** all flavors `[FRETM]`

```lua
outContinuationToken, slots, ... = C_UnitAuras.GetAuraSlots(unit, filter?, maxSlots?, continuationToken?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |
| `filter` | `AuraFilters?` |  |
| `maxSlots` | `number?` |  |
| `continuationToken` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `outContinuationToken` | `number?` |  |
| `slots` | `number` | stride 1 |

Flags: `RequiresUnitAuraAccess`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetBuffDataByIndex

**Versions:** all flavors `[FRETM]`

```lua
aura = C_UnitAuras.GetBuffDataByIndex(unit, index, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters?` |  |

| Return | Type | Notes |
|---|---|---|
| `aura` | `AuraData?` |  |

Flags: `RequiresUnitAuraAccess`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetCooldownAuraBySpellID

**Versions:** all flavors `[FRETM]`

```lua
cooldownSpellID = C_UnitAuras.GetCooldownAuraBySpellID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `cooldownSpellID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetDebuffDataByIndex

**Versions:** all flavors `[FRETM]`

```lua
aura = C_UnitAuras.GetDebuffDataByIndex(unit, index, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters?` |  |

| Return | Type | Notes |
|---|---|---|
| `aura` | `AuraData?` |  |

Flags: `RequiresUnitAuraAccess`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetGroupBuffVisualAlerts

**Versions:** Forever, Retail `[FR---]`

```lua
visualAlerts = C_UnitAuras.GetGroupBuffVisualAlerts()
```

> Returns the alerts passed to SetGroupBuffVisualAlerts plus an entry for every linked rank spell of those group buffs.

| Return | Type | Notes |
|---|---|---|
| `visualAlerts` | [`GroupBuffVisualAlertInfo[]`](UnitConstants.md#groupbuffvisualalertinfo) |  |

### C_UnitAuras.GetHiddenGroupBuffs

**Versions:** Forever, Retail `[FR---]`

```lua
spellIDs = C_UnitAuras.GetHiddenGroupBuffs()
```

> Returns the spell IDs passed to SetHiddenGroupBuffs plus every linked rank spell of those group buffs.

| Return | Type | Notes |
|---|---|---|
| `spellIDs` | `number[]` |  |

### C_UnitAuras.GetPlayerAuraBySpellID

**Versions:** all flavors `[FRETM]`

```lua
aura = C_UnitAuras.GetPlayerAuraBySpellID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `aura` | `AuraData?` |  |

Flags: `SecretWhenUnitAuraRestricted`, `RequiresNonSecretAura`, `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetRefreshCarryOverDuration

**Versions:** Forever, Retail `[FR---]`

```lua
newDuration = C_UnitAuras.GetRefreshCarryOverDuration(auraInstanceUnit, auraInstanceID, spellID?)
```

> Returns the client-predicted amount of time that a new spellcast of the same spell would carry over to the new application of that aura. Takes an optional spellID to use as the new duration if that cannot be derived from the aura, if that value isn't supplied the aura's spellID will be used

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |
| `spellID` | `SpellIdentifier?` |  |

| Return | Type | Notes |
|---|---|---|
| `newDuration` | `number?` |  |

Flags: `RequiresUnitAuraAccess`, `RequiresValidUnitAuraInstance`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetRefreshExtendedDuration

**Versions:** all flavors `[FRETM]`

```lua
newDuration = C_UnitAuras.GetRefreshExtendedDuration(auraInstanceUnit, auraInstanceID, spellID?)
```

> Returns the client-predicted new duration of this aura if it were cast again right now. Takes an optional spellID to use as the new duration if that cannot be derived from the aura, if that value isn't supplied the aura's spellID will be used

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |
| `spellID` | `SpellIdentifier?` |  |

| Return | Type | Notes |
|---|---|---|
| `newDuration` | `number?` |  |

Flags: `RequiresUnitAuraAccess`, `RequiresValidUnitAuraInstance`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetUnitAuraBySpellID

**Versions:** all flavors `[FRETM]`

```lua
aura = C_UnitAuras.GetUnitAuraBySpellID(unit, spellID)
```

> Returns the first instance of an aura on a unit matching a given spell ID. Returns nil if no such aura is found. Additionally can return nil if querying a unit that is not visible (eg. party members on other maps).

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | NeverSecret |
| `spellID` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `aura` | `AuraData?` |  |

Flags: `SecretWhenUnitAuraRestricted`, `RequiresNonSecretAura`, `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetUnitAuraInstanceIDs

**Versions:** all flavors `[FRETM]`

```lua
auraInstanceIDs = C_UnitAuras.GetUnitAuraInstanceIDs(unit, filter, maxCount?, sortRule, sortDirection)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | NeverSecret |
| `filter` | `AuraFilters` |  |
| `maxCount` | `number?` |  |
| `sortRule` | [`UnitAuraSortRule`](UnitAuraShared.md#unitaurasortrule) | default `Unsorted` |
| `sortDirection` | [`UnitAuraSortDirection`](UnitAuraShared.md#unitaurasortdirection) | default `Normal` |

| Return | Type | Notes |
|---|---|---|
| `auraInstanceIDs` | `number[]` |  |

Flags: `RequiresUnitAuraAccess`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetUnitAuras

**Versions:** all flavors `[FRETM]`

```lua
auras = C_UnitAuras.GetUnitAuras(unit, filter, maxCount?, sortRule, sortDirection)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | NeverSecret |
| `filter` | `AuraFilters` |  |
| `maxCount` | `number?` |  |
| `sortRule` | [`UnitAuraSortRule`](UnitAuraShared.md#unitaurasortrule) | default `Unsorted` |
| `sortDirection` | [`UnitAuraSortDirection`](UnitAuraShared.md#unitaurasortdirection) | default `Normal` |

| Return | Type | Notes |
|---|---|---|
| `auras` | `AuraData[]` |  |

Flags: `RequiresUnitAuraAccess`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.IsAuraFilteredOutByInstanceID

**Versions:** all flavors `[FRETM]`

```lua
isFiltered = C_UnitAuras.IsAuraFilteredOutByInstanceID(unit, auraInstanceID, filter)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |
| `auraInstanceID` | `number` |  |
| `filter` | `AuraFilters` |  |

| Return | Type | Notes |
|---|---|---|
| `isFiltered` | `bool` |  |

Flags: `RequiresUnitAuraAccess`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.RemoveAuraSound

**Versions:** Forever, Retail `[FR---]`

```lua
C_UnitAuras.RemoveAuraSound(auraSoundID)
```

| Argument | Type | Notes |
|---|---|---|
| `auraSoundID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.RemovePrivateAuraAnchor

**Versions:** all flavors `[FRETM]`

```lua
C_UnitAuras.RemovePrivateAuraAnchor(anchorID)
```

| Argument | Type | Notes |
|---|---|---|
| `anchorID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.RemovePrivateAuraAppliedSound

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_UnitAuras.RemovePrivateAuraAppliedSound(privateAuraSoundID)
```

| Argument | Type | Notes |
|---|---|---|
| `privateAuraSoundID` | `number` |  |

### C_UnitAuras.ResetAuraDataProvider

**Versions:** all flavors `[FRETM]`

```lua
C_UnitAuras.ResetAuraDataProvider()
```

### C_UnitAuras.SetGroupBuffVisualAlerts

**Versions:** Forever, Retail `[FR---]`

```lua
C_UnitAuras.SetGroupBuffVisualAlerts(visualAlerts)
```

| Argument | Type | Notes |
|---|---|---|
| `visualAlerts` | [`GroupBuffVisualAlertInfo[]`](UnitConstants.md#groupbuffvisualalertinfo) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.SetHiddenGroupBuffs

**Versions:** Forever, Retail `[FR---]`

```lua
C_UnitAuras.SetHiddenGroupBuffs(spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIDs` | `number[]` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.SetPrivateWarningTextAnchor

**Versions:** all flavors `[FRETM]`

```lua
C_UnitAuras.SetPrivateWarningTextAnchor(parent, anchor?)
```

| Argument | Type | Notes |
|---|---|---|
| `parent` | `SimpleFrame` |  |
| `anchor` | [`AnchorBinding?`](UIShared.md#anchorbinding) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.SwitchAuraDataProvider

**Versions:** all flavors `[FRETM]`

```lua
C_UnitAuras.SwitchAuraDataProvider()
```

### C_UnitAuras.TriggerPrivateAuraShowDispelType

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_UnitAuras.TriggerPrivateAuraShowDispelType(show)
```

| Argument | Type | Notes |
|---|---|---|
| `show` | `bool` |  |

### C_UnitAuras.WantsAlteredForm

**Versions:** all flavors `[FRETM]`

```lua
wantsAlteredForm = C_UnitAuras.WantsAlteredForm(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `wantsAlteredForm` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AURA_DATA_PROVIDER_SWITCH](#aura_data_provider_switch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GROUP_BUFF_VISUAL_ALERTS_CHANGED](#group_buff_visual_alerts_changed) | ✓ | ✓ | · | · | · |
| [HIDDEN_GROUP_BUFFS_CHANGED](#hidden_group_buffs_changed) | ✓ | ✓ | · | · | · |
| [UNIT_AURA](#unit_aura) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_AURA_BLOCKED](#unit_aura_blocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_AURA_BLOCK_LIST_CLEARED](#unit_aura_block_list_cleared) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AURA_DATA_PROVIDER_SWITCH

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `useRealDataProvider` | `bool` |  |

Flags: `SynchronousEvent`

### GROUP_BUFF_VISUAL_ALERTS_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `visualAlerts` | [`GroupBuffVisualAlertInfo[]`](UnitConstants.md#groupbuffvisualalertinfo) |  |

> The payload matches GetGroupBuffVisualAlerts, including linked rank spells.
Flags: `SynchronousEvent`

### HIDDEN_GROUP_BUFFS_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `spellIDs` | `number[]` |  |

> The payload matches GetHiddenGroupBuffs, including linked rank spells.
Flags: `SynchronousEvent`

### UNIT_AURA

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `updateInfo` | [`UnitAuraUpdateInfo`](UnitConstants.md#unitauraupdateinfo) |  |

Flags: `SynchronousEvent`, `SecretWhenAurasRestricted`

### UNIT_AURA_BLOCKED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `auraInstanceID` | `number` | SecretValue |

Flags: `SynchronousEvent`

### UNIT_AURA_BLOCK_LIST_CLEARED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RequiresNonSecretAura` | Precondition |  | · | · | ✓ | ✓ | ✓ |
