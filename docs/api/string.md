# string

- **Present in:** Forever, Retail
- **Namespace:** `string` (functions are called as `string.Name(...)`)
- **Blizzard system name(s):** LuaStringExtensions
- **Source file(s):** `LuaStringExtensionsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [contains](#stringcontains) | ✓ | ✓ | · | · | · |
| [endswith](#stringendswith) | ✓ | ✓ | · | · | · |
| [ltrim](#stringltrim) | ✓ | ✓ | · | · | · |
| [rtrim](#stringrtrim) | ✓ | ✓ | · | · | · |
| [startswith](#stringstartswith) | ✓ | ✓ | · | · | · |
| [trim](#stringtrim) | ✓ | ✓ | · | · | · |

### string.contains

**Versions:** Forever, Retail `[FR---]`

```lua
contains = string.contains(str, substring)
```

> Returns true if a string contains the specified literal substring.

| Argument | Type | Notes |
|---|---|---|
| `str` | `stringView` | The string to search. |
| `substring` | `stringView` | The literal substring for which to search. |

| Return | Type | Notes |
|---|---|---|
| `contains` | `bool` | True if the string contains the specified substring; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### string.endswith

**Versions:** Forever, Retail `[FR---]`

```lua
endsWith = string.endswith(str, suffix)
```

> Returns true if a string ends with the specified suffix.

| Argument | Type | Notes |
|---|---|---|
| `str` | `stringView` | The string to inspect. |
| `suffix` | `stringView` | The suffix for which to search. |

| Return | Type | Notes |
|---|---|---|
| `endsWith` | `bool` | True if the string ends with the specified suffix; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### string.ltrim

**Versions:** Forever, Retail `[FR---]`

```lua
trimmed = string.ltrim(str, characters)
```

> Returns a string with all bytes in the specified character set removed from the start.

| Argument | Type | Notes |
|---|---|---|
| `str` | `stringView` | The string to trim. |
| `characters` | `stringView` | default ` \r\n\t`; The set of bytes to remove. |

| Return | Type | Notes |
|---|---|---|
| `trimmed` | `stringView` | The left-trimmed string. |

Flags: `SecretArguments=AllowedWhenUntainted`

### string.rtrim

**Versions:** Forever, Retail `[FR---]`

```lua
trimmed = string.rtrim(str, characters)
```

> Returns a string with all bytes in the specified character set removed from the end.

| Argument | Type | Notes |
|---|---|---|
| `str` | `stringView` | The string to trim. |
| `characters` | `stringView` | default ` \r\n\t`; The set of bytes to remove. |

| Return | Type | Notes |
|---|---|---|
| `trimmed` | `stringView` | The right-trimmed string. |

Flags: `SecretArguments=AllowedWhenUntainted`

### string.startswith

**Versions:** Forever, Retail `[FR---]`

```lua
startsWith = string.startswith(str, prefix)
```

> Returns true if a string starts with the specified prefix.

| Argument | Type | Notes |
|---|---|---|
| `str` | `stringView` | The string to inspect. |
| `prefix` | `stringView` | The prefix for which to search. |

| Return | Type | Notes |
|---|---|---|
| `startsWith` | `bool` | True if the string starts with the specified prefix; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### string.trim

**Versions:** Forever, Retail `[FR---]`

```lua
trimmed = string.trim(str, characters)
```

> Returns a string with all bytes in the specified character set removed from both ends.

| Argument | Type | Notes |
|---|---|---|
| `str` | `stringView` | The string to trim. |
| `characters` | `stringView` | default ` \r\n\t`; The set of bytes to remove. |

| Return | Type | Notes |
|---|---|---|
| `trimmed` | `stringView` | The trimmed string. |

Flags: `SecretArguments=AllowedWhenUntainted`
