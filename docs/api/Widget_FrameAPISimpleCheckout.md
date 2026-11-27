# FrameAPISimpleCheckout

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPISimpleCheckout
- **Source file(s):** `FrameAPISimpleCheckoutDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CancelOpenCheckout](#objcancelopencheckout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearFocus](#objclearfocus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CloseCheckout](#objclosecheckout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CopyExternalLink](#objcopyexternallink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OpenCheckout](#objopencheckout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OpenExternalLink](#objopenexternallink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFocus](#objsetfocus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetZoom](#objsetzoom) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CancelOpenCheckout

**Versions:** all flavors `[FRETM]`

```lua
obj:CancelOpenCheckout()
```

Flags: `HasRestrictions`

### ClearFocus

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearFocus()
```

### CloseCheckout

**Versions:** all flavors `[FRETM]`

```lua
obj:CloseCheckout()
```

Flags: `HasRestrictions`

### CopyExternalLink

**Versions:** all flavors `[FRETM]`

```lua
obj:CopyExternalLink()
```

### OpenCheckout

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

```lua
obj:OpenExternalLink()
```

### SetFocus

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFocus()
```

### SetZoom

**Versions:** all flavors `[FRETM]`

```lua
obj:SetZoom(zoomLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomLevel` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`
