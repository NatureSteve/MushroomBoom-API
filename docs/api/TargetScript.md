# TargetScript

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** TargetScript
- **Source file(s):** `TargetScriptDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AssistUnit](#assistunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AttackTarget](#attacktarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearFocus](#clearfocus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearTarget](#cleartarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FocusUnit](#focusunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsTargetLoose](#istargetloose) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPreferredGamepadInteractTarget](#setpreferredgamepadinteracttarget) | ✓ | ✓ | · | · | · |
| [TargetDirectionEnemy](#targetdirectionenemy) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetDirectionFinished](#targetdirectionfinished) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetDirectionFriend](#targetdirectionfriend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetLastEnemy](#targetlastenemy) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetLastFriend](#targetlastfriend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetLastTarget](#targetlasttarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetNearest](#targetnearest) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetNearestEnemy](#targetnearestenemy) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetNearestEnemyPlayer](#targetnearestenemyplayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetNearestFriend](#targetnearestfriend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetNearestFriendPlayer](#targetnearestfriendplayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetNearestPartyMember](#targetnearestpartymember) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetNearestRaidMember](#targetnearestraidmember) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetPriorityHighlightEnd](#targetpriorityhighlightend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetPriorityHighlightStart](#targetpriorityhighlightstart) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetToggle](#targettoggle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetUnit](#targetunit) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AssistUnit

**Versions:** all flavors `[FRETM]`

```lua
AssistUnit(name, exactMatch)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `` |
| `exactMatch` | `bool` | default `False` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### AttackTarget

**Versions:** all flavors `[FRETM]`

```lua
AttackTarget()
```

### ClearFocus

**Versions:** all flavors `[FRETM]`

```lua
ClearFocus()
```

### ClearTarget

**Versions:** all flavors `[FRETM]`

```lua
willMakeChange = ClearTarget()
```

| Return | Type | Notes |
|---|---|---|
| `willMakeChange` | `bool` |  |

### FocusUnit

**Versions:** all flavors `[FRETM]`

```lua
FocusUnit(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### IsTargetLoose

**Versions:** all flavors `[FRETM]`

```lua
isTargetLoose = IsTargetLoose()
```

| Return | Type | Notes |
|---|---|---|
| `isTargetLoose` | `bool` |  |

### SetPreferredGamepadInteractTarget

**Versions:** Forever, Retail `[FR---]`

```lua
SetPreferredGamepadInteractTarget(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### TargetDirectionEnemy

**Versions:** all flavors `[FRETM]`

```lua
TargetDirectionEnemy(facing, coneAngle?)
```

| Argument | Type | Notes |
|---|---|---|
| `facing` | `number` |  |
| `coneAngle` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetDirectionFinished

**Versions:** all flavors `[FRETM]`

```lua
TargetDirectionFinished()
```

### TargetDirectionFriend

**Versions:** all flavors `[FRETM]`

```lua
TargetDirectionFriend(facing, coneAngle?)
```

| Argument | Type | Notes |
|---|---|---|
| `facing` | `number` |  |
| `coneAngle` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetLastEnemy

**Versions:** all flavors `[FRETM]`

```lua
TargetLastEnemy()
```

### TargetLastFriend

**Versions:** all flavors `[FRETM]`

```lua
TargetLastFriend()
```

### TargetLastTarget

**Versions:** all flavors `[FRETM]`

```lua
TargetLastTarget()
```

### TargetNearest

**Versions:** all flavors `[FRETM]`

```lua
TargetNearest(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetNearestEnemy

**Versions:** all flavors `[FRETM]`

```lua
TargetNearestEnemy(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetNearestEnemyPlayer

**Versions:** all flavors `[FRETM]`

```lua
TargetNearestEnemyPlayer(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetNearestFriend

**Versions:** all flavors `[FRETM]`

```lua
TargetNearestFriend(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetNearestFriendPlayer

**Versions:** all flavors `[FRETM]`

```lua
TargetNearestFriendPlayer(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetNearestPartyMember

**Versions:** all flavors `[FRETM]`

```lua
TargetNearestPartyMember(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetNearestRaidMember

**Versions:** all flavors `[FRETM]`

```lua
TargetNearestRaidMember(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetPriorityHighlightEnd

**Versions:** all flavors `[FRETM]`

```lua
TargetPriorityHighlightEnd()
```

### TargetPriorityHighlightStart

**Versions:** all flavors `[FRETM]`

```lua
TargetPriorityHighlightStart(useStartDelay)
```

| Argument | Type | Notes |
|---|---|---|
| `useStartDelay` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TargetToggle

**Versions:** all flavors `[FRETM]`

```lua
TargetToggle()
```

Flags: `HasRestrictions`

### TargetUnit

**Versions:** all flavors `[FRETM]`

```lua
TargetUnit(name, exactMatch)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `` |
| `exactMatch` | `bool` | default `False` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`
