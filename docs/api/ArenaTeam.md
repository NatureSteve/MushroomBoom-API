# ArenaTeam

- **Present in:** Era, TBC, MoP
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ArenaTeam
- **Source file(s):** `ArenaTeamDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AcceptArenaTeam](#acceptarenateam) | · | · | ✓ | ✓ | ✓ |
| [ArenaTeamDisband](#arenateamdisband) | · | · | ✓ | ✓ | ✓ |
| [ArenaTeamInviteByName](#arenateaminvitebyname) | · | · | ✓ | ✓ | ✓ |
| [ArenaTeamLeave](#arenateamleave) | · | · | ✓ | ✓ | ✓ |
| [ArenaTeamSetLeaderByName](#arenateamsetleaderbyname) | · | · | ✓ | ✓ | ✓ |
| [ArenaTeamUninviteByName](#arenateamuninvitebyname) | · | · | ✓ | ✓ | ✓ |
| [DeclineArenaTeam](#declinearenateam) | · | · | ✓ | ✓ | ✓ |

### AcceptArenaTeam

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
AcceptArenaTeam()
```

### ArenaTeamDisband

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
ArenaTeamDisband(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

### ArenaTeamInviteByName

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
ArenaTeamInviteByName(index, target)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `target` | `cstring` |  |

### ArenaTeamLeave

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
ArenaTeamLeave(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

### ArenaTeamSetLeaderByName

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
ArenaTeamSetLeaderByName(index, target)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `target` | `cstring` |  |

### ArenaTeamUninviteByName

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
ArenaTeamUninviteByName(index, target)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `target` | `cstring` |  |

### DeclineArenaTeam

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
DeclineArenaTeam()
```
