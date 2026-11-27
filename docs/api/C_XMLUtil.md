# C_XMLUtil

- **Present in:** all flavors
- **Namespace:** `C_XMLUtil` (functions are called as `C_XMLUtil.Name(...)`)
- **Blizzard system name(s):** XMLUtil
- **Source file(s):** `XMLUtilDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetTemplateInfo](#c_xmlutilgettemplateinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTemplates](#c_xmlutilgettemplates) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_XMLUtil.GetTemplateInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_XMLUtil.GetTemplateInfo(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`XMLTemplateInfo`](#xmltemplateinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_XMLUtil.GetTemplates

**Versions:** all flavors `[FRETM]`

```lua
templates = C_XMLUtil.GetTemplates()
```

| Return | Type | Notes |
|---|---|---|
| `templates` | [`XMLTemplateListInfo[]`](#xmltemplatelistinfo) |  |

## Types (enums, structures, constants)

### XMLTemplateInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |
| `width` | `number` |  |
| `height` | `number` |  |
| `keyValues` | [`XMLTemplateKeyValue[]`](#xmltemplatekeyvalue) |  |
| `inherits` | `cstring?` |  |
| `sourceLocation` | `string` |  |

### XMLTemplateKeyValue

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `key` | `cstring` |  |
| `keyType` | `cstring` |  |
| `type` | `cstring` |  |
| `value` | `cstring` |  |

### XMLTemplateListInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `type` | `cstring` |  |
