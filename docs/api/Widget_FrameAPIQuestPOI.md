# FrameAPIQuestPOI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPIQuestPOI
- **Source file(s):** `FrameAPIQuestPOIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetNumTooltips](#objgetnumtooltips) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTooltipIndex](#objgettooltipindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UpdateMouseOverTooltip](#objupdatemouseovertooltip) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetNumTooltips

**Versions:** all flavors `[FRETM]`

```lua
numObjectives = obj:GetNumTooltips()
```

| Return | Type | Notes |
|---|---|---|
| `numObjectives` | `number` |  |

### GetTooltipIndex

**Versions:** all flavors `[FRETM]`

```lua
objectiveIndex = obj:GetTooltipIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `objectiveIndex` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UpdateMouseOverTooltip

**Versions:** all flavors `[FRETM]`

```lua
questID, numObjectives = obj:UpdateMouseOverTooltip(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |
| `numObjectives` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
