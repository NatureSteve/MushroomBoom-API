# SimpleAnimAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleAnimAPI
- **Source file(s):** `SimpleAnimAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetDuration](#objgetduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetElapsed](#objgetelapsed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEndDelay](#objgetenddelay) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOrder](#objgetorder) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetProgress](#objgetprogress) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRegionParent](#objgetregionparent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScript](#objgetscript) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSmoothProgress](#objgetsmoothprogress) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSmoothing](#objgetsmoothing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStartDelay](#objgetstartdelay) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTarget](#objgettarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasScript](#objhasscript) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HookScript](#objhookscript) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDelaying](#objisdelaying) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDone](#objisdone) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPaused](#objispaused) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPlaying](#objisplaying) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsStopped](#objisstopped) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Pause](#objpause) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Play](#objplay) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Restart](#objrestart) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetChildKey](#objsetchildkey) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDuration](#objsetduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetEndDelay](#objsetenddelay) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOrder](#objsetorder) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetParent](#objsetparent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPlaying](#objsetplaying) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetScript](#objsetscript) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSmoothProgress](#objsetsmoothprogress) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSmoothing](#objsetsmoothing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetStartDelay](#objsetstartdelay) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTarget](#objsettarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTargetKey](#objsettargetkey) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTargetName](#objsettargetname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTargetParent](#objsettargetparent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Stop](#objstop) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetDuration

**Versions:** all flavors `[FRETM]`

```lua
durationSec = obj:GetDuration()
```

| Return | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |

### GetElapsed

**Versions:** all flavors `[FRETM]`

```lua
elapsedSec = obj:GetElapsed()
```

| Return | Type | Notes |
|---|---|---|
| `elapsedSec` | `number` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### GetEndDelay

**Versions:** all flavors `[FRETM]`

```lua
delaySec = obj:GetEndDelay()
```

| Return | Type | Notes |
|---|---|---|
| `delaySec` | `number` |  |

### GetOrder

**Versions:** all flavors `[FRETM]`

```lua
order = obj:GetOrder()
```

| Return | Type | Notes |
|---|---|---|
| `order` | `number` |  |

### GetProgress

**Versions:** all flavors `[FRETM]`

```lua
progress = obj:GetProgress()
```

| Return | Type | Notes |
|---|---|---|
| `progress` | `number` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### GetRegionParent

**Versions:** all flavors `[FRETM]`

```lua
region = obj:GetRegionParent()
```

| Return | Type | Notes |
|---|---|---|
| `region` | `CScriptObject` |  |

### GetScript

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
script = obj:GetScript(scriptTypeName, bindingType)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `bindingType` | [`ScriptBindingType`](SimpleFrameScriptObjectConstants.md#scriptbindingtype) | default `Extrinsic` |

| Return | Type | Notes |
|---|---|---|
| `script` | `LuaFunctionReference` |  |

Flags: `RequiresSupportedScript`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptBindings'}]`

**Signature in Era, TBC, MoP:**

```lua
script = obj:GetScript(scriptTypeName, bindingType?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `cstring` |  |
| `bindingType` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `script` | `luaFunction` |  |

### GetSmoothProgress

**Versions:** all flavors `[FRETM]`

```lua
progress = obj:GetSmoothProgress()
```

| Return | Type | Notes |
|---|---|---|
| `progress` | `number` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### GetSmoothing

**Versions:** all flavors `[FRETM]`

```lua
weights = obj:GetSmoothing()
```

| Return | Type | Notes |
|---|---|---|
| `weights` | `SmoothingType` |  |

### GetStartDelay

**Versions:** all flavors `[FRETM]`

```lua
delaySec = obj:GetStartDelay()
```

| Return | Type | Notes |
|---|---|---|
| `delaySec` | `number` |  |

### GetTarget

**Versions:** all flavors `[FRETM]`

```lua
target = obj:GetTarget()
```

| Return | Type | Notes |
|---|---|---|
| `target` | `CScriptObject` |  |

### HasScript

**Versions:** all flavors `[FRETM]`

```lua
hasScript = obj:HasScript(scriptName)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `hasScript` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectType']`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### HookScript

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
success = obj:HookScript(scriptTypeName, script, bindingType)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `script` | `LuaFunctionReference` |  |
| `bindingType` | [`ScriptBindingType`](SimpleFrameScriptObjectConstants.md#scriptbindingtype) | default `Extrinsic` |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresAssignableScript`, `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptBindings'}]`

**Signature in Era, TBC, MoP:**

```lua
obj:HookScript(scriptTypeName, script, bindingType?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `cstring` |  |
| `script` | `luaFunction` |  |
| `bindingType` | `number?` |  |

### IsDelaying

**Versions:** all flavors `[FRETM]`

```lua
isDelaying = obj:IsDelaying()
```

| Return | Type | Notes |
|---|---|---|
| `isDelaying` | `bool` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### IsDone

**Versions:** all flavors `[FRETM]`

```lua
isDone = obj:IsDone()
```

| Return | Type | Notes |
|---|---|---|
| `isDone` | `bool` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### IsPaused

**Versions:** all flavors `[FRETM]`

```lua
isPaused = obj:IsPaused()
```

| Return | Type | Notes |
|---|---|---|
| `isPaused` | `bool` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### IsPlaying

**Versions:** all flavors `[FRETM]`

```lua
isPlaying = obj:IsPlaying()
```

| Return | Type | Notes |
|---|---|---|
| `isPlaying` | `bool` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### IsStopped

**Versions:** all flavors `[FRETM]`

```lua
isStopped = obj:IsStopped()
```

| Return | Type | Notes |
|---|---|---|
| `isStopped` | `bool` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### Pause

**Versions:** all flavors `[FRETM]`

```lua
obj:Pause()
```

### Play

**Versions:** all flavors `[FRETM]`

```lua
obj:Play()
```

### Restart

**Versions:** all flavors `[FRETM]`

```lua
obj:Restart()
```

### SetChildKey

**Versions:** all flavors `[FRETM]`

```lua
success = obj:SetChildKey(childKey)
```

| Argument | Type | Notes |
|---|---|---|
| `childKey` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ChangeAnimationTarget'}]`

### SetDuration

**Versions:** all flavors `[FRETM]`

```lua
obj:SetDuration(durationSec, recomputeGroupDuration)
```

| Argument | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |
| `recomputeGroupDuration` | `bool` | default `True` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetEndDelay

**Versions:** all flavors `[FRETM]`

```lua
obj:SetEndDelay(delaySec, recomputeGroupDuration)
```

| Argument | Type | Notes |
|---|---|---|
| `delaySec` | `number` |  |
| `recomputeGroupDuration` | `bool` | default `True` |

Flags: `SecretArguments=NotAllowed`

### SetOrder

**Versions:** all flavors `[FRETM]`

```lua
obj:SetOrder(newOrder)
```

| Argument | Type | Notes |
|---|---|---|
| `newOrder` | `number` |  |

Flags: `SecretArguments=NotAllowed`

### SetParent

**Versions:** all flavors `[FRETM]`

```lua
obj:SetParent(parent, order?)
```

| Argument | Type | Notes |
|---|---|---|
| `parent` | `SimpleAnimGroup` |  |
| `order` | `number?` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'parent', 'Aspect': 'Enum.ForbiddenAspect.AddAnimations'}]`

### SetPlaying

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPlaying(play)
```

| Argument | Type | Notes |
|---|---|---|
| `play` | `bool` |  |

Flags: `SecretArguments=NotAllowed`

### SetScript

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
obj:SetScript(scriptTypeName, script?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `script` | `LuaFunctionReference?` |  |

Flags: `RequiresAssignableScript`, `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptBindings'}]`

**Signature in Era, TBC, MoP:**

```lua
obj:SetScript(scriptTypeName, script?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `cstring` |  |
| `script` | `luaFunction?` |  |

### SetSmoothProgress

**Versions:** all flavors `[FRETM]`

```lua
obj:SetSmoothProgress(durationSec)
```

| Argument | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |

Flags: `SecretArguments=NotAllowed`

### SetSmoothing

**Versions:** all flavors `[FRETM]`

```lua
obj:SetSmoothing(weights)
```

| Argument | Type | Notes |
|---|---|---|
| `weights` | `SmoothingType` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetStartDelay

**Versions:** all flavors `[FRETM]`

```lua
obj:SetStartDelay(delaySec, recomputeGroupDuration)
```

| Argument | Type | Notes |
|---|---|---|
| `delaySec` | `number` |  |
| `recomputeGroupDuration` | `bool` | default `True` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTarget

**Versions:** all flavors `[FRETM]`

```lua
success = obj:SetTarget(target)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `CScriptObject` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ChangeAnimationTarget'}]`

### SetTargetKey

**Versions:** all flavors `[FRETM]`

```lua
success = obj:SetTargetKey(key)
```

| Argument | Type | Notes |
|---|---|---|
| `key` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ChangeAnimationTarget'}]`

### SetTargetName

**Versions:** all flavors `[FRETM]`

```lua
success = obj:SetTargetName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ChangeAnimationTarget'}]`

### SetTargetParent

**Versions:** all flavors `[FRETM]`

```lua
success = obj:SetTargetParent()
```

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ChangeAnimationTarget'}]`

### Stop

**Versions:** all flavors `[FRETM]`

```lua
obj:Stop()
```
