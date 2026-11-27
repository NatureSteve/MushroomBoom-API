# C_ZoneAbility

- **Present in:** Forever, Retail
- **Namespace:** `C_ZoneAbility` (functions are called as `C_ZoneAbility.Name(...)`)
- **Blizzard system name(s):** ZoneAbility
- **Source file(s):** `ZoneAbilityDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetActiveAbilities](#c_zoneabilitygetactiveabilities) | ✓ | ✓ | · | · | · |
| [GetZoneAbilityIcon](#c_zoneabilitygetzoneabilityicon) | ✓ | ✓ | · | · | · |

### C_ZoneAbility.GetActiveAbilities

**Versions:** Forever, Retail `[FR---]`

```lua
zoneAbilities = C_ZoneAbility.GetActiveAbilities()
```

| Return | Type | Notes |
|---|---|---|
| `zoneAbilities` | [`ZoneAbilityInfo[]`](#zoneabilityinfo) |  |

### C_ZoneAbility.GetZoneAbilityIcon

**Versions:** Forever, Retail `[FR---]`

```lua
zoneAbilityIconID = C_ZoneAbility.GetZoneAbilityIcon(zoneAbilitySpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `zoneAbilitySpellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `zoneAbilityIconID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### ZoneAbilityInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `zoneAbilityID` | `number` |  |
| `uiPriority` | `number` |  |
| `spellID` | `number` |  |
| `textureKit` | `textureKit` |  |
| `tutorialText` | `cstring?` |  |
