# C_UIFileAsset

- **Present in:** all flavors
- **Namespace:** `C_UIFileAsset` (functions are called as `C_UIFileAsset.Name(...)`)
- **Blizzard system name(s):** UIFileAssetAPI
- **Source file(s):** `UIFileAssetAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetFileID](#c_uifileassetgetfileid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsKnownFile](#c_uifileassetisknownfile) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsLooseFile](#c_uifileassetisloosefile) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_UIFileAsset.GetFileID

**Versions:** all flavors `[FRETM]`

```lua
assetFileID = C_UIFileAsset.GetFileID(asset)
```

> Returns the numeric file ID associated with a file asset.

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

| Return | Type | Notes |
|---|---|---|
| `assetFileID` | `fileID?` | The file ID corresponding to the given asset. If the asset is already a file ID, it is returned unchanged; otherwise returns nil if the file path is not known to the client. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIFileAsset.IsKnownFile

**Versions:** all flavors `[FRETM]`

```lua
isValid = C_UIFileAsset.IsKnownFile(asset)
```

> Determines whether a file asset is known to the client, either as a shipped asset or a locally existing loose file.

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` | True if the asset is shipped with the client or refers to a known loose file. Existence or openability of loose files is not verified. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIFileAsset.IsLooseFile

**Versions:** all flavors `[FRETM]`

```lua
isLooseFile = C_UIFileAsset.IsLooseFile(asset)
```

> Determines whether a file asset refers to a known loose (local) file.

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

| Return | Type | Notes |
|---|---|---|
| `isLooseFile` | `bool` | True if the asset refers to a loose file known to the client. |

Flags: `SecretArguments=AllowedWhenUntainted`
