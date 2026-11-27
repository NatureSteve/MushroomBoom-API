# FrameAPIScenarioPOI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPIScenarioPOI
- **Source file(s):** `FrameAPIScenarioPOIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetScenarioTooltipText](#objgetscenariotooltiptext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UpdateMouseOverTooltip](#objupdatemouseovertooltip) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetScenarioTooltipText

**Versions:** all flavors `[FRETM]`

```lua
tooltipText = obj:GetScenarioTooltipText()
```

| Return | Type | Notes |
|---|---|---|
| `tooltipText` | `cstring?` |  |

### UpdateMouseOverTooltip

**Versions:** all flavors `[FRETM]`

```lua
hasTooltip = obj:UpdateMouseOverTooltip(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasTooltip` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
