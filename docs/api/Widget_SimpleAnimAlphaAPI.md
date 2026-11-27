# SimpleAnimAlphaAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleAnimAlphaAPI
- **Source file(s):** `SimpleAnimAlphaAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetFromAlpha](#objgetfromalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetToAlpha](#objgettoalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFromAlpha](#objsetfromalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetToAlpha](#objsettoalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetFromAlpha

**Versions:** all flavors `[FRETM]`

```lua
normalizedAlpha = obj:GetFromAlpha()
```

| Return | Type | Notes |
|---|---|---|
| `normalizedAlpha` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Alpha']`

### GetToAlpha

**Versions:** all flavors `[FRETM]`

```lua
normalizedAlpha = obj:GetToAlpha()
```

| Return | Type | Notes |
|---|---|---|
| `normalizedAlpha` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Alpha']`

### SetFromAlpha

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFromAlpha(normalizedAlpha)
```

| Argument | Type | Notes |
|---|---|---|
| `normalizedAlpha` | `number` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Alpha']`, `SecretArguments=AllowedWhenUntainted`

### SetToAlpha

**Versions:** all flavors `[FRETM]`

```lua
obj:SetToAlpha(normalizedAlpha)
```

| Argument | Type | Notes |
|---|---|---|
| `normalizedAlpha` | `number` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Alpha']`, `SecretArguments=AllowedWhenUntainted`
