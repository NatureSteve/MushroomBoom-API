# C_BattlePet

- **Present in:** all flavors
- **Namespace:** `C_BattlePet` (functions are called as `C_BattlePet.Name(...)`)
- **Blizzard system name(s):** BattlePet
- **Source file(s):** `BattlePetDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [PET_BATTLE_ABILITY_CHANGED](#pet_battle_ability_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_ACTION_SELECTED](#pet_battle_action_selected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_AURA_APPLIED](#pet_battle_aura_applied) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_AURA_CANCELED](#pet_battle_aura_canceled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_AURA_CHANGED](#pet_battle_aura_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_CAPTURED](#pet_battle_captured) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_CLOSE](#pet_battle_close) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_FINAL_ROUND](#pet_battle_final_round) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_HEALTH_CHANGED](#pet_battle_health_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_LEVEL_CHANGED](#pet_battle_level_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_MAX_HEALTH_CHANGED](#pet_battle_max_health_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_OPENING_DONE](#pet_battle_opening_done) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_OPENING_START](#pet_battle_opening_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_OVER](#pet_battle_over) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_OVERRIDE_ABILITY](#pet_battle_override_ability) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_PET_CHANGED](#pet_battle_pet_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_PET_ROUND_PLAYBACK_COMPLETE](#pet_battle_pet_round_playback_complete) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_PET_ROUND_RESULTS](#pet_battle_pet_round_results) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_PET_TYPE_CHANGED](#pet_battle_pet_type_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_PVP_DUEL_REQUESTED](#pet_battle_pvp_duel_requested) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_PVP_DUEL_REQUEST_CANCEL](#pet_battle_pvp_duel_request_cancel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_QUEUE_PROPOSAL_ACCEPTED](#pet_battle_queue_proposal_accepted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_QUEUE_PROPOSAL_DECLINED](#pet_battle_queue_proposal_declined) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_QUEUE_PROPOSE_MATCH](#pet_battle_queue_propose_match) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_QUEUE_STATUS](#pet_battle_queue_status) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_XP_CHANGED](#pet_battle_xp_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### PET_BATTLE_ABILITY_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `abilityID` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_ACTION_SELECTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BATTLE_AURA_APPLIED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `auraInstanceID` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_AURA_CANCELED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `auraInstanceID` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_AURA_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `auraInstanceID` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_CAPTURED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_CLOSE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BATTLE_FINAL_ROUND

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_HEALTH_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `healthChange` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_LEVEL_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `newLevel` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_MAX_HEALTH_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `healthChange` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_OPENING_DONE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BATTLE_OPENING_START

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BATTLE_OVER

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BATTLE_OVERRIDE_ABILITY

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `abilityIndex` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_PET_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_PET_ROUND_PLAYBACK_COMPLETE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `roundNumber` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_PET_ROUND_RESULTS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `roundNumber` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_PET_TYPE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `stateValue` | `number` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_PVP_DUEL_REQUESTED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `fullName` | `cstring` |  |

Flags: `SynchronousEvent`

### PET_BATTLE_PVP_DUEL_REQUEST_CANCEL

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BATTLE_QUEUE_PROPOSAL_ACCEPTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BATTLE_QUEUE_PROPOSAL_DECLINED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BATTLE_QUEUE_PROPOSE_MATCH

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BATTLE_QUEUE_STATUS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BATTLE_XP_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `xpChange` | `number` |  |

Flags: `SynchronousEvent`
