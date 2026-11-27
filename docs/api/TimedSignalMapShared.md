# TimedSignalMapShared

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** TimedSignalMapShared
- **Source file(s):** `TimedSignalMapSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### TimedSignalMapCallback

*CallbackType* · **Versions:** Forever, Retail `[FR---]`

```lua
function(key: number)
```

> Invoked by a timed signal map when a scheduled time has arrived.
### TimedSignalMapEntry

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `key` | `number` | The key that has been scheduled. |
| `time` | `FrameTime` | Absolute time, on the same clock as GetTime(), at which the key is scheduled to signal. |

> Structure associating a key with a scheduled time.
## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RequiresTimedSignalMapAccess` | Precondition | Error | ✓ | ✓ | · | · | · |
