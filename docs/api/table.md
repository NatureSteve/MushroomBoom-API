# table

- **Present in:** Forever, Retail
- **Namespace:** `table` (functions are called as `table.Name(...)`)
- **Blizzard system name(s):** LuaTableExtensions
- **Source file(s):** `LuaTableExtensionsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [contains](#tablecontains) | ✓ | ✓ | · | · | · |
| [count](#tablecount) | ✓ | ✓ | · | · | · |
| [create](#tablecreate) | ✓ | ✓ | · | · | · |
| [freeze](#tablefreeze) | ✓ | ✓ | · | · | · |
| [getcountinfo](#tablegetcountinfo) | ✓ | ✓ | · | · | · |
| [indexof](#tableindexof) | ✓ | ✓ | · | · | · |
| [isempty](#tableisempty) | ✓ | ✓ | · | · | · |
| [isfrozen](#tableisfrozen) | ✓ | ✓ | · | · | · |
| [keys](#tablekeys) | ✓ | ✓ | · | · | · |
| [removeunordered](#tableremoveunordered) | ✓ | ✓ | · | · | · |
| [removevalue](#tableremovevalue) | ✓ | ✓ | · | · | · |
| [values](#tablevalues) | ✓ | ✓ | · | · | · |

### table.contains

**Versions:** Forever, Retail `[FR---]`

```lua
containsValue = table.contains(table, value?)
```

> Returns true if any value in the table compares equal to the specified value.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table to search. |
| `value` | `any?` | The value for which to search. |

| Return | Type | Notes |
|---|---|---|
| `containsValue` | `bool` | True if any entry in the table has the specified value. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.count

**Versions:** Forever, Retail `[FR---]`

```lua
count = table.count(table)
```

> Returns the number of entries in the table.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table whose entries will be counted. |

| Return | Type | Notes |
|---|---|---|
| `count` | `number` | The number of entries in the table. |

Flags: `SecretWhenLuaTableHasSecretKeys`, `SecretArguments=AllowedWhenUntainted`

### table.create

**Versions:** Forever, Retail `[FR---]`

```lua
table = table.create(arraySizeHint, nodeSizeHint)
```

> Creates an empty table with storage preallocated for the specified number of array and non-array entries.

| Argument | Type | Notes |
|---|---|---|
| `arraySizeHint` | `number` | The number of array entries for which to preallocate storage. |
| `nodeSizeHint` | `number` | default `0`; The number of non-array entries for which to preallocate storage. |

| Return | Type | Notes |
|---|---|---|
| `table` | `table` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.freeze

**Versions:** Forever, Retail `[FR---]`

```lua
frozen = table.freeze(table)
```

> Marks a supplied table as frozen, preventing any modifications to its contents, or replacement of its metatable. If the table has a pre-existing metatable with a '__newindex' table or function, assignments will pass through without raising errors. For tainted code, only tables created by the same addon making this function call are permitted to be frozen.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table to freeze. |

| Return | Type | Notes |
|---|---|---|
| `frozen` | `table` | The supplied table, passed through. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.getcountinfo

**Versions:** Forever, Retail `[FR---]`

```lua
numEntries, numPositiveIntegerKeys, maxPositiveIntegerKey = table.getcountinfo(table)
```

> Returns detailed information about the number and distribution of entries in the table.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table to inspect. |

| Return | Type | Notes |
|---|---|---|
| `numEntries` | `number` | The total number of entries in the table. |
| `numPositiveIntegerKeys` | `number` | The number of entries with positive integral keys. |
| `maxPositiveIntegerKey` | `number` | The largest positive integral key in the table, or zero if no such keys were found. |

Flags: `SecretWhenLuaTableHasSecretKeys`, `SecretArguments=AllowedWhenUntainted`

### table.indexof

**Versions:** Forever, Retail `[FR---]`

```lua
index = table.indexof(table, value?)
```

> Returns the first integer index whose value compares equal to the specified value, searching consecutively from index 1 until the first nil value.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table to search. |
| `value` | `any?` | The value for which to search. |

| Return | Type | Notes |
|---|---|---|
| `index` | `number?` | The first matching index, or nil if no match is found. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.isempty

**Versions:** Forever, Retail `[FR---]`

```lua
empty = table.isempty(table)
```

> Returns true if the table contains no entries.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` |  |

| Return | Type | Notes |
|---|---|---|
| `empty` | `bool` | True if the table contains no entries; otherwise false. |

Flags: `SecretWhenLuaTableHasSecretKeys`, `SecretArguments=AllowedWhenUntainted`

### table.isfrozen

**Versions:** Forever, Retail `[FR---]`

```lua
frozen = table.isfrozen(table)
```

> Returns true if a table has been marked as frozen.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table to inspect. |

| Return | Type | Notes |
|---|---|---|
| `frozen` | `bool` | True if the table has been made read-only; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.keys

**Versions:** Forever, Retail `[FR---]`

```lua
keys = table.keys(table)
```

> Returns an array containing the keys of the specified table.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table whose keys will be returned. |

| Return | Type | Notes |
|---|---|---|
| `keys` | `any` | An array containing the table's keys. The order of the returned keys is unspecified. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.removeunordered

**Versions:** Forever, Retail `[FR---]`

```lua
value = table.removeunordered(table, index?)
```

> Removes the value at the specified integer index by replacing it with the last value in the array and shortening the array by one element. The order of values in the array is not preserved.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table from which to remove a value. |
| `index` | `number?` | The integer index of the value to remove. If omitted, the last value is removed. |

| Return | Type | Notes |
|---|---|---|
| `value` | `any?` | The removed value, or nil if the index is outside the array bounds. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.removevalue

**Versions:** Forever, Retail `[FR---]`

```lua
removedCount = table.removevalue(table, value?)
```

> Removes all values equal to the specified value from the array portion of a table.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table from which to remove values. |
| `value` | `any?` | The value to remove. |

| Return | Type | Notes |
|---|---|---|
| `removedCount` | `number` | The number of values removed. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.values

**Versions:** Forever, Retail `[FR---]`

```lua
values = table.values(table)
```

> Returns an array containing the values of the specified table.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table whose values will be returned. |

| Return | Type | Notes |
|---|---|---|
| `values` | `any` | An array containing the table's values. The order of the returned values is unspecified. |

Flags: `SecretArguments=AllowedWhenUntainted`
