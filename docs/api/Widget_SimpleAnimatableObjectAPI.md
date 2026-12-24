# SimpleAnimatableObjectAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleAnimatableObjectAPI
- **Source file(s):** `SimpleAnimatableObjectAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CreateAnimationGroup](#objcreateanimationgroup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAnimationGroups](#objgetanimationgroups) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StopAnimating](#objstopanimating) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CreateAnimationGroup

**Versions:** all flavors `[FRETM]`

```lua
group = obj:CreateAnimationGroup(name?, templateName?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |
| `templateName` | `cstring?` |  |

| Return | Type | Notes |
|---|---|---|
| `group` | `SimpleAnimGroup` |  |

Flags: `SecretArguments=NotAllowed`

### GetAnimationGroups

**Versions:** all flavors `[FRETM]`

```lua
groups, ... = obj:GetAnimationGroups()
```

| Return | Type | Notes |
|---|---|---|
| `groups` | `SimpleAnimGroup` | stride 1 |

### StopAnimating

**Versions:** all flavors `[FRETM]`

```lua
obj:StopAnimating()
```
