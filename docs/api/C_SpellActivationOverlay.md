# C_SpellActivationOverlay

- **Present in:** all flavors
- **Namespace:** `C_SpellActivationOverlay` (functions are called as `C_SpellActivationOverlay.Name(...)`)
- **Blizzard system name(s):** SpellActivationOverlay
- **Source file(s):** `SpellActivationOverlayDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [IsSpellOverlayed](#c_spellactivationoverlayisspelloverlayed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_SpellActivationOverlay.IsSpellOverlayed

**Versions:** all flavors `[FRETM]`

```lua
isSpellOverlayed = C_SpellActivationOverlay.IsSpellOverlayed(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isSpellOverlayed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SPELL_ACTIVATION_OVERLAY_GLOW_HIDE](#spell_activation_overlay_glow_hide) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_ACTIVATION_OVERLAY_GLOW_SHOW](#spell_activation_overlay_glow_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_ACTIVATION_OVERLAY_HIDE](#spell_activation_overlay_hide) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPELL_ACTIVATION_OVERLAY_SHOW](#spell_activation_overlay_show) | ✓ | ✓ | ✓ | ✓ | ✓ |

### SPELL_ACTIVATION_OVERLAY_GLOW_HIDE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SynchronousEvent`

### SPELL_ACTIVATION_OVERLAY_GLOW_SHOW

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SynchronousEvent`

### SPELL_ACTIVATION_OVERLAY_HIDE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number?` |  |

Flags: `SynchronousEvent`

### SPELL_ACTIVATION_OVERLAY_SHOW

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `overlayFileDataID` | `number` |  |
| `locationType` | [`ScreenLocationType`](ScreenLocationConstants.md#screenlocationtype) |  |
| `scale` | `number` |  |
| `r` | `number` |  |
| `g` | `number` |  |
| `b` | `number` |  |

Flags: `SynchronousEvent`
