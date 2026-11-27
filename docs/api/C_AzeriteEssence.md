# C_AzeriteEssence

- **Present in:** all flavors
- **Namespace:** `C_AzeriteEssence` (functions are called as `C_AzeriteEssence.Name(...)`)
- **Blizzard system name(s):** AzeriteEssence
- **Source file(s):** `AzeriteEssenceDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ActivateEssence](#c_azeriteessenceactivateessence) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanActivateEssence](#c_azeriteessencecanactivateessence) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanDeactivateEssence](#c_azeriteessencecandeactivateessence) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanOpenUI](#c_azeriteessencecanopenui) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearPendingActivationEssence](#c_azeriteessenceclearpendingactivationessence) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CloseForge](#c_azeriteessencecloseforge) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEssenceHyperlink](#c_azeriteessencegetessencehyperlink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEssenceInfo](#c_azeriteessencegetessenceinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEssences](#c_azeriteessencegetessences) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMilestoneEssence](#c_azeriteessencegetmilestoneessence) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMilestoneInfo](#c_azeriteessencegetmilestoneinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMilestoneSpell](#c_azeriteessencegetmilestonespell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMilestones](#c_azeriteessencegetmilestones) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumUnlockedEssences](#c_azeriteessencegetnumunlockedessences) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumUsableEssences](#c_azeriteessencegetnumusableessences) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPendingActivationEssence](#c_azeriteessencegetpendingactivationessence) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasNeverActivatedAnyEssences](#c_azeriteessencehasneveractivatedanyessences) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasPendingActivationEssence](#c_azeriteessencehaspendingactivationessence) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAtForge](#c_azeriteessenceisatforge) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPendingActivationEssence](#c_azeriteessencesetpendingactivationessence) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnlockMilestone](#c_azeriteessenceunlockmilestone) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_AzeriteEssence.ActivateEssence

**Versions:** all flavors `[FRETM]`

```lua
C_AzeriteEssence.ActivateEssence(essenceID, milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |
| `milestoneID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.CanActivateEssence

**Versions:** all flavors `[FRETM]`

```lua
canActivate = C_AzeriteEssence.CanActivateEssence(essenceID, milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |
| `milestoneID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canActivate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.CanDeactivateEssence

**Versions:** all flavors `[FRETM]`

```lua
canDeactivate = C_AzeriteEssence.CanDeactivateEssence(milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `milestoneID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canDeactivate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.CanOpenUI

**Versions:** all flavors `[FRETM]`

```lua
canOpen = C_AzeriteEssence.CanOpenUI()
```

| Return | Type | Notes |
|---|---|---|
| `canOpen` | `bool` |  |

### C_AzeriteEssence.ClearPendingActivationEssence

**Versions:** all flavors `[FRETM]`

```lua
C_AzeriteEssence.ClearPendingActivationEssence()
```

### C_AzeriteEssence.CloseForge

**Versions:** all flavors `[FRETM]`

```lua
C_AzeriteEssence.CloseForge()
```

### C_AzeriteEssence.GetEssenceHyperlink

**Versions:** all flavors `[FRETM]`

```lua
link = C_AzeriteEssence.GetEssenceHyperlink(essenceID, rank)
```

| Argument | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |
| `rank` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.GetEssenceInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_AzeriteEssence.GetEssenceInfo(essenceID)
```

| Argument | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`AzeriteEssenceInfo`](#azeriteessenceinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.GetEssences

**Versions:** all flavors `[FRETM]`

```lua
essences = C_AzeriteEssence.GetEssences()
```

| Return | Type | Notes |
|---|---|---|
| `essences` | [`AzeriteEssenceInfo[]`](#azeriteessenceinfo) |  |

Flags: `MayReturnNothing`

### C_AzeriteEssence.GetMilestoneEssence

**Versions:** all flavors `[FRETM]`

```lua
essenceID = C_AzeriteEssence.GetMilestoneEssence(milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `milestoneID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.GetMilestoneInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_AzeriteEssence.GetMilestoneInfo(milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `milestoneID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`AzeriteMilestoneInfo`](#azeritemilestoneinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.GetMilestoneSpell

**Versions:** all flavors `[FRETM]`

```lua
spellID = C_AzeriteEssence.GetMilestoneSpell(milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `milestoneID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.GetMilestones

**Versions:** all flavors `[FRETM]`

```lua
milestones = C_AzeriteEssence.GetMilestones()
```

| Return | Type | Notes |
|---|---|---|
| `milestones` | [`AzeriteMilestoneInfo[]`](#azeritemilestoneinfo) |  |

Flags: `MayReturnNothing`

### C_AzeriteEssence.GetNumUnlockedEssences

**Versions:** all flavors `[FRETM]`

```lua
numUnlockedEssences = C_AzeriteEssence.GetNumUnlockedEssences()
```

| Return | Type | Notes |
|---|---|---|
| `numUnlockedEssences` | `number` |  |

### C_AzeriteEssence.GetNumUsableEssences

**Versions:** all flavors `[FRETM]`

```lua
numUsableEssences = C_AzeriteEssence.GetNumUsableEssences()
```

| Return | Type | Notes |
|---|---|---|
| `numUsableEssences` | `number` |  |

### C_AzeriteEssence.GetPendingActivationEssence

**Versions:** all flavors `[FRETM]`

```lua
essenceID = C_AzeriteEssence.GetPendingActivationEssence()
```

| Return | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |

### C_AzeriteEssence.HasNeverActivatedAnyEssences

**Versions:** all flavors `[FRETM]`

```lua
hasNeverActivatedAnyEssences = C_AzeriteEssence.HasNeverActivatedAnyEssences()
```

| Return | Type | Notes |
|---|---|---|
| `hasNeverActivatedAnyEssences` | `bool` |  |

### C_AzeriteEssence.HasPendingActivationEssence

**Versions:** all flavors `[FRETM]`

```lua
hasEssence = C_AzeriteEssence.HasPendingActivationEssence()
```

| Return | Type | Notes |
|---|---|---|
| `hasEssence` | `bool` |  |

### C_AzeriteEssence.IsAtForge

**Versions:** all flavors `[FRETM]`

```lua
isAtForge = C_AzeriteEssence.IsAtForge()
```

| Return | Type | Notes |
|---|---|---|
| `isAtForge` | `bool` |  |

### C_AzeriteEssence.SetPendingActivationEssence

**Versions:** all flavors `[FRETM]`

```lua
C_AzeriteEssence.SetPendingActivationEssence(essenceID)
```

| Argument | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.UnlockMilestone

**Versions:** all flavors `[FRETM]`

```lua
C_AzeriteEssence.UnlockMilestone(milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `milestoneID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AZERITE_ESSENCE_ACTIVATED](#azerite_essence_activated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AZERITE_ESSENCE_ACTIVATION_FAILED](#azerite_essence_activation_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AZERITE_ESSENCE_CHANGED](#azerite_essence_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AZERITE_ESSENCE_FORGE_CLOSE](#azerite_essence_forge_close) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AZERITE_ESSENCE_FORGE_OPEN](#azerite_essence_forge_open) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AZERITE_ESSENCE_MILESTONE_UNLOCKED](#azerite_essence_milestone_unlocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AZERITE_ESSENCE_UPDATE](#azerite_essence_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PENDING_AZERITE_ESSENCE_CHANGED](#pending_azerite_essence_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AZERITE_ESSENCE_ACTIVATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `slot` | [`AzeriteEssenceSlot`](AzeriteConstants.md#azeriteessenceslot) |  |
| `essenceID` | `number` |  |

Flags: `SynchronousEvent`

### AZERITE_ESSENCE_ACTIVATION_FAILED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `slot` | [`AzeriteEssenceSlot`](AzeriteConstants.md#azeriteessenceslot) |  |
| `essenceID` | `number` |  |

Flags: `SynchronousEvent`

### AZERITE_ESSENCE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |
| `newRank` | `number` |  |

Flags: `SynchronousEvent`

### AZERITE_ESSENCE_FORGE_CLOSE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AZERITE_ESSENCE_FORGE_OPEN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AZERITE_ESSENCE_MILESTONE_UNLOCKED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `milestoneID` | `number` |  |

Flags: `SynchronousEvent`

### AZERITE_ESSENCE_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### PENDING_AZERITE_ESSENCE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `essenceID` | `number?` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### AzeriteEssenceInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `name` | `cstring` |  |
| `rank` | `number` |  |
| `unlocked` | `bool` |  |
| `valid` | `bool` |  |
| `icon` | `fileID` |  |

### AzeriteMilestoneInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `requiredLevel` | `number` |  |
| `canUnlock` | `bool` |  |
| `unlocked` | `bool` |  |
| `rank` | `number?` |  |
| `slot` | [`AzeriteEssenceSlot?`](AzeriteConstants.md#azeriteessenceslot) |  |
