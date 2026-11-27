# C_XMLUtil

- **Present in:** all flavors
- **Namespace:** `C_XMLUtil` (functions are called as `C_XMLUtil.Name(...)`)
- **Blizzard system name(s):** XMLUtil
- **Source file(s):** `XMLUtilDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetTemplateInfo](#c_xmlutilgettemplateinfo) | ✓ | ✓ | ✓ | ✓ |
| [GetTemplates](#c_xmlutilgettemplates) | ✓ | ✓ | ✓ | ✓ |

### C_XMLUtil.GetTemplateInfo

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
templates = C_XMLUtil.GetTemplates()
```

| Return | Type | Notes |
|---|---|---|
| `templates` | [`XMLTemplateListInfo[]`](#xmltemplatelistinfo) |  |

## Types (enums, structures, constants)

### XMLTemplateInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |
| `width` | `number` |  |
| `height` | `number` |  |
| `keyValues` | [`XMLTemplateKeyValue[]`](#xmltemplatekeyvalue) |  |
| `inherits` | `cstring?` |  |
| `sourceLocation` | `string` |  |

### XMLTemplateKeyValue

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `key` | `cstring` |  |
| `keyType` | `cstring` |  |
| `type` | `cstring` |  |
| `value` | `cstring` |  |

### XMLTemplateListInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `type` | `cstring` |  |
