# C_ChromieTime

- **Present in:** Forever, Retail
- **Namespace:** `C_ChromieTime` (functions are called as `C_ChromieTime.Name(...)`)
- **Blizzard system name(s):** ChromieTimeInfo
- **Source file(s):** `ChromieTimeUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CloseUI](#c_chromietimecloseui) | ✓ | ✓ | · | · | · |
| [GetChromieTimeExpansionOption](#c_chromietimegetchromietimeexpansionoption) | ✓ | ✓ | · | · | · |
| [GetChromieTimeExpansionOptions](#c_chromietimegetchromietimeexpansionoptions) | ✓ | ✓ | · | · | · |
| [SelectChromieTimeOption](#c_chromietimeselectchromietimeoption) | ✓ | ✓ | · | · | · |

### C_ChromieTime.CloseUI

**Versions:** Forever, Retail `[FR---]`

```lua
C_ChromieTime.CloseUI()
```

### C_ChromieTime.GetChromieTimeExpansionOption

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_ChromieTime.GetChromieTimeExpansionOption(expansionRecID)
```

| Argument | Type | Notes |
|---|---|---|
| `expansionRecID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`ChromieTimeExpansionInfo?`](#chromietimeexpansioninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChromieTime.GetChromieTimeExpansionOptions

**Versions:** Forever, Retail `[FR---]`

```lua
expansionOptions = C_ChromieTime.GetChromieTimeExpansionOptions()
```

| Return | Type | Notes |
|---|---|---|
| `expansionOptions` | [`ChromieTimeExpansionInfo[]`](#chromietimeexpansioninfo) |  |

### C_ChromieTime.SelectChromieTimeOption

**Versions:** Forever, Retail `[FR---]`

```lua
C_ChromieTime.SelectChromieTimeOption(chromieTimeExpansionInfoId)
```

| Argument | Type | Notes |
|---|---|---|
| `chromieTimeExpansionInfoId` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### ChromieTimeExpansionInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `mapAtlas` | `textureAtlas` |  |
| `previewAtlas` | `textureAtlas` |  |
| `completed` | `bool` |  |
| `alreadyOn` | `bool` |  |
| `recommended` | `bool` |  |
| `sortPriority` | `number` |  |
