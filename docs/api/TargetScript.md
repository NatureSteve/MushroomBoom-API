# TargetScript

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** TargetScript
- **Source file(s):** `TargetScriptDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AssistUnit](#assistunit) | ✓ | ✓ | ✓ | ✓ |
| [AttackTarget](#attacktarget) | ✓ | ✓ | ✓ | ✓ |
| [ClearFocus](#clearfocus) | ✓ | ✓ | ✓ | ✓ |
| [ClearTarget](#cleartarget) | ✓ | ✓ | ✓ | ✓ |
| [FocusUnit](#focusunit) | ✓ | ✓ | ✓ | ✓ |
| [IsTargetLoose](#istargetloose) | ✓ | ✓ | ✓ | ✓ |
| [TargetDirectionEnemy](#targetdirectionenemy) | ✓ | ✓ | ✓ | ✓ |
| [TargetDirectionFinished](#targetdirectionfinished) | ✓ | ✓ | ✓ | ✓ |
| [TargetDirectionFriend](#targetdirectionfriend) | ✓ | ✓ | ✓ | ✓ |
| [TargetLastEnemy](#targetlastenemy) | ✓ | ✓ | ✓ | ✓ |
| [TargetLastFriend](#targetlastfriend) | ✓ | ✓ | ✓ | ✓ |
| [TargetLastTarget](#targetlasttarget) | ✓ | ✓ | ✓ | ✓ |
| [TargetNearest](#targetnearest) | ✓ | ✓ | ✓ | ✓ |
| [TargetNearestEnemy](#targetnearestenemy) | ✓ | ✓ | ✓ | ✓ |
| [TargetNearestEnemyPlayer](#targetnearestenemyplayer) | ✓ | ✓ | ✓ | ✓ |
| [TargetNearestFriend](#targetnearestfriend) | ✓ | ✓ | ✓ | ✓ |
| [TargetNearestFriendPlayer](#targetnearestfriendplayer) | ✓ | ✓ | ✓ | ✓ |
| [TargetNearestPartyMember](#targetnearestpartymember) | ✓ | ✓ | ✓ | ✓ |
| [TargetNearestRaidMember](#targetnearestraidmember) | ✓ | ✓ | ✓ | ✓ |
| [TargetPriorityHighlightEnd](#targetpriorityhighlightend) | ✓ | ✓ | ✓ | ✓ |
| [TargetPriorityHighlightStart](#targetpriorityhighlightstart) | ✓ | ✓ | ✓ | ✓ |
| [TargetToggle](#targettoggle) | ✓ | ✓ | ✓ | ✓ |
| [TargetUnit](#targetunit) | ✓ | ✓ | ✓ | ✓ |

### AssistUnit

**Versions:** all flavors `[RETM]`

```lua
AssistUnit(name, exactMatch)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `` |
| `exactMatch` | `bool` | default `False` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### AttackTarget

**Versions:** all flavors `[RETM]`

```lua
AttackTarget()
```

### ClearFocus

**Versions:** all flavors `[RETM]`

```lua
ClearFocus()
```

### ClearTarget

**Versions:** all flavors `[RETM]`

```lua
willMakeChange = ClearTarget()
```

| Return | Type | Notes |
|---|---|---|
| `willMakeChange` | `bool` |  |

### FocusUnit

**Versions:** all flavors `[RETM]`

```lua
FocusUnit(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### IsTargetLoose

**Versions:** all flavors `[RETM]`

```lua
isTargetLoose = IsTargetLoose()
```

| Return | Type | Notes |
|---|---|---|
| `isTargetLoose` | `bool` |  |

### TargetDirectionEnemy

**Versions:** all flavors `[RETM]`

```lua
TargetDirectionEnemy(facing, coneAngle?)
```

| Argument | Type | Notes |
|---|---|---|
| `facing` | `number` |  |
| `coneAngle` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetDirectionFinished

**Versions:** all flavors `[RETM]`

```lua
TargetDirectionFinished()
```

### TargetDirectionFriend

**Versions:** all flavors `[RETM]`

```lua
TargetDirectionFriend(facing, coneAngle?)
```

| Argument | Type | Notes |
|---|---|---|
| `facing` | `number` |  |
| `coneAngle` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetLastEnemy

**Versions:** all flavors `[RETM]`

```lua
TargetLastEnemy()
```

### TargetLastFriend

**Versions:** all flavors `[RETM]`

```lua
TargetLastFriend()
```

### TargetLastTarget

**Versions:** all flavors `[RETM]`

```lua
TargetLastTarget()
```

### TargetNearest

**Versions:** all flavors `[RETM]`

```lua
TargetNearest(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetNearestEnemy

**Versions:** all flavors `[RETM]`

```lua
TargetNearestEnemy(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetNearestEnemyPlayer

**Versions:** all flavors `[RETM]`

```lua
TargetNearestEnemyPlayer(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetNearestFriend

**Versions:** all flavors `[RETM]`

```lua
TargetNearestFriend(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetNearestFriendPlayer

**Versions:** all flavors `[RETM]`

```lua
TargetNearestFriendPlayer(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetNearestPartyMember

**Versions:** all flavors `[RETM]`

```lua
TargetNearestPartyMember(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetNearestRaidMember

**Versions:** all flavors `[RETM]`

```lua
TargetNearestRaidMember(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetPriorityHighlightEnd

**Versions:** all flavors `[RETM]`

```lua
TargetPriorityHighlightEnd()
```

### TargetPriorityHighlightStart

**Versions:** all flavors `[RETM]`

```lua
TargetPriorityHighlightStart(useStartDelay)
```

| Argument | Type | Notes |
|---|---|---|
| `useStartDelay` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetToggle

**Versions:** all flavors `[RETM]`

```lua
TargetToggle()
```

Flags: `HasRestrictions`

### TargetUnit

**Versions:** all flavors `[RETM]`

```lua
TargetUnit(name, exactMatch)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `` |
| `exactMatch` | `bool` | default `False` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`
