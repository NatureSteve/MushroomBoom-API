# FrameAPISimpleCheckout

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPISimpleCheckout
- **Source file(s):** `FrameAPISimpleCheckoutDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CancelOpenCheckout](#objcancelopencheckout) | ✓ | ✓ | ✓ | ✓ |
| [ClearFocus](#objclearfocus) | ✓ | ✓ | ✓ | ✓ |
| [CloseCheckout](#objclosecheckout) | ✓ | ✓ | ✓ | ✓ |
| [CopyExternalLink](#objcopyexternallink) | ✓ | ✓ | ✓ | ✓ |
| [OpenCheckout](#objopencheckout) | ✓ | ✓ | ✓ | ✓ |
| [OpenExternalLink](#objopenexternallink) | ✓ | ✓ | ✓ | ✓ |
| [SetFocus](#objsetfocus) | ✓ | ✓ | ✓ | ✓ |
| [SetZoom](#objsetzoom) | ✓ | ✓ | ✓ | ✓ |

### CancelOpenCheckout

**Versions:** all flavors `[RETM]`

```lua
obj:CancelOpenCheckout()
```

Flags: `HasRestrictions`

### ClearFocus

**Versions:** all flavors `[RETM]`

```lua
obj:ClearFocus()
```

### CloseCheckout

**Versions:** all flavors `[RETM]`

```lua
obj:CloseCheckout()
```

Flags: `HasRestrictions`

### CopyExternalLink

**Versions:** all flavors `[RETM]`

```lua
obj:CopyExternalLink()
```

### OpenCheckout

**Versions:** all flavors `[RETM]`

```lua
wasOpened = obj:OpenCheckout(checkoutID)
```

| Argument | Type | Notes |
|---|---|---|
| `checkoutID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `wasOpened` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### OpenExternalLink

**Versions:** all flavors `[RETM]`

```lua
obj:OpenExternalLink()
```

### SetFocus

**Versions:** all flavors `[RETM]`

```lua
obj:SetFocus()
```

### SetZoom

**Versions:** all flavors `[RETM]`

```lua
obj:SetZoom(zoomLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomLevel` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`
