# C_ScribeUI

- **Present in:** Retail
- **Namespace:** `C_ScribeUI` (functions are called as `C_ScribeUI.Name(...)`)
- **Blizzard system name(s):** ScribeUI
- **Source file(s):** `ScribeUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetClassInfoFromClassID](#c_scribeuigetclassinfofromclassid) | · | ✓ | · | · | · |
| [GetCurrClassID](#c_scribeuigetcurrclassid) | · | ✓ | · | · | · |
| [SetCurrClassID](#c_scribeuisetcurrclassid) | · | ✓ | · | · | · |

### C_ScribeUI.GetClassInfoFromClassID

**Versions:** Retail `[-R---]`

```lua
classInfo = C_ScribeUI.GetClassInfoFromClassID(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | [`ScribeClassID`](#scribeclassid) |  |

| Return | Type | Notes |
|---|---|---|
| `classInfo` | [`ScribeClassInfo?`](#scribeclassinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ScribeUI.GetCurrClassID

**Versions:** Retail `[-R---]`

```lua
classID = C_ScribeUI.GetCurrClassID()
```

| Return | Type | Notes |
|---|---|---|
| `classID` | [`ScribeClassID`](#scribeclassid) |  |

### C_ScribeUI.SetCurrClassID

**Versions:** Retail `[-R---]`

```lua
C_ScribeUI.SetCurrClassID(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | [`ScribeClassID`](#scribeclassid) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SCRIBE_CLASS_CHANGED](#scribe_class_changed) | · | ✓ | · | · | · |

### SCRIBE_CLASS_CHANGED

**Versions:** Retail `[-R---]`

| Payload | Type | Notes |
|---|---|---|
| `classID` | [`ScribeClassID`](#scribeclassid) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ScribeClassID

Lua: `Enum.ScribeClassID`

*Enumeration* · **Versions:** Retail `[-R---]`

| Name | Value |
|---|---|
| `None` | 1492 |
| `Witch` | 1496 |
| `Slayer` | 1497 |
| `Inquisitor` | 1498 |

### ScribeClassInfo

*Structure* · **Versions:** Retail `[-R---]`

| Field | Type | Notes |
|---|---|---|
| `className` | `string` |  |
| `classDescription` | `string` |  |
| `classTextureAtlasName` | `string` |  |
| `traitTreeID` | `number` |  |
