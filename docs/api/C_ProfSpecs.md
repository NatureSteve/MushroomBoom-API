# C_ProfSpecs

- **Present in:** Forever, Retail
- **Namespace:** `C_ProfSpecs` (functions are called as `C_ProfSpecs.Name(...)`)
- **Blizzard system name(s):** ProfessionSpecUI
- **Source file(s):** `ProfessionSpecUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanRefundPath](#c_profspecscanrefundpath) | ✓ | ✓ | · | · | · |
| [CanUnlockTab](#c_profspecscanunlocktab) | ✓ | ✓ | · | · | · |
| [GetChildrenForPath](#c_profspecsgetchildrenforpath) | ✓ | ✓ | · | · | · |
| [GetConfigIDForSkillLine](#c_profspecsgetconfigidforskillline) | ✓ | ✓ | · | · | · |
| [GetCurrencyInfoForSkillLine](#c_profspecsgetcurrencyinfoforskillline) | ✓ | ✓ | · | · | · |
| [GetDefaultSpecSkillLine](#c_profspecsgetdefaultspecskillline) | ✓ | ✓ | · | · | · |
| [GetDescriptionForPath](#c_profspecsgetdescriptionforpath) | ✓ | ✓ | · | · | · |
| [GetDescriptionForPerk](#c_profspecsgetdescriptionforperk) | ✓ | ✓ | · | · | · |
| [GetEntryIDForPerk](#c_profspecsgetentryidforperk) | ✓ | ✓ | · | · | · |
| [GetNewSpecReminderProfName](#c_profspecsgetnewspecreminderprofname) | ✓ | ✓ | · | · | · |
| [GetPerksForPath](#c_profspecsgetperksforpath) | ✓ | ✓ | · | · | · |
| [GetRootPathForTab](#c_profspecsgetrootpathfortab) | ✓ | ✓ | · | · | · |
| [GetSourceTextForPath](#c_profspecsgetsourcetextforpath) | ✓ | ✓ | · | · | · |
| [GetSpecTabIDsForSkillLine](#c_profspecsgetspectabidsforskillline) | ✓ | ✓ | · | · | · |
| [GetSpecTabInfo](#c_profspecsgetspectabinfo) | ✓ | ✓ | · | · | · |
| [GetSpendCurrencyForPath](#c_profspecsgetspendcurrencyforpath) | ✓ | ✓ | · | · | · |
| [GetSpendEntryForPath](#c_profspecsgetspendentryforpath) | ✓ | ✓ | · | · | · |
| [GetStateForPath](#c_profspecsgetstateforpath) | ✓ | ✓ | · | · | · |
| [GetStateForPerk](#c_profspecsgetstateforperk) | ✓ | ✓ | · | · | · |
| [GetStateForTab](#c_profspecsgetstatefortab) | ✓ | ✓ | · | · | · |
| [GetTabInfo](#c_profspecsgettabinfo) | ✓ | ✓ | · | · | · |
| [GetUnlockEntryForPath](#c_profspecsgetunlockentryforpath) | ✓ | ✓ | · | · | · |
| [GetUnlockRankForPerk](#c_profspecsgetunlockrankforperk) | ✓ | ✓ | · | · | · |
| [ShouldShowPointsReminder](#c_profspecsshouldshowpointsreminder) | ✓ | ✓ | · | · | · |
| [ShouldShowPointsReminderForSkillLine](#c_profspecsshouldshowpointsreminderforskillline) | ✓ | ✓ | · | · | · |
| [ShouldShowSpecTab](#c_profspecsshouldshowspectab) | ✓ | ✓ | · | · | · |
| [SkillLineHasSpecialization](#c_profspecsskilllinehasspecialization) | ✓ | ✓ | · | · | · |

### C_ProfSpecs.CanRefundPath

**Versions:** Forever, Retail `[FR---]`

```lua
canRefund = C_ProfSpecs.CanRefundPath(pathID, configID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canRefund` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.CanUnlockTab

**Versions:** Forever, Retail `[FR---]`

```lua
canUnlock = C_ProfSpecs.CanUnlockTab(tabTreeID, configID)
```

| Argument | Type | Notes |
|---|---|---|
| `tabTreeID` | `number` |  |
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canUnlock` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetChildrenForPath

**Versions:** Forever, Retail `[FR---]`

```lua
childIDs = C_ProfSpecs.GetChildrenForPath(pathID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `childIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetConfigIDForSkillLine

**Versions:** Forever, Retail `[FR---]`

```lua
configID = C_ProfSpecs.GetConfigIDForSkillLine(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetCurrencyInfoForSkillLine

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_ProfSpecs.GetCurrencyInfoForSkillLine(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`SpecializationCurrencyInfo`](ProfessionSpecConstants.md#specializationcurrencyinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetDefaultSpecSkillLine

**Versions:** Forever, Retail `[FR---]`

```lua
defaultSpecSkillLine = C_ProfSpecs.GetDefaultSpecSkillLine()
```

| Return | Type | Notes |
|---|---|---|
| `defaultSpecSkillLine` | `number?` |  |

### C_ProfSpecs.GetDescriptionForPath

**Versions:** Forever, Retail `[FR---]`

```lua
description = C_ProfSpecs.GetDescriptionForPath(pathID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `description` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetDescriptionForPerk

**Versions:** Forever, Retail `[FR---]`

```lua
description = C_ProfSpecs.GetDescriptionForPerk(perkID)
```

| Argument | Type | Notes |
|---|---|---|
| `perkID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `description` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetEntryIDForPerk

**Versions:** Forever, Retail `[FR---]`

```lua
entryID = C_ProfSpecs.GetEntryIDForPerk(perkID)
```

| Argument | Type | Notes |
|---|---|---|
| `perkID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `entryID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetNewSpecReminderProfName

**Versions:** Forever, Retail `[FR---]`

```lua
profName = C_ProfSpecs.GetNewSpecReminderProfName()
```

| Return | Type | Notes |
|---|---|---|
| `profName` | `cstring?` |  |

### C_ProfSpecs.GetPerksForPath

**Versions:** Forever, Retail `[FR---]`

```lua
perkInfos = C_ProfSpecs.GetPerksForPath(pathID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `perkInfos` | [`SpecPerkInfo[]`](ProfessionSpecConstants.md#specperkinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetRootPathForTab

**Versions:** Forever, Retail `[FR---]`

```lua
rootPathID = C_ProfSpecs.GetRootPathForTab(tabTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `tabTreeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `rootPathID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetSourceTextForPath

**Versions:** Forever, Retail `[FR---]`

```lua
sourceText = C_ProfSpecs.GetSourceTextForPath(pathID, configID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `sourceText` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetSpecTabIDsForSkillLine

**Versions:** Forever, Retail `[FR---]`

```lua
specTabIDs = C_ProfSpecs.GetSpecTabIDsForSkillLine(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `specTabIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetSpecTabInfo

**Versions:** Forever, Retail `[FR---]`

```lua
specTabInfo = C_ProfSpecs.GetSpecTabInfo()
```

| Return | Type | Notes |
|---|---|---|
| `specTabInfo` | [`SpecializationTabInfo`](ProfessionSpecConstants.md#specializationtabinfo) |  |

### C_ProfSpecs.GetSpendCurrencyForPath

**Versions:** Forever, Retail `[FR---]`

```lua
currencyID = C_ProfSpecs.GetSpendCurrencyForPath(pathID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `currencyID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetSpendEntryForPath

**Versions:** Forever, Retail `[FR---]`

```lua
entryID = C_ProfSpecs.GetSpendEntryForPath(pathID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `entryID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetStateForPath

**Versions:** Forever, Retail `[FR---]`

```lua
state = C_ProfSpecs.GetStateForPath(pathID, configID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `state` | [`ProfessionsSpecPathState`](ProfessionSpecConstants.md#professionsspecpathstate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetStateForPerk

**Versions:** Forever, Retail `[FR---]`

```lua
state = C_ProfSpecs.GetStateForPerk(perkID, configID)
```

| Argument | Type | Notes |
|---|---|---|
| `perkID` | `number` |  |
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `state` | [`ProfessionsSpecPerkState`](ProfessionSpecConstants.md#professionsspecperkstate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetStateForTab

**Versions:** Forever, Retail `[FR---]`

```lua
tabInfo = C_ProfSpecs.GetStateForTab(tabTreeID, configID)
```

| Argument | Type | Notes |
|---|---|---|
| `tabTreeID` | `number` |  |
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `tabInfo` | [`ProfessionsSpecTabState`](ProfessionSpecConstants.md#professionsspectabstate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetTabInfo

**Versions:** Forever, Retail `[FR---]`

```lua
tabInfo = C_ProfSpecs.GetTabInfo(tabTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `tabTreeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `tabInfo` | [`ProfTabInfo?`](ProfessionSpecConstants.md#proftabinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetUnlockEntryForPath

**Versions:** Forever, Retail `[FR---]`

```lua
entryID = C_ProfSpecs.GetUnlockEntryForPath(pathID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `entryID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetUnlockRankForPerk

**Versions:** Forever, Retail `[FR---]`

```lua
unlockRank = C_ProfSpecs.GetUnlockRankForPerk(perkID)
```

| Argument | Type | Notes |
|---|---|---|
| `perkID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `unlockRank` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.ShouldShowPointsReminder

**Versions:** Forever, Retail `[FR---]`

```lua
showReminder = C_ProfSpecs.ShouldShowPointsReminder()
```

| Return | Type | Notes |
|---|---|---|
| `showReminder` | `bool` |  |

### C_ProfSpecs.ShouldShowPointsReminderForSkillLine

**Versions:** Forever, Retail `[FR---]`

```lua
showReminder = C_ProfSpecs.ShouldShowPointsReminderForSkillLine(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `showReminder` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.ShouldShowSpecTab

**Versions:** Forever, Retail `[FR---]`

```lua
showSpecTab = C_ProfSpecs.ShouldShowSpecTab()
```

| Return | Type | Notes |
|---|---|---|
| `showSpecTab` | `bool` |  |

### C_ProfSpecs.SkillLineHasSpecialization

**Versions:** Forever, Retail `[FR---]`

```lua
hasSpecialization = C_ProfSpecs.SkillLineHasSpecialization(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasSpecialization` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SKILL_LINE_SPECS_RANKS_CHANGED](#skill_line_specs_ranks_changed) | ✓ | ✓ | · | · | · |
| [SKILL_LINE_SPECS_UNLOCKED](#skill_line_specs_unlocked) | ✓ | ✓ | · | · | · |

### SKILL_LINE_SPECS_RANKS_CHANGED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `UniqueEvent`

### SKILL_LINE_SPECS_UNLOCKED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |
| `tradeSkillID` | `number` |  |

Flags: `UniqueEvent`
