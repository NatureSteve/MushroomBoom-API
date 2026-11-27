# SimpleFrameScriptObjectAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleFrameScriptObjectAPI
- **Source file(s):** `SimpleFrameScriptObjectAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AddAccessRestrictions](#objaddaccessrestrictions) | ✓ | · | · | · |
| [AddForbiddenAspects](#objaddforbiddenaspects) | ✓ | · | · | · |
| [AddSecretAspect](#objaddsecretaspect) | ✓ | · | · | · |
| [CanBeAccessedInContext](#objcanbeaccessedincontext) | ✓ | · | · | · |
| [GetAccessRestrictions](#objgetaccessrestrictions) | ✓ | · | · | · |
| [GetForbiddenAspects](#objgetforbiddenaspects) | ✓ | · | · | · |
| [GetInheritableForbiddenAspects](#objgetinheritableforbiddenaspects) | ✓ | · | · | · |
| [GetName](#objgetname) | ✓ | ✓ | ✓ | ✓ |
| [GetObjectTable](#objgetobjecttable) | ✓ | · | · | · |
| [GetObjectType](#objgetobjecttype) | ✓ | ✓ | ✓ | ✓ |
| [HasAccessConstraints](#objhasaccessconstraints) | ✓ | · | · | · |
| [HasAnyAccessRestrictions](#objhasanyaccessrestrictions) | ✓ | · | · | · |
| [HasAnyForbiddenAspects](#objhasanyforbiddenaspects) | ✓ | · | · | · |
| [HasAnySecretAspect](#objhasanysecretaspect) | ✓ | ✓ | ✓ | ✓ |
| [HasSecretAspect](#objhassecretaspect) | ✓ | ✓ | ✓ | ✓ |
| [HasSecretValues](#objhassecretvalues) | ✓ | ✓ | ✓ | ✓ |
| [IsForbidden](#objisforbidden) | ✓ | ✓ | ✓ | ✓ |
| [IsObjectType](#objisobjecttype) | ✓ | ✓ | ✓ | ✓ |
| [IsPreventingSecretValues](#objispreventingsecretvalues) | ✓ | ✓ | ✓ | ✓ |
| [SetForbidden](#objsetforbidden) | ✓ | ✓ | ✓ | ✓ |
| [SetToDefaults](#objsettodefaults) | ✓ | ✓ | ✓ | ✓ |

### AddAccessRestrictions

**Versions:** Retail `[R---]`

```lua
obj:AddAccessRestrictions(restrictions)
```

> Adds access restrictions to a script object, preventing it from being used in API calls when enforced.

| Argument | Type | Notes |
|---|---|---|
| `restrictions` | [`ScriptObjectAccessRestriction`](SimpleFrameScriptObjectConstants.md#scriptobjectaccessrestriction) |  |

Flags: `HasRestrictions`, `SecretArguments=NotAllowed`

### AddForbiddenAspects

**Versions:** Retail `[R---]`

```lua
obj:AddForbiddenAspects(aspects)
```

> Adds forbidden aspects to a script object, restricting access to various functionalities such as script bindings.

| Argument | Type | Notes |
|---|---|---|
| `aspects` | [`ForbiddenAspect`](ForbiddenAspectConstants.md#forbiddenaspect) |  |

Flags: `HasRestrictions`, `SecretArguments=NotAllowed`

### AddSecretAspect

**Versions:** Retail `[R---]`

```lua
obj:AddSecretAspect(aspect)
```

| Argument | Type | Notes |
|---|---|---|
| `aspect` | [`SecretAspect`](SecretAspectConstants.md#secretaspect) | NeverSecret |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### CanBeAccessedInContext

**Versions:** Retail `[R---]`

```lua
canAccess = obj:CanBeAccessedInContext()
```

> Returns whether the current Lua execution context has permission to access this object.

| Return | Type | Notes |
|---|---|---|
| `canAccess` | `bool` | False if access is denied, such as when execution is tainted and the object is forbidden or enforcing access restrictions. |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecurity']`

### GetAccessRestrictions

**Versions:** Retail `[R---]`

```lua
restrictions = obj:GetAccessRestrictions()
```

> Returns the mask of all access restrictions applied to this object.

| Return | Type | Notes |
|---|---|---|
| `restrictions` | [`ScriptObjectAccessRestriction`](SimpleFrameScriptObjectConstants.md#scriptobjectaccessrestriction) |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecurity']`

### GetForbiddenAspects

**Versions:** Retail `[R---]`

```lua
aspects = obj:GetForbiddenAspects()
```

> Returns the mask of all forbidden aspects applied to this object.

| Return | Type | Notes |
|---|---|---|
| `aspects` | [`ForbiddenAspect`](ForbiddenAspectConstants.md#forbiddenaspect) |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecurity']`

### GetInheritableForbiddenAspects

**Versions:** Retail `[R---]`

```lua
aspects = obj:GetInheritableForbiddenAspects(path)
```

> Returns the mask of all forbidden aspects applied to this object that can propagate to others.

| Argument | Type | Notes |
|---|---|---|
| `path` | [`ScriptObjectPropagationPath`](SimpleFrameScriptObjectConstants.md#scriptobjectpropagationpath) |  |

| Return | Type | Notes |
|---|---|---|
| `aspects` | [`ForbiddenAspect`](ForbiddenAspectConstants.md#forbiddenaspect) |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecurity']`, `SecretArguments=NotAllowed`

### GetName

**Versions:** all flavors `[RETM]`

```lua
name = obj:GetName()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectName']`

### GetObjectTable

**Versions:** Retail `[R---]`

```lua
objectTable = obj:GetObjectTable()
```

| Return | Type | Notes |
|---|---|---|
| `objectTable` | `FrameScriptObject` |  |

### GetObjectType

**Versions:** all flavors `[RETM]`

```lua
objectType = obj:GetObjectType()
```

| Return | Type | Notes |
|---|---|---|
| `objectType` | `cstring` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectType']`

### HasAccessConstraints

**Versions:** Retail `[R---]`

```lua
hasAccessConstraints = obj:HasAccessConstraints()
```

> Returns whether this object has any access constraints that may limit access from some Lua execution contexts.

| Return | Type | Notes |
|---|---|---|
| `hasAccessConstraints` | `bool` | True if this object is forbidden or subject to conditional access restrictions. |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecurity']`

### HasAnyAccessRestrictions

**Versions:** Retail `[R---]`

```lua
hasAnyAccessRestriction = obj:HasAnyAccessRestrictions(restrictions?)
```

> Returns true if this object has any of the supplied access restrictions applied.

| Argument | Type | Notes |
|---|---|---|
| `restrictions` | [`ScriptObjectAccessRestriction?`](SimpleFrameScriptObjectConstants.md#scriptobjectaccessrestriction) |  |

| Return | Type | Notes |
|---|---|---|
| `hasAnyAccessRestriction` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecurity']`, `SecretArguments=AllowedWhenUntainted`

### HasAnyForbiddenAspects

**Versions:** Retail `[R---]`

```lua
hasAnyForbiddenAspect = obj:HasAnyForbiddenAspects(aspects?)
```

> Returns true if this object has any of the supplied forbidden aspects added.

| Argument | Type | Notes |
|---|---|---|
| `aspects` | [`ForbiddenAspect?`](ForbiddenAspectConstants.md#forbiddenaspect) |  |

| Return | Type | Notes |
|---|---|---|
| `hasAnyForbiddenAspect` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecurity']`, `SecretArguments=AllowedWhenUntainted`

### HasAnySecretAspect

**Versions:** all flavors `[RETM]`

```lua
hasSecretAspect = obj:HasAnySecretAspect()
```

| Return | Type | Notes |
|---|---|---|
| `hasSecretAspect` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecrets']`

### HasSecretAspect

**Versions:** all flavors `[RETM]`

```lua
hasSecretAspect = obj:HasSecretAspect(aspect)
```

| Argument | Type | Notes |
|---|---|---|
| `aspect` | [`SecretAspect`](SecretAspectConstants.md#secretaspect) |  |

| Return | Type | Notes |
|---|---|---|
| `hasSecretAspect` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecrets']`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### HasSecretValues

**Versions:** all flavors `[RETM]`

```lua
hasSecretValues = obj:HasSecretValues()
```

| Return | Type | Notes |
|---|---|---|
| `hasSecretValues` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecrets']`

### IsForbidden

**Versions:** all flavors `[RETM]`

```lua
isForbidden = obj:IsForbidden()
```

> Returns whether this object has been explicitly marked as forbidden.

| Return | Type | Notes |
|---|---|---|
| `isForbidden` | `bool` | True if this object has been explicitly marked as forbidden, regardless of the current Lua execution context. |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecurity']`

### IsObjectType

**Versions:** all flavors `[RETM]`

```lua
isType = obj:IsObjectType(objectType)
```

| Argument | Type | Notes |
|---|---|---|
| `objectType` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isType` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectType']`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### IsPreventingSecretValues

**Versions:** all flavors `[RETM]`

```lua
isPreventingSecretValues = obj:IsPreventingSecretValues()
```

| Return | Type | Notes |
|---|---|---|
| `isPreventingSecretValues` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectSecrets']`

### SetForbidden

**Versions:** all flavors `[RETM]`

```lua
obj:SetForbidden()
```

Flags: `HasRestrictions`

### SetToDefaults

**Versions:** all flavors `[RETM]`

```lua
obj:SetToDefaults()
```

> Reset all script accessible values to their default values. If possible, clears secret states.

Flags: `IsProtectedFunction`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.SetToDefaults'}, {'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.RemoveSecretAspects'}]`
