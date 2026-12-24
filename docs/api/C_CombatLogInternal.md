# C_CombatLogInternal

- **Present in:** all flavors
- **Namespace:** `C_CombatLogInternal` (functions are called as `C_CombatLogInternal.Name(...)`)
- **Blizzard system name(s):** CombatLogInternal
- **Source file(s):** `CombatLogInternalDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCurrentEventInfo](#c_combatloginternalgetcurrenteventinfo) | ◦ | ◦ | ◦ | ◦ | ◦ |

### C_CombatLogInternal.GetCurrentEventInfo

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_CombatLogInternal.GetCurrentEventInfo()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [COMBAT_LOG_EVENT_INTERNAL_UNFILTERED](#combat_log_event_internal_unfiltered) | ✓ | ✓ | ✓ | ✓ | ✓ |

### COMBAT_LOG_EVENT_INTERNAL_UNFILTERED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`, `CallbackEvent`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` fails with "unknown event".**
