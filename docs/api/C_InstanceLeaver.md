# C_InstanceLeaver

- **Present in:** Retail
- **Namespace:** `C_InstanceLeaver` (functions are called as `C_InstanceLeaver.Name(...)`)
- **Blizzard system name(s):** InstanceLeaverInfo
- **Source file(s):** `InstanceLeaverInfoDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [IsPlayerLeaver](#c_instanceleaverisplayerleaver) | ✓ | · | · | · |

### C_InstanceLeaver.IsPlayerLeaver

**Versions:** Retail `[R---]`

```lua
isLeaver = C_InstanceLeaver.IsPlayerLeaver()
```

> Returns whether the player is considered a leaver for repeatedly abandoning mythic+ groups.

| Return | Type | Notes |
|---|---|---|
| `isLeaver` | `bool` |  |

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [INSTANCE_LEAVER_STATUS_CHANGED](#instance_leaver_status_changed) | ✓ | · | · | · |

### INSTANCE_LEAVER_STATUS_CHANGED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `isLeaver` | `bool` |  |

Flags: `SynchronousEvent`
