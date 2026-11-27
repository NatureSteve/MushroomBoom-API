# FrameAPITabardModelBase

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPITabardModelBase
- **Source file(s):** `FrameAPITabardModelBaseDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanSaveTabardNow](#objcansavetabardnow) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CycleVariation](#objcyclevariation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLowerEmblemTexture](#objgetloweremblemtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUpperEmblemTexture](#objgetupperemblemtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InitializeTabardColors](#objinitializetabardcolors) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGuildTabard](#objisguildtabard) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Save](#objsave) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CanSaveTabardNow

**Versions:** all flavors `[FRETM]`

```lua
canSave = obj:CanSaveTabardNow()
```

| Return | Type | Notes |
|---|---|---|
| `canSave` | `bool` |  |

### CycleVariation

**Versions:** all flavors `[FRETM]`

```lua
obj:CycleVariation(variationIndex, delta)
```

| Argument | Type | Notes |
|---|---|---|
| `variationIndex` | `luaIndex` |  |
| `delta` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetLowerEmblemTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:GetLowerEmblemTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetUpperEmblemTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:GetUpperEmblemTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### InitializeTabardColors

**Versions:** all flavors `[FRETM]`

```lua
obj:InitializeTabardColors()
```

### IsGuildTabard

**Versions:** all flavors `[FRETM]`

```lua
isGuildTabard = obj:IsGuildTabard()
```

| Return | Type | Notes |
|---|---|---|
| `isGuildTabard` | `bool` |  |

### Save

**Versions:** all flavors `[FRETM]`

```lua
obj:Save()
```
