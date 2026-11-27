# Locale

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Locale
- **Source file(s):** `LocaleDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetAvailableLocaleInfo](#getavailablelocaleinfo) | ✓ | ✓ | ✓ | ✓ |
| [GetAvailableLocales](#getavailablelocales) | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentRegion](#getcurrentregion) | ✓ | ✓ | ✓ | ✓ |
| [GetLocale](#getlocale) | ✓ | ✓ | ✓ | ✓ |
| [GetOSLocale](#getoslocale) | ✓ | ✓ | ✓ | ✓ |

### GetAvailableLocaleInfo

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
localeName = GetAvailableLocales(ignoreLocaleRestrictions)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreLocaleRestrictions` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `localeName` | `cstring` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetCurrentRegion

**Versions:** all flavors `[RETM]`

```lua
region = GetCurrentRegion()
```

| Return | Type | Notes |
|---|---|---|
| `region` | `number` |  |

### GetLocale

**Versions:** all flavors `[RETM]`

```lua
localeName = GetLocale()
```

| Return | Type | Notes |
|---|---|---|
| `localeName` | `cstring` |  |

### GetOSLocale

**Versions:** all flavors `[RETM]`

```lua
localeName = GetOSLocale()
```

| Return | Type | Notes |
|---|---|---|
| `localeName` | `cstring` |  |

## Types (enums, structures, constants)

### LocaleInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `localeId` | `number` |  |
| `localeName` | `cstring` |  |
