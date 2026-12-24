# C_Trainer

- **Present in:** all flavors
- **Namespace:** `C_Trainer` (functions are called as `C_Trainer.Name(...)`)
- **Blizzard system name(s):** Trainer
- **Source file(s):** `TrainerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCategorizeTrainerUI](#c_trainergetcategorizetrainerui) | ✓ | ✓ | · | · | · |
| [GetTrainerType](#c_trainergettrainertype) | ✓ | ✓ | · | · | · |
| [SetCategorizeTrainerUI](#c_trainersetcategorizetrainerui) | ✓ | ✓ | · | · | · |

### C_Trainer.GetCategorizeTrainerUI

**Versions:** Forever, Retail `[FR---]`

```lua
value = C_Trainer.GetCategorizeTrainerUI()
```

| Return | Type | Notes |
|---|---|---|
| `value` | `bool` |  |

### C_Trainer.GetTrainerType

**Versions:** Forever, Retail `[FR---]`

```lua
trainerType = C_Trainer.GetTrainerType()
```

| Return | Type | Notes |
|---|---|---|
| `trainerType` | [`TrainerType`](TrainerConstants.md#trainertype) |  |

### C_Trainer.SetCategorizeTrainerUI

**Versions:** Forever, Retail `[FR---]`

```lua
C_Trainer.SetCategorizeTrainerUI(value)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [TRAINER_CLOSED](#trainer_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAINER_DESCRIPTION_UPDATE](#trainer_description_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAINER_SERVICE_INFO_NAME_UPDATE](#trainer_service_info_name_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAINER_SHOW](#trainer_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAINER_UPDATE](#trainer_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### TRAINER_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRAINER_DESCRIPTION_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRAINER_SERVICE_INFO_NAME_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### TRAINER_SHOW

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRAINER_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
