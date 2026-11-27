# C_SpellDiminish

- **Present in:** all flavors
- **Namespace:** `C_SpellDiminish` (functions are called as `C_SpellDiminish.Name(...)`)
- **Blizzard system name(s):** SpellDiminishUI
- **Source file(s):** `SpellDiminishUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAllSpellDiminishCategories](#c_spelldiminishgetallspelldiminishcategories) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellDiminishCategoryInfo](#c_spelldiminishgetspelldiminishcategoryinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSystemSupported](#c_spelldiminishissystemsupported) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldTrackSpellDiminishCategory](#c_spelldiminishshouldtrackspelldiminishcategory) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_SpellDiminish.GetAllSpellDiminishCategories

**Versions:** all flavors `[FRETM]`

```lua
categories = C_SpellDiminish.GetAllSpellDiminishCategories(ruleset?)
```

| Argument | Type | Notes |
|---|---|---|
| `ruleset` | [`SpellDiminishRuleset?`](SpellDiminishConstants.md#spelldiminishruleset) |  |

| Return | Type | Notes |
|---|---|---|
| `categories` | [`SpellDiminishCategoryInfo[]`](#spelldiminishcategoryinfo) |  |

Flags: `RequiresSpellDiminishUI`, `SecretArguments=AllowedWhenUntainted`

### C_SpellDiminish.GetSpellDiminishCategoryInfo

**Versions:** all flavors `[FRETM]`

```lua
categoryInfo = C_SpellDiminish.GetSpellDiminishCategoryInfo(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`SpellDiminishCategory`](SpellDiminishConstants.md#spelldiminishcategory) |  |

| Return | Type | Notes |
|---|---|---|
| `categoryInfo` | [`SpellDiminishCategoryInfo?`](#spelldiminishcategoryinfo) |  |

Flags: `RequiresSpellDiminishUI`, `SecretArguments=AllowedWhenUntainted`

### C_SpellDiminish.IsSystemSupported

**Versions:** all flavors `[FRETM]`

```lua
isSystemSupported = C_SpellDiminish.IsSystemSupported()
```

| Return | Type | Notes |
|---|---|---|
| `isSystemSupported` | `bool` |  |

### C_SpellDiminish.ShouldTrackSpellDiminishCategory

**Versions:** all flavors `[FRETM]`

```lua
isTracked = C_SpellDiminish.ShouldTrackSpellDiminishCategory(category, ruleset)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`SpellDiminishCategory`](SpellDiminishConstants.md#spelldiminishcategory) |  |
| `ruleset` | [`SpellDiminishRuleset`](SpellDiminishConstants.md#spelldiminishruleset) |  |

| Return | Type | Notes |
|---|---|---|
| `isTracked` | `bool` |  |

Flags: `RequiresSpellDiminishUI`, `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [UNIT_SPELL_DIMINISH_CATEGORY_STATE_UPDATED](#unit_spell_diminish_category_state_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |

### UNIT_SPELL_DIMINISH_CATEGORY_STATE_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `trackerInfo` | [`SpellDiminishTrackerInfo`](#spelldiminishtrackerinfo) |  |

Flags: `SynchronousEvent`, `SecretPayloads`

## Types (enums, structures, constants)

### SpellDiminishCategoryInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `category` | [`SpellDiminishCategory`](SpellDiminishConstants.md#spelldiminishcategory) |  |
| `name` | `cstring` |  |
| `icon` | `fileID?` |  |

### SpellDiminishTrackerInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `category` | [`SpellDiminishCategory`](SpellDiminishConstants.md#spelldiminishcategory) |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `showCountdown` | `bool` |  |
| `isImmune` | `bool` |  |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RequiresSpellDiminishUI` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ | ✓ |
