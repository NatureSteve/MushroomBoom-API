# C_SkillInfo

- **Present in:** all flavors
- **Namespace:** `C_SkillInfo` (functions are called as `C_SkillInfo.Name(...)`)
- **Blizzard system name(s):** SkillInfo
- **Source file(s):** `SkillInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AbandonSkill](#c_skillinfoabandonskill) | ✓ | ✓ | · | · | · |
| [CollapseSkillHeader](#c_skillinfocollapseskillheader) | ✓ | ✓ | · | · | · |
| [ExpandSkillHeader](#c_skillinfoexpandskillheader) | ✓ | ✓ | · | · | · |
| [GetNumSkillLines](#c_skillinfogetnumskilllines) | ✓ | ✓ | · | · | · |
| [GetSelectedSkill](#c_skillinfogetselectedskill) | ✓ | ✓ | · | · | · |
| [GetSkillLineInfo](#c_skillinfogetskilllineinfo) | ✓ | ✓ | · | · | · |
| [GetSkillLineInfoByID](#c_skillinfogetskilllineinfobyid) | ✓ | ✓ | · | · | · |
| [SetSelectedSkill](#c_skillinfosetselectedskill) | ✓ | ✓ | · | · | · |

### C_SkillInfo.AbandonSkill

**Versions:** Forever, Retail `[FR---]`

```lua
C_SkillInfo.AbandonSkill(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SkillInfo.CollapseSkillHeader

**Versions:** Forever, Retail `[FR---]`

```lua
C_SkillInfo.CollapseSkillHeader(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SkillInfo.ExpandSkillHeader

**Versions:** Forever, Retail `[FR---]`

```lua
C_SkillInfo.ExpandSkillHeader(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SkillInfo.GetNumSkillLines

**Versions:** Forever, Retail `[FR---]`

```lua
numSkillLines = C_SkillInfo.GetNumSkillLines()
```

| Return | Type | Notes |
|---|---|---|
| `numSkillLines` | `number` |  |

### C_SkillInfo.GetSelectedSkill

**Versions:** Forever, Retail `[FR---]`

```lua
index = C_SkillInfo.GetSelectedSkill()
```

| Return | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

### C_SkillInfo.GetSkillLineInfo

**Versions:** Forever, Retail `[FR---]`

```lua
skillLineAttributes = C_SkillInfo.GetSkillLineInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `skillLineAttributes` | [`SkillLineAttributes?`](#skilllineattributes) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SkillInfo.GetSkillLineInfoByID

**Versions:** Forever, Retail `[FR---]`

```lua
skillLineAttributes = C_SkillInfo.GetSkillLineInfoByID(ID)
```

| Argument | Type | Notes |
|---|---|---|
| `ID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `skillLineAttributes` | [`SkillLineAttributes?`](#skilllineattributes) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SkillInfo.SetSelectedSkill

**Versions:** Forever, Retail `[FR---]`

```lua
C_SkillInfo.SetSelectedSkill(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SKILL_LINES_CHANGED](#skill_lines_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### SKILL_LINES_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### SkillLineAttributes

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `skillID` | `number` |  |
| `name` | `cstring` |  |
| `isHeader` | `bool` |  |
| `isCollapsed` | `bool` |  |
| `rank` | `number` |  |
| `tempPoints` | `number` |  |
| `modifier` | `number` |  |
| `maxRank` | `number` |  |
| `isAbandonable` | `bool` |  |
| `stepCost` | `number` |  |
| `rankCost` | `number` |  |
| `minLevel` | `number` |  |
| `costType` | `number` |  |
| `parentSkillLineID` | `number` |  |
| `skillLineCategoryID` | `number` |  |
| `description` | `cstring` |  |
