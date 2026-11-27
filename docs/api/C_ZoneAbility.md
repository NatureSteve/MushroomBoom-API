# C_ZoneAbility

- **Present in:** Retail
- **Namespace:** `C_ZoneAbility` (functions are called as `C_ZoneAbility.Name(...)`)
- **Blizzard system name(s):** ZoneAbility
- **Source file(s):** `ZoneAbilityDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetActiveAbilities](#c_zoneabilitygetactiveabilities) | ✓ | · | · | · |
| [GetZoneAbilityIcon](#c_zoneabilitygetzoneabilityicon) | ✓ | · | · | · |

### C_ZoneAbility.GetActiveAbilities

**Versions:** Retail `[R---]`

```lua
zoneAbilities = C_ZoneAbility.GetActiveAbilities()
```

| Return | Type | Notes |
|---|---|---|
| `zoneAbilities` | [`ZoneAbilityInfo[]`](#zoneabilityinfo) |  |

### C_ZoneAbility.GetZoneAbilityIcon

**Versions:** Retail `[R---]`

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

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `zoneAbilityID` | `number` |  |
| `uiPriority` | `number` |  |
| `spellID` | `number` |  |
| `textureKit` | `textureKit` |  |
| `tutorialText` | `cstring?` |  |
