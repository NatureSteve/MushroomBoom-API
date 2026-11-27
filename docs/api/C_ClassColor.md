# C_ClassColor

- **Present in:** all flavors
- **Namespace:** `C_ClassColor` (functions are called as `C_ClassColor.Name(...)`)
- **Blizzard system name(s):** ClassColor
- **Source file(s):** `ClassColorDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetClassColor](#c_classcolorgetclasscolor) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_ClassColor.GetClassColor

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
classColor = C_ClassColor.GetClassColor(className, tintColor?)
```

| Argument | Type | Notes |
|---|---|---|
| `className` | `string` |  |
| `tintColor` | `colorRGB (ColorMixin)?` |  |

| Return | Type | Notes |
|---|---|---|
| `classColor` | `colorRGB (ColorMixin)` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

**Signature in Era, TBC, MoP:**

```lua
classColor = C_ClassColor.GetClassColor(className)
```

| Argument | Type | Notes |
|---|---|---|
| `className` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `classColor` | `colorRGB (ColorMixin)` |  |

Flags: `MayReturnNothing`
