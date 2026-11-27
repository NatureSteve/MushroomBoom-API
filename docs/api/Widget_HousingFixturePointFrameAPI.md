# HousingFixturePointFrameAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** HousingFixturePointFrameAPI
- **Source file(s):** `HousingFixturePointFrameAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HasAttachedFixture](#objhasattachedfixture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSelected](#objisselected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValid](#objisvalid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Select](#objselect) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUpdateCallback](#objsetupdatecallback) | ✓ | ✓ | ✓ | ✓ | ✓ |

### HasAttachedFixture

**Versions:** all flavors `[FRETM]`

```lua
hasAttachedFixture = obj:HasAttachedFixture()
```

| Return | Type | Notes |
|---|---|---|
| `hasAttachedFixture` | `bool` |  |

### IsSelected

**Versions:** all flavors `[FRETM]`

```lua
isSelected = obj:IsSelected()
```

| Return | Type | Notes |
|---|---|---|
| `isSelected` | `bool` |  |

### IsValid

**Versions:** all flavors `[FRETM]`

```lua
isValid = obj:IsValid()
```

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

### Select

**Versions:** all flavors `[FRETM]`

```lua
obj:Select()
```

### SetUpdateCallback

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUpdateCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`FixturePointUpdatedCallback`](#fixturepointupdatedcallback) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### FixturePointUpdatedCallback

*CallbackType* · **Versions:** all flavors `[FRETM]`

```lua
function()
```
