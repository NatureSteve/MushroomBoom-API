# C_TableUtil

- **Present in:** Era, TBC, MoP
- **Namespace:** `C_TableUtil` (functions are called as `C_TableUtil.Name(...)`)
- **Blizzard system name(s):** LuaTableUtil
- **Source file(s):** `LuaTableUtilDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [FindIndexedMismatch](#c_tableutilfindindexedmismatch) | · | · | ✓ | ✓ | ✓ |
| [count](#c_tableutilcount) | · | · | ◦ | ◦ | ◦ |
| [create](#c_tableutilcreate) | · | · | ◦ | ◦ | ◦ |
| [freeze](#c_tableutilfreeze) | · | · | ◦ | ◦ | ◦ |
| [isfrozen](#c_tableutilisfrozen) | · | · | ◦ | ◦ | ◦ |

### C_TableUtil.FindIndexedMismatch

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
index = C_TableUtil.FindIndexedMismatch(t1, t2)
```

> Given two tables, finds the first index in the range (1, #t1) and (1, #t2) where two elements compare as inequal, or nil if no such elements are found.

| Argument | Type | Notes |
|---|---|---|
| `t1` | `LuaValueReference` |  |
| `t2` | `LuaValueReference` |  |

| Return | Type | Notes |
|---|---|---|
| `index` | `number?` |  |

### C_TableUtil.count

**Versions:** none (also listed in Blizzard's export for Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[--etm]`

```lua
numTableNodes, numArrayNodes, maxArrayIndex = C_TableUtil.count(table)
```

| Argument | Type | Notes |
|---|---|---|
| `table` | `LuaValueReference` |  |

| Return | Type | Notes |
|---|---|---|
| `numTableNodes` | `number` | Total number of elements within the table |
| `numArrayNodes` | `number` | Total number of elements within the table that had integral keys in the range [1..numTableNodes] |
| `maxArrayIndex` | `number` | Largest integral key within the table, or zero if no such keys were found |

Flags: `MayReturnNothing`, `Namespace=table`

### C_TableUtil.create

**Versions:** none (also listed in Blizzard's export for Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[--etm]`

```lua
table = C_TableUtil.create(arraySizeHint, nodeSizeHint)
```

| Argument | Type | Notes |
|---|---|---|
| `arraySizeHint` | `number` |  |
| `nodeSizeHint` | `number` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `table` | `LuaValueReference` |  |

Flags: `Namespace=table`

### C_TableUtil.freeze

**Versions:** none (also listed in Blizzard's export for Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[--etm]`

```lua
C_TableUtil.freeze(table)
```

> Marks a supplied table as frozen, preventing any modifications to its contents, or replacement of its metatable. If the table has a pre-existing metatable with a '__newindex' table or function, assignments will pass through without raising errors. For tainted code, only tables created by the same addon making this function call are permitted to be frozen.

| Argument | Type | Notes |
|---|---|---|
| `table` | `LuaValueReference` |  |

Flags: `Namespace=table`

### C_TableUtil.isfrozen

**Versions:** none (also listed in Blizzard's export for Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[--etm]`

```lua
frozen = C_TableUtil.isfrozen(table)
```

> Returns true if a table has been marked as frozen.

| Argument | Type | Notes |
|---|---|---|
| `table` | `LuaValueReference` |  |

| Return | Type | Notes |
|---|---|---|
| `frozen` | `bool` |  |

Flags: `Namespace=table`
