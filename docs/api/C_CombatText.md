# C_CombatText

- **Present in:** all flavors
- **Namespace:** `C_CombatText` (functions are called as `C_CombatText.Name(...)`)
- **Blizzard system name(s):** CombatText
- **Source file(s):** `CombatTextDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetActiveUnit](#c_combattextgetactiveunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentEventInfo](#c_combattextgetcurrenteventinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetActiveUnit](#c_combattextsetactiveunit) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_CombatText.GetActiveUnit

**Versions:** all flavors `[FRETM]`

```lua
unitTarget = C_CombatText.GetActiveUnit()
```

| Return | Type | Notes |
|---|---|---|
| `unitTarget` | `string` |  |

Flags: `MayReturnNothing`

### C_CombatText.GetCurrentEventInfo

**Versions:** all flavors `[FRETM]`

```lua
C_CombatText.GetCurrentEventInfo()
```

Flags: `SecretReturns`

### C_CombatText.SetActiveUnit

**Versions:** all flavors `[FRETM]`

```lua
C_CombatText.SetActiveUnit(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

Flags: `RequiresDeclassifiedUnitIdentity`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [COMBAT_TEXT_UPDATE](#combat_text_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### COMBAT_TEXT_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `combatTextType` | `cstring` |  |

Flags: `SynchronousEvent`
