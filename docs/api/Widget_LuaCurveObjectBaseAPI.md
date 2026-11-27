# LuaCurveObjectBaseAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** LuaCurveObjectBaseAPI
- **Source file(s):** `LuaCurveObjectBaseAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetType](#objgettype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasSecretValues](#objhassecretvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetType](#objsettype) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetType

**Versions:** all flavors `[FRETM]`

```lua
curveType = obj:GetType()
```

> Returns the configured type of the curve.

| Return | Type | Notes |
|---|---|---|
| `curveType` | [`LuaCurveType`](LuaCurveObjectConstants.md#luacurvetype) |  |

### HasSecretValues

**Versions:** all flavors `[FRETM]`

```lua
hasSecretValues = obj:HasSecretValues()
```

> Returns true if the curve has been configured with any secret values. Curves with secret values always produce secret results when evaluated.

| Return | Type | Notes |
|---|---|---|
| `hasSecretValues` | `bool` |  |

Flags: `ReturnsNeverSecret`

### SetType

**Versions:** all flavors `[FRETM]`

```lua
obj:SetType(type)
```

> Changes the evaluation type of the curve.

| Argument | Type | Notes |
|---|---|---|
| `type` | [`LuaCurveType`](LuaCurveObjectConstants.md#luacurvetype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`
