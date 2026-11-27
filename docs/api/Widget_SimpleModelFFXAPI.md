# SimpleModelFFXAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleModelFFXAPI
- **Source file(s):** `SimpleModelFFXAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddCharacterLight](#objaddcharacterlight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AddLight](#objaddlight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AddPetLight](#objaddpetlight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetLights](#objresetlights) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AddCharacterLight

**Versions:** all flavors `[FRETM]`

```lua
obj:AddCharacterLight(index?, light)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number?` |  |
| `light` | [`ModelLight`](SharedScriptObjectModelLight.md#modellight) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### AddLight

**Versions:** all flavors `[FRETM]`

```lua
obj:AddLight(index?, light)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number?` |  |
| `light` | [`ModelLight`](SharedScriptObjectModelLight.md#modellight) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### AddPetLight

**Versions:** all flavors `[FRETM]`

```lua
obj:AddPetLight(index?, light)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number?` |  |
| `light` | [`ModelLight`](SharedScriptObjectModelLight.md#modellight) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ResetLights

**Versions:** all flavors `[FRETM]`

```lua
obj:ResetLights()
```
