# C_AssistedCombat

- **Present in:** all flavors
- **Namespace:** `C_AssistedCombat` (functions are called as `C_AssistedCombat.Name(...)`)
- **Blizzard system name(s):** AssistedCombat
- **Source file(s):** `AssistedCombatDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetActionSpell](#c_assistedcombatgetactionspell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNextCastSpell](#c_assistedcombatgetnextcastspell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRotationSpells](#c_assistedcombatgetrotationspells) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAvailable](#c_assistedcombatisavailable) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_AssistedCombat.GetActionSpell

**Versions:** all flavors `[FRETM]`

```lua
spellID = C_AssistedCombat.GetActionSpell()
```

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number?` |  |

### C_AssistedCombat.GetNextCastSpell

**Versions:** all flavors `[FRETM]`

```lua
spellID = C_AssistedCombat.GetNextCastSpell(checkForVisibleButton)
```

| Argument | Type | Notes |
|---|---|---|
| `checkForVisibleButton` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AssistedCombat.GetRotationSpells

**Versions:** all flavors `[FRETM]`

```lua
spellIDs = C_AssistedCombat.GetRotationSpells()
```

| Return | Type | Notes |
|---|---|---|
| `spellIDs` | `number[]` |  |

### C_AssistedCombat.IsAvailable

**Versions:** all flavors `[FRETM]`

```lua
isAvailable, failureReason = C_AssistedCombat.IsAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |
| `failureReason` | `string` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ASSISTED_COMBAT_ACTION_SPELL_CAST](#assisted_combat_action_spell_cast) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ASSISTED_COMBAT_ACTION_SPELL_CAST

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
