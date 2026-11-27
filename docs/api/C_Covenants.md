# C_Covenants

- **Present in:** Retail
- **Namespace:** `C_Covenants` (functions are called as `C_Covenants.Name(...)`)
- **Blizzard system name(s):** Covenant
- **Source file(s):** `CovenantsDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetActiveCovenantID](#c_covenantsgetactivecovenantid) | ✓ | · | · | · |
| [GetCovenantData](#c_covenantsgetcovenantdata) | ✓ | · | · | · |
| [GetCovenantIDs](#c_covenantsgetcovenantids) | ✓ | · | · | · |

### C_Covenants.GetActiveCovenantID

**Versions:** Retail `[R---]`

```lua
covenantID = C_Covenants.GetActiveCovenantID()
```

| Return | Type | Notes |
|---|---|---|
| `covenantID` | `number` |  |

### C_Covenants.GetCovenantData

**Versions:** Retail `[R---]`

```lua
data = C_Covenants.GetCovenantData(covenantID)
```

| Argument | Type | Notes |
|---|---|---|
| `covenantID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | [`CovenantData?`](#covenantdata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Covenants.GetCovenantIDs

**Versions:** Retail `[R---]`

```lua
covenantID = C_Covenants.GetCovenantIDs()
```

| Return | Type | Notes |
|---|---|---|
| `covenantID` | `number[]` |  |

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [COVENANT_CHOSEN](#covenant_chosen) | ✓ | · | · | · |

### COVENANT_CHOSEN

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `covenantID` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CovenantData

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `textureKit` | `textureKit` |  |
| `celebrationSoundKit` | `number` |  |
| `animaChannelSelectSoundKit` | `number` |  |
| `animaChannelActiveSoundKit` | `number` |  |
| `animaGemsFullSoundKit` | `number` |  |
| `animaNewGemSoundKit` | `number` |  |
| `animaReinforceSelectSoundKit` | `number` |  |
| `upgradeTabSelectSoundKitID` | `number` |  |
| `reservoirFullSoundKitID` | `number` |  |
| `beginResearchSoundKitID` | `number` |  |
| `renownFanfareSoundKitID` | `number` |  |
| `factionID` | `number` |  |
| `name` | `cstring` |  |
| `soulbindIDs` | `number[]` |  |
