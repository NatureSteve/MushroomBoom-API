# FrameScript

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** FrameScript
- **Source file(s):** `FrameScriptDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddSourceLocationExclude](#addsourcelocationexclude) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateFrameWithOptions](#createframewithoptions) | ✓ | ✓ | · | · | · |
| [CreateFromMixins](#createfrommixins) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateSecureDelegate](#createsecuredelegate) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [CreateWindow](#createwindow) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCallstackHeight](#getcallstackheight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentEventID](#getcurrenteventid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetErrorCallstackHeight](#geterrorcallstackheight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventTime](#geteventtime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetForbiddenObjectTable](#getforbiddenobjecttable) | ◦ | ◦ | · | · | · |
| [GetScriptBucketThrottleLimits](#getscriptbucketthrottlelimits) | ✓ | ✓ | · | · | · |
| [GetSourceLocation](#getsourcelocation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Mixin](#mixin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RegisterEventCallback](#registereventcallback) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RegisterUnitEventCallback](#registeruniteventcallback) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RunScript](#runscript) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetErrorCallstackHeight](#seterrorcallstackheight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTableSecurityOption](#settablesecurityoption) | · | · | ✓ | ✓ | ✓ |
| [UnregisterEventCallback](#unregistereventcallback) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnregisterUnitEventCallback](#unregisteruniteventcallback) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [canaccessallvalues](#canaccessallvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [canaccesssecrets](#canaccesssecrets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [canaccesstable](#canaccesstable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [canaccessvalue](#canaccessvalue) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [debugprofilestart](#debugprofilestart) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [debugprofilestop](#debugprofilestop) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [dropsecretaccess](#dropsecretaccess) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [dumpobject](#dumpobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [hasanysecretvalues](#hasanysecretvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [issecrettable](#issecrettable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [issecretvalue](#issecretvalue) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [mapvalues](#mapvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [scrub](#scrub) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [scrubsecretvalues](#scrubsecretvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [secretunwrap](#secretunwrap) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [secretwrap](#secretwrap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [securecallmethod](#securecallmethod) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [securecopy](#securecopy) | ✓ | ✓ | · | · | · |
| [settablesecurity](#settablesecurity) | ✓ | ✓ | · | · | · |

### AddSourceLocationExclude

**Versions:** all flavors `[FRETM]`

```lua
AddSourceLocationExclude(fileName)
```

| Argument | Type | Notes |
|---|---|---|
| `fileName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### CreateFrameWithOptions

**Versions:** Forever, Retail `[FR---]`

```lua
frame = CreateFrameWithOptions(options)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CreateFrameOptions`](#createframeoptions) |  |

| Return | Type | Notes |
|---|---|---|
| `frame` | `SimpleFrame` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### CreateFromMixins

**Versions:** all flavors `[FRETM]`

```lua
object = CreateFromMixins(mixins)
```

| Argument | Type | Notes |
|---|---|---|
| `mixins` | `LuaValueVariant` | stride 1 |

| Return | Type | Notes |
|---|---|---|
| `object` | `LuaValueVariant` |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### CreateSecureDelegate

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

**Signature in Forever, Retail:**

```lua
secureDelegateFunction = CreateSecureDelegate(luaFunction, options?)
```

> Creates a secure delegate closure for a Lua function. The delegate invokes the original function in a protected call context with secure execution taint, and supports passing and returning values directly.

| Argument | Type | Notes |
|---|---|---|
| `luaFunction` | `LuaValueReference` | The Lua function to invoke through the secure delegate. |
| `options` | [`SecureDelegateOptions?`](#securedelegateoptions) | Optional settings controlling secure delegate behavior. If omitted, default options are used. |

| Return | Type | Notes |
|---|---|---|
| `secureDelegateFunction` | `LuaValueReference` | A secure delegate function that calls through to the original Lua function. |

Flags: `SecureHooksAllowed=False`, `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
secureDelegateFunction = CreateSecureDelegate(luaFunction)
```

| Argument | Type | Notes |
|---|---|---|
| `luaFunction` | `LuaValueReference` |  |

| Return | Type | Notes |
|---|---|---|
| `secureDelegateFunction` | `LuaValueReference` |  |

Flags: `SecureHooksAllowed=False`, `HasRestrictions`

### CreateWindow

**Versions:** all flavors `[FRETM]`

```lua
window = CreateWindow(popupStyle, topMost)
```

| Argument | Type | Notes |
|---|---|---|
| `popupStyle` | `bool` | default `True` |
| `topMost` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `window` | `SimpleWindow?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetCallstackHeight

**Versions:** all flavors `[FRETM]`

```lua
height = GetCallstackHeight()
```

| Return | Type | Notes |
|---|---|---|
| `height` | `number` |  |

### GetCurrentEventID

**Versions:** all flavors `[FRETM]`

```lua
eventID = GetCurrentEventID()
```

| Return | Type | Notes |
|---|---|---|
| `eventID` | `number?` |  |

### GetErrorCallstackHeight

**Versions:** all flavors `[FRETM]`

```lua
height = GetErrorCallstackHeight()
```

| Return | Type | Notes |
|---|---|---|
| `height` | `number?` |  |

### GetEventTime

**Versions:** all flavors `[FRETM]`

```lua
totalElapsedTime, numExecutedHandlers, slowestHandlerName, slowestHandlerTime = GetEventTime(eventProfileIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `eventProfileIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `totalElapsedTime` | `number` |  |
| `numExecutedHandlers` | `number` |  |
| `slowestHandlerName` | `cstring` |  |
| `slowestHandlerTime` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### GetForbiddenObjectTable

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
forbiddenTable = GetForbiddenObjectTable(object)
```

| Argument | Type | Notes |
|---|---|---|
| `object` | `FrameScriptObject` |  |

| Return | Type | Notes |
|---|---|---|
| `forbiddenTable` | `FrameScriptObject` |  |

Flags: `Environment=SecureOnly`, `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### GetScriptBucketThrottleLimits

**Versions:** Forever, Retail `[FR---]`

```lua
limits = GetScriptBucketThrottleLimits()
```

| Return | Type | Notes |
|---|---|---|
| `limits` | [`ScriptBucketThrottleLimits`](#scriptbucketthrottlelimits) |  |

### GetSourceLocation

**Versions:** all flavors `[FRETM]`

```lua
location = GetSourceLocation()
```

| Return | Type | Notes |
|---|---|---|
| `location` | `string` |  |

Flags: `MayReturnNothing`

### Mixin

**Versions:** all flavors `[FRETM]`

```lua
outObject = Mixin(object, mixins)
```

| Argument | Type | Notes |
|---|---|---|
| `object` | `LuaValueVariant` |  |
| `mixins` | `LuaValueVariant` | stride 1 |

| Return | Type | Notes |
|---|---|---|
| `outObject` | `LuaValueVariant` |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### RegisterEventCallback

**Versions:** all flavors `[FRETM]`

```lua
RegisterEventCallback(eventName, callback)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `callback` | [`EventCallbackType`](#eventcallbacktype) |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### RegisterUnitEventCallback

**Versions:** all flavors `[FRETM]`

```lua
RegisterUnitEventCallback(eventName, callback, unit)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `callback` | [`EventCallbackType`](#eventcallbacktype) |  |
| `unit` | `UnitToken` |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### RunScript

**Versions:** all flavors `[FRETM]`

```lua
RunScript(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetErrorCallstackHeight

**Versions:** all flavors `[FRETM]`

```lua
SetErrorCallstackHeight(height?)
```

| Argument | Type | Notes |
|---|---|---|
| `height` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTableSecurityOption

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
SetTableSecurityOption(table, option)
```

| Argument | Type | Notes |
|---|---|---|
| `table` | `LuaValueVariant` |  |
| `option` | [`TableSecurityOption`](#tablesecurityoption) |  |

Flags: `SecureHooksAllowed=False`, `HasRestrictions`

### UnregisterEventCallback

**Versions:** all flavors `[FRETM]`

```lua
UnregisterEventCallback(eventName, callback)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `callback` | [`EventCallbackType`](#eventcallbacktype) |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### UnregisterUnitEventCallback

**Versions:** all flavors `[FRETM]`

```lua
UnregisterUnitEventCallback(eventName, callback, unit)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `callback` | [`EventCallbackType`](#eventcallbacktype) |  |
| `unit` | `UnitToken` |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### canaccessallvalues

**Versions:** all flavors `[FRETM]`

```lua
canAccessAllValues = canaccessallvalues(values)
```

> Returns true if the immediate calling function has appropriate permissions to access and operate on all supplied values.

| Argument | Type | Notes |
|---|---|---|
| `values` | `LuaValueReference` | stride 1 |

| Return | Type | Notes |
|---|---|---|
| `canAccessAllValues` | `bool` |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### canaccesssecrets

**Versions:** all flavors `[FRETM]`

```lua
canAccessSecrets = canaccesssecrets()
```

> Returns true if the immediate calling function has appropriate permissions to access or operate on secret values.

| Return | Type | Notes |
|---|---|---|
| `canAccessSecrets` | `bool` |  |

Flags: `SecureHooksAllowed=False`

### canaccesstable

**Versions:** all flavors `[FRETM]`

```lua
canAccessTable = canaccesstable(table)
```

> Returns true if the immediate calling function has appropriate permissions to index secret tables. This will return false if the caller cannot access the table value itself, or if access to the table contents is disallowed by taint.

| Argument | Type | Notes |
|---|---|---|
| `table` | `LuaValueReference` |  |

| Return | Type | Notes |
|---|---|---|
| `canAccessTable` | `bool` |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### canaccessvalue

**Versions:** all flavors `[FRETM]`

```lua
canAccessValue = canaccessvalue(value)
```

> Returns true if the immediate calling function has appropriate permissions to access and operate on a specific value.

| Argument | Type | Notes |
|---|---|---|
| `value` | `LuaValueReference` |  |

| Return | Type | Notes |
|---|---|---|
| `canAccessValue` | `bool` |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### debugprofilestart

**Versions:** all flavors `[FRETM]`

```lua
debugprofilestart()
```

> Starts a timer for profiling. The final time can be obtained by calling debugprofilestop.

### debugprofilestop

**Versions:** all flavors `[FRETM]`

```lua
elapsedMilliseconds = debugprofilestop()
```

> Returns the time in milliseconds since the last debugprofilestart call.

| Return | Type | Notes |
|---|---|---|
| `elapsedMilliseconds` | `number` |  |

### dropsecretaccess

**Versions:** all flavors `[FRETM]`

```lua
dropsecretaccess()
```

> Removes the ability for the immediate calling function to access secret values.

Flags: `SecureHooksAllowed=False`

### dumpobject

**Versions:** all flavors `[FRETM]`

```lua
result = dumpobject(value?)
```

> Invokes the '__dump' metamethod on any value (if present), returning its result.

| Argument | Type | Notes |
|---|---|---|
| `value` | `LuaValueReference?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `LuaValueReference?` |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### hasanysecretvalues

**Versions:** all flavors `[FRETM]`

```lua
isAnyValueSecret = hasanysecretvalues(values)
```

> Returns true if a supplied value is a secret value.

| Argument | Type | Notes |
|---|---|---|
| `values` | `LuaValueReference` | stride 1 |

| Return | Type | Notes |
|---|---|---|
| `isAnyValueSecret` | `bool` |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### issecrettable

**Versions:** all flavors `[FRETM]`

```lua
isSecretOrContentsSecret = issecrettable(table)
```

> Returns true if a supplied value is a secret table. This function will return true if the table value itself is secret, or if flags on the table are set such that accesses of the table would produce secrets.

| Argument | Type | Notes |
|---|---|---|
| `table` | `LuaValueReference` |  |

| Return | Type | Notes |
|---|---|---|
| `isSecretOrContentsSecret` | `bool` |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### issecretvalue

**Versions:** all flavors `[FRETM]`

```lua
isSecret = issecretvalue(value)
```

> Returns true if a supplied value is a secret value.

| Argument | Type | Notes |
|---|---|---|
| `value` | `LuaValueReference` |  |

| Return | Type | Notes |
|---|---|---|
| `isSecret` | `bool` |  |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### mapvalues

**Versions:** all flavors `[FRETM]`

```lua
mapped, ... = mapvalues(func, values)
```

> Applies a given function over all supplied values individually, replacing the value with the result of the call.

| Argument | Type | Notes |
|---|---|---|
| `func` | `LuaValueReference` |  |
| `values` | `LuaValueReference` | stride 1 |

| Return | Type | Notes |
|---|---|---|
| `mapped` | `LuaValueReference` | stride 1 |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### scrub

**Versions:** all flavors `[FRETM]`

```lua
scrubbed, ... = scrub(values)
```

> Returns a transformed list of values with inputs that are either secret or are not string, number, or boolean type replaced by nil values.

| Argument | Type | Notes |
|---|---|---|
| `values` | `LuaValueReference` | stride 1 |

| Return | Type | Notes |
|---|---|---|
| `scrubbed` | `LuaValueReference` | stride 1 |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### scrubsecretvalues

**Versions:** all flavors `[FRETM]`

```lua
scrubbed, ... = scrubsecretvalues(values)
```

> Returns a transformed list of values with inputs that are secret values replaced by nil values.

| Argument | Type | Notes |
|---|---|---|
| `values` | `LuaValueReference` | stride 1 |

| Return | Type | Notes |
|---|---|---|
| `scrubbed` | `LuaValueReference` | stride 1 |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### secretunwrap

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
unwrapped, ... = secretunwrap(values)
```

> Unwraps all supplied secrets, converting them back to regular values.

| Argument | Type | Notes |
|---|---|---|
| `values` | `LuaValueReference` | stride 1 |

| Return | Type | Notes |
|---|---|---|
| `unwrapped` | `LuaValueReference` | stride 1 |

Flags: `SecureHooksAllowed=False`, `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### secretwrap

**Versions:** all flavors `[FRETM]`

```lua
wrapped, ... = secretwrap(values)
```

> Converts all supplied values to secret values, preventing most operations on them from occurring on tainted code paths.

| Argument | Type | Notes |
|---|---|---|
| `values` | `LuaValueReference` | stride 1 |

| Return | Type | Notes |
|---|---|---|
| `wrapped` | `LuaValueReference` | stride 1 |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### securecallmethod

**Versions:** all flavors `[FRETM]`

```lua
results, ... = securecallmethod(object, method, arguments)
```

> Invokes a named method on an object with a secure call barrier that prevents errors or taint from function lookup and execution from propagating to the caller.

| Argument | Type | Notes |
|---|---|---|
| `object` | `LuaValueReference` | The table on which to look up the named method from. Lookup of the method uses raw access and ignores any associated metatable. |
| `method` | `cstring` | The name of a method to retrieve. |
| `arguments` | `LuaValueReference` | stride 1; Arguments to supply to the method. The initial 'object' parameter is always supplied as the first argument, followed by these values. |

| Return | Type | Notes |
|---|---|---|
| `results` | `LuaValueReference` | stride 1; Results from the executed function. If an error occurred, this result list will be empty. |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### securecopy

**Versions:** Forever, Retail `[FR---]`

```lua
copy = securecopy(value?, options?)
```

> Securely copies a Lua value. Tables are deep-copied with recursive and shared references preserved. Copied values receive the current execution taint.

| Argument | Type | Notes |
|---|---|---|
| `value` | `LuaValueReference?` | The Lua value to copy. |
| `options` | [`SecureCopyOptions?`](#securecopyoptions) | Optional settings controlling value copying behavior. If omitted, default secure copy options are used. |

| Return | Type | Notes |
|---|---|---|
| `copy` | `LuaValueReference` | The copied value. For tables, recursive and shared references within the copied graph are preserved. |

Flags: `SecureHooksAllowed=False`, `SecretArguments=AllowedWhenUntainted`

### settablesecurity

**Versions:** Forever, Retail `[FR---]`

```lua
settablesecurity(table, option)
```

| Argument | Type | Notes |
|---|---|---|
| `table` | `LuaValueVariant` |  |
| `option` | [`TableSecurityOption`](#tablesecurityoption) |  |

Flags: `SecureHooksAllowed=False`, `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### CreateFrameOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `frameType` | `cstring` |  |
| `name` | `cstring?` |  |
| `parent` | `SimpleFrame?` |  |
| `inherits` | `cstring[]?` |  |
| `id` | `number?` |  |
| `forbidden` | `bool` | default `False` |
| `hidden` | `bool` | default `False` |

### EventCallbackType

*CallbackType* · **Versions:** all flavors `[FRETM]`

```lua
function()
```

### ScriptBucketThrottleLimits

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `luaScriptBucketThrottleMaxMsPerSecondNormal` | `number` |  |
| `luaScriptBucketThrottleMaxMsPerSecondRestricted` | `number` |  |
| `luaScriptBucketThrottleMaxMsBurstNormal` | `number` |  |
| `luaScriptBucketThrottleMaxMsBurstRestricted` | `number` |  |

### SecureCopyOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `maxTraversalDepth` | `number` | default `100`; Maximum table nesting depth allowed during recursive copying. |
| `wrapUntrustedFunctions` | `bool` | default `True`; Wrap function values in secure closures that call through using the original function taint. |
| `permitScriptObjects` | `bool` | default `False`; If true, preserve references to script objects in the copied output. By default, script objects will raise an error. |

### SecureDelegateOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `wrapUntrustedFunctions` | `bool` | default `True`; Wrap function arguments in secure closures that call through using the original function taint. |

### TableSecurityOption

Lua: `Enum.TableSecurityOption`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DisallowTaintedAccess` | 0 |
| `DisallowSecretKeys` | 1 |
| `SecretWrapContents` | 2 |
