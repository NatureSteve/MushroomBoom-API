# SimpleBrowserAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleBrowserAPI
- **Source file(s):** `SimpleBrowserAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearFocus](#objclearfocus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CopyExternalLink](#objcopyexternallink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeleteCookies](#objdeletecookies) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NavigateBack](#objnavigateback) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NavigateForward](#objnavigateforward) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NavigateHome](#objnavigatehome) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NavigateReload](#objnavigatereload) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NavigateStop](#objnavigatestop) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OpenExternalLink](#objopenexternallink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OpenTicket](#objopenticket) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFocus](#objsetfocus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetZoom](#objsetzoom) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ClearFocus

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearFocus()
```

### CopyExternalLink

**Versions:** all flavors `[FRETM]`

```lua
obj:CopyExternalLink()
```

### DeleteCookies

**Versions:** all flavors `[FRETM]`

```lua
obj:DeleteCookies()
```

### NavigateBack

**Versions:** all flavors `[FRETM]`

```lua
obj:NavigateBack()
```

### NavigateForward

**Versions:** all flavors `[FRETM]`

```lua
obj:NavigateForward()
```

### NavigateHome

**Versions:** all flavors `[FRETM]`

```lua
obj:NavigateHome(urlType)
```

| Argument | Type | Notes |
|---|---|---|
| `urlType` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### NavigateReload

**Versions:** all flavors `[FRETM]`

```lua
obj:NavigateReload()
```

### NavigateStop

**Versions:** all flavors `[FRETM]`

```lua
obj:NavigateStop()
```

### OpenExternalLink

**Versions:** all flavors `[FRETM]`

```lua
obj:OpenExternalLink()
```

### OpenTicket

**Versions:** all flavors `[FRETM]`

```lua
obj:OpenTicket(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFocus

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFocus()
```

### SetZoom

**Versions:** all flavors `[FRETM]`

```lua
obj:SetZoom(zoom)
```

| Argument | Type | Notes |
|---|---|---|
| `zoom` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
