# Locale

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Locale
- **Source file(s):** `LocaleDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAvailableLocaleInfo](#getavailablelocaleinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAvailableLocales](#getavailablelocales) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentRegion](#getcurrentregion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLocale](#getlocale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOSLocale](#getoslocale) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetAvailableLocaleInfo

**Versions:** all flavors `[FRETM]`

```lua
localeInfos = GetAvailableLocaleInfo(ignoreLocaleRestrictions)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreLocaleRestrictions` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `localeInfos` | [`LocaleInfo[]`](#localeinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetAvailableLocales

**Versions:** all flavors `[FRETM]`

```lua
localeName, ... = GetAvailableLocales(ignoreLocaleRestrictions)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreLocaleRestrictions` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `localeName` | `cstring` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetCurrentRegion

**Versions:** all flavors `[FRETM]`

```lua
region = GetCurrentRegion()
```

| Return | Type | Notes |
|---|---|---|
| `region` | `number` |  |

### GetLocale

**Versions:** all flavors `[FRETM]`

```lua
localeName = GetLocale()
```

| Return | Type | Notes |
|---|---|---|
| `localeName` | `cstring` |  |

### GetOSLocale

**Versions:** all flavors `[FRETM]`

```lua
localeName = GetOSLocale()
```

| Return | Type | Notes |
|---|---|---|
| `localeName` | `cstring` |  |

## Types (enums, structures, constants)

### LocaleInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `localeId` | `number` |  |
| `localeName` | `cstring` |  |
