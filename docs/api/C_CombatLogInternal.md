# C_CombatLogInternal

- **Present in:** all flavors
- **Namespace:** `C_CombatLogInternal` (functions are called as `C_CombatLogInternal.Name(...)`)
- **Blizzard system name(s):** CombatLogInternal
- **Source file(s):** `CombatLogInternalDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetCurrentEventInfo](#c_combatloginternalgetcurrenteventinfo) | ◦ | ◦ | ◦ | ◦ |

### C_CombatLogInternal.GetCurrentEventInfo

**Versions:** none (also listed in Blizzard's export for Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[retm]`

```lua
C_CombatLogInternal.GetCurrentEventInfo()
```

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [COMBAT_LOG_EVENT_INTERNAL_UNFILTERED](#combat_log_event_internal_unfiltered) | ✓ | ✓ | ✓ | ✓ |

### COMBAT_LOG_EVENT_INTERNAL_UNFILTERED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`, `CallbackEvent`
