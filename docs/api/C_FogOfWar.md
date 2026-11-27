# C_FogOfWar

- **Present in:** all flavors
- **Namespace:** `C_FogOfWar` (functions are called as `C_FogOfWar.Name(...)`)
- **Blizzard system name(s):** FogOfWar
- **Source file(s):** `FogOfWarDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetFogOfWarForMap](#c_fogofwargetfogofwarformap) | ✓ | ✓ | · | · | · |
| [GetFogOfWarInfo](#c_fogofwargetfogofwarinfo) | ✓ | ✓ | · | · | · |

### C_FogOfWar.GetFogOfWarForMap

**Versions:** Forever, Retail `[FR---]`

```lua
fogOfWarID = C_FogOfWar.GetFogOfWarForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `fogOfWarID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_FogOfWar.GetFogOfWarInfo

**Versions:** Forever, Retail `[FR---]`

```lua
fogOfWarInfo = C_FogOfWar.GetFogOfWarInfo(fogOfWarID)
```

| Argument | Type | Notes |
|---|---|---|
| `fogOfWarID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `fogOfWarInfo` | [`FogOfWarInfo?`](#fogofwarinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [FOG_OF_WAR_UPDATED](#fog_of_war_updated) | ✓ | ✓ | · | · | · |

### FOG_OF_WAR_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### FogOfWarInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `fogOfWarID` | `number` |  |
| `backgroundAtlas` | `textureAtlas` |  |
| `maskAtlas` | `textureAtlas` |  |
| `maskScalar` | `number` |  |
