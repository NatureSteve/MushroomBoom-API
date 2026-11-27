# SimpleObjectAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleObjectAPI
- **Source file(s):** `SimpleObjectAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearParentKey](#objclearparentkey) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDebugName](#objgetdebugname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetParent](#objgetparent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetParentKey](#objgetparentkey) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetParentKey](#objsetparentkey) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ClearParentKey

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearParentKey()
```

### GetDebugName

**Versions:** all flavors `[FRETM]`

```lua
debugName = obj:GetDebugName(preferParentKey)
```

| Argument | Type | Notes |
|---|---|---|
| `preferParentKey` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `debugName` | `string` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetParent

**Versions:** all flavors `[FRETM]`

```lua
parent = obj:GetParent()
```

| Return | Type | Notes |
|---|---|---|
| `parent` | `CScriptObject` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Hierarchy']`

### GetParentKey

**Versions:** all flavors `[FRETM]`

```lua
parentKey = obj:GetParentKey()
```

| Return | Type | Notes |
|---|---|---|
| `parentKey` | `cstring` |  |

### SetParentKey

**Versions:** all flavors `[FRETM]`

```lua
obj:SetParentKey(parentKey, clearOtherKeys)
```

| Argument | Type | Notes |
|---|---|---|
| `parentKey` | `cstring` |  |
| `clearOtherKeys` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`
