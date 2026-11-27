# C_Trainer

- **Present in:** all flavors
- **Namespace:** `C_Trainer` (functions are called as `C_Trainer.Name(...)`)
- **Blizzard system name(s):** Trainer
- **Source file(s):** `TrainerDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [TRAINER_CLOSED](#trainer_closed) | ✓ | ✓ | ✓ | ✓ |
| [TRAINER_DESCRIPTION_UPDATE](#trainer_description_update) | ✓ | ✓ | ✓ | ✓ |
| [TRAINER_SERVICE_INFO_NAME_UPDATE](#trainer_service_info_name_update) | ✓ | ✓ | ✓ | ✓ |
| [TRAINER_SHOW](#trainer_show) | ✓ | ✓ | ✓ | ✓ |
| [TRAINER_UPDATE](#trainer_update) | ✓ | ✓ | ✓ | ✓ |

### TRAINER_CLOSED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### TRAINER_DESCRIPTION_UPDATE

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### TRAINER_SERVICE_INFO_NAME_UPDATE

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

### TRAINER_SHOW

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### TRAINER_UPDATE

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`
