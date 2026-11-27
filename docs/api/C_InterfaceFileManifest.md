# C_InterfaceFileManifest

- **Present in:** all flavors
- **Namespace:** `C_InterfaceFileManifest` (functions are called as `C_InterfaceFileManifest.Name(...)`)
- **Blizzard system name(s):** InterfaceFileManifest
- **Source file(s):** `InterfaceFileManifestDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetInterfaceArtFiles](#c_interfacefilemanifestgetinterfaceartfiles) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_InterfaceFileManifest.GetInterfaceArtFiles

**Versions:** all flavors `[FRETM]`

```lua
images = C_InterfaceFileManifest.GetInterfaceArtFiles()
```

| Return | Type | Notes |
|---|---|---|
| `images` | `string[]` |  |

Flags: `MayReturnNothing`
