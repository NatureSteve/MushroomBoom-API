# Localization

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Localization
- **Source file(s):** `LocalizationDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AbbreviateLargeNumbers](#abbreviatelargenumbers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AbbreviateNumbers](#abbreviatenumbers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BreakUpLargeNumbers](#breakuplargenumbers) | ✓ | ✓ | · | · | · |
| [CaseAccentInsensitiveParse](#caseaccentinsensitiveparse) | ✓ | ✓ | · | · | · |
| [CreateAbbreviateConfig](#createabbreviateconfig) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeclineName](#declinename) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDefaultAbbreviationBreakpoints](#getdefaultabbreviationbreakpoints) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [GetNumDeclensionSets](#getnumdeclensionsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEuropeanNumbers](#iseuropeannumbers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LocalizedClassList](#localizedclasslist) | ✓ | ✓ | · | · | · |
| [SetEuropeanNumbers](#seteuropeannumbers) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AbbreviateLargeNumbers

**Versions:** all flavors `[FRETM]`

```lua
result = AbbreviateLargeNumbers(number, options?)
```

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |
| `options` | [`NumberAbbrevOptions?`](#numberabbrevoptions) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### AbbreviateNumbers

**Versions:** all flavors `[FRETM]`

```lua
result = AbbreviateNumbers(number, options?)
```

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |
| `options` | [`NumberAbbrevOptions?`](#numberabbrevoptions) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### BreakUpLargeNumbers

**Versions:** Forever, Retail `[FR---]`

```lua
result = BreakUpLargeNumbers(largeNumber, natural)
```

| Argument | Type | Notes |
|---|---|---|
| `largeNumber` | `number` |  |
| `natural` | `bool` | default `False`; NeverSecret |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### CaseAccentInsensitiveParse

**Versions:** Forever, Retail `[FR---]`

```lua
result = CaseAccentInsensitiveParse(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### CreateAbbreviateConfig

**Versions:** all flavors `[FRETM]`

```lua
config = CreateAbbreviateConfig(data)
```

| Argument | Type | Notes |
|---|---|---|
| `data` | [`NumberAbbreviationBreakpoint[]`](LocalizationShared.md#numberabbreviationbreakpoint) |  |

| Return | Type | Notes |
|---|---|---|
| `config` | `AbbreviateConfig` |  |

Flags: `RequiresRestrictedAbbreviationBreakpoints`, `SecretArguments=NotAllowed`

### DeclineName

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
declinedNames = DeclineName(name, gender?, declensionSet, namePartType?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `gender` | [`UnitSex?`](UnitSexConstants.md#unitsex) |  |
| `declensionSet` | `luaIndex` |  |
| `namePartType` | [`NamePartType?`](LocalizationShared.md#nameparttype) |  |

| Return | Type | Notes |
|---|---|---|
| `declinedNames` | `string` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
declinedNames = DeclineName(name, gender?, declensionSet)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `gender` | [`UnitSex?`](UnitSexConstants.md#unitsex) |  |
| `declensionSet` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `declinedNames` | `string` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetDefaultAbbreviationBreakpoints

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
breakpoints = GetDefaultAbbreviationBreakpoints(locale?)
```

| Argument | Type | Notes |
|---|---|---|
| `locale` | [`WowLocale?`](C_LFGList.md#wowlocale) |  |

| Return | Type | Notes |
|---|---|---|
| `breakpoints` | [`NumberAbbreviationBreakpoint[]`](LocalizationShared.md#numberabbreviationbreakpoint) |  |

Flags: `Namespace=C_StringUtil`, `SecretArguments=AllowedWhenUntainted`

### GetNumDeclensionSets

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
numDeclensionSets = GetNumDeclensionSets(name, gender?, namePartType?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `gender` | [`UnitSex?`](UnitSexConstants.md#unitsex) |  |
| `namePartType` | [`NamePartType?`](LocalizationShared.md#nameparttype) |  |

| Return | Type | Notes |
|---|---|---|
| `numDeclensionSets` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
numDeclensionSets = GetNumDeclensionSets(name, gender?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `gender` | [`UnitSex?`](UnitSexConstants.md#unitsex) |  |

| Return | Type | Notes |
|---|---|---|
| `numDeclensionSets` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsEuropeanNumbers

**Versions:** all flavors `[FRETM]`

```lua
enabled = IsEuropeanNumbers()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### LocalizedClassList

**Versions:** Forever, Retail `[FR---]`

```lua
result = LocalizedClassList(isFemale)
```

| Argument | Type | Notes |
|---|---|---|
| `isFemale` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `result` | `LuaValueVariant` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetEuropeanNumbers

**Versions:** all flavors `[FRETM]`

```lua
SetEuropeanNumbers(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### NumberAbbrevOptions

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `breakpointData` | [`NumberAbbreviationBreakpoint[]?`](LocalizationShared.md#numberabbreviationbreakpoint) | Order these from largest to smallest. |
| `locale` | `cstring?` | Locale controls whether standard asian abbreviation data will be used along with a small change in behavior for large number abbreviation when fractionDivisor is greater than zero. |
| `config` | `AbbreviateConfig?` | Provides a cached config object for optimal performance when calling abbreviation functions multiple times with the same options. |
