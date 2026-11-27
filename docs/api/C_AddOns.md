# C_AddOns

- **Present in:** all flavors
- **Namespace:** `C_AddOns` (functions are called as `C_AddOns.Name(...)`)
- **Blizzard system name(s):** AddOns
- **Source file(s):** `AddOnsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [DisableAddOn](#c_addonsdisableaddon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DisableAllAddOns](#c_addonsdisablealladdons) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesAddOnExist](#c_addonsdoesaddonexist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesAddOnHaveLoadError](#c_addonsdoesaddonhaveloaderror) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EnableAddOn](#c_addonsenableaddon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EnableAllAddOns](#c_addonsenablealladdons) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnDependencies](#c_addonsgetaddondependencies) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnEnableState](#c_addonsgetaddonenablestate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnInfo](#c_addonsgetaddoninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnInterfaceVersion](#c_addonsgetaddoninterfaceversion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnLocalTable](#c_addonsgetaddonlocaltable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnMetadata](#c_addonsgetaddonmetadata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnName](#c_addonsgetaddonname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnNotes](#c_addonsgetaddonnotes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnOptionalDependencies](#c_addonsgetaddonoptionaldependencies) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnSecurity](#c_addonsgetaddonsecurity) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnTitle](#c_addonsgetaddontitle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumAddOns](#c_addonsgetnumaddons) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScriptsDisallowedForBeta](#c_addonsgetscriptsdisallowedforbeta) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAddOnDefaultEnabled](#c_addonsisaddondefaultenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAddOnLoadOnDemand](#c_addonsisaddonloadondemand) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAddOnLoadable](#c_addonsisaddonloadable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAddOnLoaded](#c_addonsisaddonloaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAddonVersionCheckEnabled](#c_addonsisaddonversioncheckenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LoadAddOn](#c_addonsloadaddon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetAddOns](#c_addonsresetaddons) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetDisabledAddOns](#c_addonsresetdisabledaddons) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SaveAddOns](#c_addonssaveaddons) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAddonVersionCheck](#c_addonssetaddonversioncheck) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_AddOns.DisableAddOn

**Versions:** all flavors `[FRETM]`

```lua
C_AddOns.DisableAddOn(name, character)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |
| `character` | `cstring` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.DisableAllAddOns

**Versions:** all flavors `[FRETM]`

```lua
C_AddOns.DisableAllAddOns(character?)
```

| Argument | Type | Notes |
|---|---|---|
| `character` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.DoesAddOnExist

**Versions:** all flavors `[FRETM]`

```lua
exists = C_AddOns.DoesAddOnExist(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `exists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.DoesAddOnHaveLoadError

**Versions:** all flavors `[FRETM]`

```lua
hadError = C_AddOns.DoesAddOnHaveLoadError(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `hadError` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.EnableAddOn

**Versions:** all flavors `[FRETM]`

```lua
C_AddOns.EnableAddOn(name, character)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |
| `character` | `cstring` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.EnableAllAddOns

**Versions:** all flavors `[FRETM]`

```lua
C_AddOns.EnableAllAddOns(character?)
```

| Argument | Type | Notes |
|---|---|---|
| `character` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnDependencies

**Versions:** all flavors `[FRETM]`

```lua
deps = C_AddOns.GetAddOnDependencies(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `deps` | `cstring` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnEnableState

**Versions:** all flavors `[FRETM]`

```lua
state = C_AddOns.GetAddOnEnableState(name, character)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |
| `character` | `cstring` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `state` | [`AddOnEnableState`](AddOnConstants.md#addonenablestate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnInfo

**Versions:** all flavors `[FRETM]`

```lua
name, title, notes, loadable, reason, security = C_AddOns.GetAddOnInfo(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `title` | `cstring` |  |
| `notes` | `cstring` |  |
| `loadable` | `bool` |  |
| `reason` | `cstring` |  |
| `security` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnInterfaceVersion

**Versions:** all flavors `[FRETM]`

```lua
interfaceVersion = C_AddOns.GetAddOnInterfaceVersion(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `interfaceVersion` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnLocalTable

**Versions:** all flavors `[FRETM]`

```lua
table = C_AddOns.GetAddOnLocalTable(name)
```

> Returns the addon table (passed as the second argument of ... to files) for any addon that opts in through setting AllowAddOnTableAccess: 1 in the toc file. Insecure code cannot query addon tables from Blizzard addons.

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `table` | `LuaValueVariant` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnMetadata

**Versions:** all flavors `[FRETM]`

```lua
value = C_AddOns.GetAddOnMetadata(name, variable)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |
| `variable` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `value` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnName

**Versions:** all flavors `[FRETM]`

```lua
name = C_AddOns.GetAddOnName(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnNotes

**Versions:** all flavors `[FRETM]`

```lua
notes = C_AddOns.GetAddOnNotes(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `notes` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnOptionalDependencies

**Versions:** all flavors `[FRETM]`

```lua
deps = C_AddOns.GetAddOnOptionalDependencies(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `deps` | `cstring` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnSecurity

**Versions:** all flavors `[FRETM]`

```lua
security = C_AddOns.GetAddOnSecurity(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `security` | [`AddOnSecurityStatus`](AddOnConstants.md#addonsecuritystatus) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnTitle

**Versions:** all flavors `[FRETM]`

```lua
title = C_AddOns.GetAddOnTitle(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `title` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetNumAddOns

**Versions:** all flavors `[FRETM]`

```lua
numAddOns = C_AddOns.GetNumAddOns()
```

| Return | Type | Notes |
|---|---|---|
| `numAddOns` | `number` |  |

### C_AddOns.GetScriptsDisallowedForBeta

**Versions:** all flavors `[FRETM]`

```lua
disallowed = C_AddOns.GetScriptsDisallowedForBeta()
```

| Return | Type | Notes |
|---|---|---|
| `disallowed` | `bool` |  |

### C_AddOns.IsAddOnDefaultEnabled

**Versions:** all flavors `[FRETM]`

```lua
defaultEnabled = C_AddOns.IsAddOnDefaultEnabled(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `defaultEnabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.IsAddOnLoadOnDemand

**Versions:** all flavors `[FRETM]`

```lua
loadOnDemand = C_AddOns.IsAddOnLoadOnDemand(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `loadOnDemand` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.IsAddOnLoadable

**Versions:** all flavors `[FRETM]`

```lua
loadable, reason = C_AddOns.IsAddOnLoadable(name, character, demandLoaded)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |
| `character` | `cstring` | default `0` |
| `demandLoaded` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `loadable` | `bool` |  |
| `reason` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.IsAddOnLoaded

**Versions:** all flavors `[FRETM]`

```lua
loadedOrLoading, loaded = C_AddOns.IsAddOnLoaded(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `loadedOrLoading` | `bool` |  |
| `loaded` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.IsAddonVersionCheckEnabled

**Versions:** all flavors `[FRETM]`

```lua
isEnabled = C_AddOns.IsAddonVersionCheckEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_AddOns.LoadAddOn

**Versions:** all flavors `[FRETM]`

```lua
loaded, value = C_AddOns.LoadAddOn(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `loaded` | `bool?` |  |
| `value` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.ResetAddOns

**Versions:** all flavors `[FRETM]`

```lua
C_AddOns.ResetAddOns()
```

### C_AddOns.ResetDisabledAddOns

**Versions:** all flavors `[FRETM]`

```lua
C_AddOns.ResetDisabledAddOns()
```

### C_AddOns.SaveAddOns

**Versions:** all flavors `[FRETM]`

```lua
C_AddOns.SaveAddOns()
```

### C_AddOns.SetAddonVersionCheck

**Versions:** all flavors `[FRETM]`

```lua
C_AddOns.SetAddonVersionCheck(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ADDONS_UNLOADING](#addons_unloading) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ADDON_LOADED](#addon_loaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SAVED_VARIABLES_TOO_LARGE](#saved_variables_too_large) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ADDONS_UNLOADING

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `closingClient` | `bool` |  |

Flags: `SynchronousEvent`

### ADDON_LOADED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `addOnName` | `cstring` |  |
| `containsBindings` | `bool` |  |

Flags: `SynchronousEvent`

### SAVED_VARIABLES_TOO_LARGE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `addOnName` | `cstring` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### AddOnEnableState

Lua: `Enum.AddOnEnableState`

*Enumeration* · **Versions:** Retail, Era, TBC, MoP `[-RETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Some` | 1 |
| `All` | 2 |

### AddOnInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `title` | `cstring` |  |
| `notes` | `cstring` |  |
| `loadable` | `bool` |  |
| `reason` | `cstring` |  |
| `security` | `cstring` |  |

### AddOnLoadableInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `loadable` | `bool` |  |
| `reason` | `cstring` |  |

### AddOnSecurityStatus

Lua: `Enum.AddOnSecurityStatus`

*Enumeration* · **Versions:** Retail, Era, TBC, MoP `[-RETM]`

| Name | Value |
|---|---|
| `Secure` | 0 |
| `Insecure` | 1 |
| `Banned` | 2 |
| `NotAvailable` | 3 |
