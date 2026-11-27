# C_ImmersiveInteraction

- **Present in:** all flavors
- **Namespace:** `C_ImmersiveInteraction` (functions are called as `C_ImmersiveInteraction.Name(...)`)
- **Blizzard system name(s):** ImmersiveInteraction
- **Source file(s):** `ImmersiveInteractionManagerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HasImmersiveInteraction](#c_immersiveinteractionhasimmersiveinteraction) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_ImmersiveInteraction.HasImmersiveInteraction

**Versions:** all flavors `[FRETM]`

```lua
immersiveInteraction = C_ImmersiveInteraction.HasImmersiveInteraction()
```

| Return | Type | Notes |
|---|---|---|
| `immersiveInteraction` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [IMMERSIVE_INTERACTION_BEGIN](#immersive_interaction_begin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IMMERSIVE_INTERACTION_END](#immersive_interaction_end) | ✓ | ✓ | ✓ | ✓ | ✓ |

### IMMERSIVE_INTERACTION_BEGIN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### IMMERSIVE_INTERACTION_END

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
