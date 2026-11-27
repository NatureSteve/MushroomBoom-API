# C_NamePlate

- **Present in:** all flavors
- **Namespace:** `C_NamePlate` (functions are called as `C_NamePlate.Name(...)`)
- **Blizzard system name(s):** NamePlate
- **Source file(s):** `NamePlateDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetNamePlateForUnit](#c_nameplategetnameplateforunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNamePlateSize](#c_nameplategetnameplatesize) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNamePlates](#c_nameplategetnameplates) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetNamePlateSize](#c_nameplatesetnameplatesize) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_NamePlate.GetNamePlateForUnit

**Versions:** all flavors `[FRETM]`

```lua
nameplate = C_NamePlate.GetNamePlateForUnit(unitToken, includeForbidden)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenNamePlate` |  |
| `includeForbidden` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `nameplate` | `NamePlateFrame` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NamePlate.GetNamePlateSize

**Versions:** all flavors `[FRETM]`

```lua
width, height = C_NamePlate.GetNamePlateSize()
```

| Return | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |
| `height` | `uiUnit` |  |

### C_NamePlate.GetNamePlates

**Versions:** all flavors `[FRETM]`

```lua
nameplates = C_NamePlate.GetNamePlates()
```

| Return | Type | Notes |
|---|---|---|
| `nameplates` | `NamePlateFrame[]` |  |

### C_NamePlate.SetNamePlateSize

**Versions:** all flavors `[FRETM]`

```lua
C_NamePlate.SetNamePlateSize(width, height)
```

| Argument | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |
| `height` | `uiUnit` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`
