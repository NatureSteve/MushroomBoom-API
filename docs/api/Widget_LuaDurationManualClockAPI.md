# LuaDurationManualClockAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** LuaDurationManualClockAPI
- **Source file(s):** `LuaDurationManualClockAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AdvanceTime](#objadvancetime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetTime](#objresettime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RewindTime](#objrewindtime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTime](#objsettime) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AdvanceTime

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
obj:AdvanceTime(delta)
```

> Advances the clock by a specified number of seconds.

| Argument | Type | Notes |
|---|---|---|
| `delta` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:AdvanceTime(delta)
```

> Advances the clock by a specified number of seconds.

| Argument | Type | Notes |
|---|---|---|
| `delta` | `DurationSeconds` |  |

### ResetTime

**Versions:** all flavors `[FRETM]`

```lua
obj:ResetTime()
```

> Resets the clock to a zero time value.

### RewindTime

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
obj:RewindTime(delta)
```

> Rewinds the clock by a specified number of seconds.

| Argument | Type | Notes |
|---|---|---|
| `delta` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:RewindTime(delta)
```

> Rewinds the clock by a specified number of seconds.

| Argument | Type | Notes |
|---|---|---|
| `delta` | `DurationSeconds` |  |

### SetTime

**Versions:** all flavors `[FRETM]`

```lua
obj:SetTime(time)
```

> Sets the current clock timestamp to a given value.

| Argument | Type | Notes |
|---|---|---|
| `time` | `FrameTime` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
