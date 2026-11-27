# C_PetBattles

- **Present in:** all flavors
- **Namespace:** `C_PetBattles` (functions are called as `C_PetBattles.Name(...)`)
- **Blizzard system name(s):** PetBattles
- **Source file(s):** `PetBattlesDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetBreedQuality](#c_petbattlesgetbreedquality) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIcon](#c_petbattlesgeticon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetName](#c_petbattlesgetname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPlayerNPC](#c_petbattlesisplayernpc) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsWildBattle](#c_petbattlesiswildbattle) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_PetBattles.GetBreedQuality

**Versions:** all flavors `[FRETM]`

```lua
quality = C_PetBattles.GetBreedQuality(petOwner, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `petOwner` | [`BattlePetOwner`](BattlePetConstants.md#battlepetowner) |  |
| `slot` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `quality` | [`BattlePetBreedQuality`](BattlePetConstants.md#battlepetbreedquality) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetBattles.GetIcon

**Versions:** all flavors `[FRETM]`

```lua
iconFileID = C_PetBattles.GetIcon(petOwner, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `petOwner` | [`BattlePetOwner`](BattlePetConstants.md#battlepetowner) |  |
| `slot` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `iconFileID` | `fileID` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PetBattles.GetName

**Versions:** all flavors `[FRETM]`

```lua
customName, speciesName = C_PetBattles.GetName(petOwner, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `petOwner` | [`BattlePetOwner`](BattlePetConstants.md#battlepetowner) |  |
| `slot` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `customName` | `string` |  |
| `speciesName` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PetBattles.IsPlayerNPC

**Versions:** all flavors `[FRETM]`

```lua
isPlayerNPC = C_PetBattles.IsPlayerNPC()
```

| Return | Type | Notes |
|---|---|---|
| `isPlayerNPC` | `bool` |  |

### C_PetBattles.IsWildBattle

**Versions:** all flavors `[FRETM]`

```lua
isWildBattle = C_PetBattles.IsWildBattle()
```

| Return | Type | Notes |
|---|---|---|
| `isWildBattle` | `bool` |  |
