# AbbreviatedNumberFormatterAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** AbbreviatedNumberFormatterAPI
- **Source file(s):** `AbbreviatedNumberFormatterAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddBreakpoint](#objaddbreakpoint) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearBreakpoints](#objclearbreakpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Copy](#objcopy) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBreakpoints](#objgetbreakpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetBreakpoints](#objresetbreakpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetBreakpoints](#objsetbreakpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AddBreakpoint

**Versions:** all flavors `[FRETM]`

```lua
obj:AddBreakpoint(breakpoint)
```

> Adds a new breakpoint to the formatter.

| Argument | Type | Notes |
|---|---|---|
| `breakpoint` | [`NumberAbbreviationBreakpoint`](LocalizationShared.md#numberabbreviationbreakpoint) |  |

Flags: `RequiresValidAbbreviationBreakpoints`, `SecretArguments=AllowedWhenUntainted`

### ClearBreakpoints

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearBreakpoints()
```

> Removes all configured breakpoints from the formatter.

### Copy

**Versions:** all flavors `[FRETM]`

```lua
copy = obj:Copy()
```

> Returns a new copy of this formatter.

| Return | Type | Notes |
|---|---|---|
| `copy` | `AbbreviatedNumberFormatter` |  |

Flags: `ReturnsNeverSecret`

### GetBreakpoints

**Versions:** all flavors `[FRETM]`

```lua
breakpoints = obj:GetBreakpoints()
```

> Returns a list of all configured breakpoints on this formatter.

| Return | Type | Notes |
|---|---|---|
| `breakpoints` | [`NumberAbbreviationBreakpoint[]`](LocalizationShared.md#numberabbreviationbreakpoint) |  |

### ResetBreakpoints

**Versions:** all flavors `[FRETM]`

```lua
obj:ResetBreakpoints()
```

> Removes all configured breakpoints from the formatter and replaces them with appropriate defaults for the client locale.

### SetBreakpoints

**Versions:** all flavors `[FRETM]`

```lua
obj:SetBreakpoints(breakpoints)
```

> Replaces all breakpoints on the formatter.

| Argument | Type | Notes |
|---|---|---|
| `breakpoints` | [`NumberAbbreviationBreakpoint[]`](LocalizationShared.md#numberabbreviationbreakpoint) |  |

Flags: `RequiresValidAbbreviationBreakpoints`, `SecretArguments=AllowedWhenUntainted`
