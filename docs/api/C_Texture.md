# C_Texture

- **Present in:** all flavors
- **Namespace:** `C_Texture` (functions are called as `C_Texture.Name(...)`)
- **Blizzard system name(s):** TextureUtils
- **Source file(s):** `TextureUtilsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearTitleIconTexture](#c_texturecleartitleicontexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAtlasElementID](#c_texturegetatlaselementid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAtlasElements](#c_texturegetatlaselements) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAtlasExists](#c_texturegetatlasexists) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAtlasID](#c_texturegetatlasid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAtlasInfo](#c_texturegetatlasinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBestTitleIconVersion](#c_texturegetbesttitleiconversion) | · | ✓ | · | · | · |
| [GetFilenameFromFileDataID](#c_texturegetfilenamefromfiledataid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTitleIconTexture](#c_texturegettitleicontexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsTitleIconTextureReady](#c_textureistitleicontextureready) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTitleIconTexture](#c_texturesettitleicontexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetURLTexture](#c_textureseturltexture) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_Texture.ClearTitleIconTexture

**Versions:** all flavors `[FRETM]`

```lua
C_Texture.ClearTitleIconTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.GetAtlasElementID

**Versions:** all flavors `[FRETM]`

```lua
elementID = C_Texture.GetAtlasElementID(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

| Return | Type | Notes |
|---|---|---|
| `elementID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.GetAtlasElements

**Versions:** all flavors `[FRETM]`

```lua
atlases = C_Texture.GetAtlasElements()
```

| Return | Type | Notes |
|---|---|---|
| `atlases` | `textureAtlas[]` |  |

### C_Texture.GetAtlasExists

**Versions:** all flavors `[FRETM]`

```lua
atlasExists = C_Texture.GetAtlasExists(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

| Return | Type | Notes |
|---|---|---|
| `atlasExists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.GetAtlasID

**Versions:** all flavors `[FRETM]`

```lua
atlasID = C_Texture.GetAtlasID(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

| Return | Type | Notes |
|---|---|---|
| `atlasID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.GetAtlasInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Texture.GetAtlasInfo(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`AtlasInfo`](#atlasinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Texture.GetBestTitleIconVersion

**Versions:** Retail `[-R---]`

```lua
version = C_Texture.GetBestTitleIconVersion(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

| Return | Type | Notes |
|---|---|---|
| `version` | [`TitleIconVersion`](#titleiconversion) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.GetFilenameFromFileDataID

**Versions:** all flavors `[FRETM]`

```lua
filename = C_Texture.GetFilenameFromFileDataID(fileDataID)
```

| Argument | Type | Notes |
|---|---|---|
| `fileDataID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `filename` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.GetTitleIconTexture

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
C_Texture.GetTitleIconTexture(titleID, version, callback, subIcon?)
```

| Argument | Type | Notes |
|---|---|---|
| `titleID` | `string` |  |
| `version` | [`TitleIconVersion`](#titleiconversion) |  |
| `callback` | [`GetTitleIconTextureCallback`](#gettitleicontexturecallback) |  |
| `subIcon` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
C_Texture.GetTitleIconTexture(titleID, version, callback)
```

| Argument | Type | Notes |
|---|---|---|
| `titleID` | `string` |  |
| `version` | [`TitleIconVersion`](#titleiconversion) |  |
| `callback` | [`GetTitleIconTextureCallback`](#gettitleicontexturecallback) |  |

### C_Texture.IsTitleIconTextureReady

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
ready = C_Texture.IsTitleIconTextureReady(titleID, version, subIcon?)
```

| Argument | Type | Notes |
|---|---|---|
| `titleID` | `string` |  |
| `version` | [`TitleIconVersion`](#titleiconversion) |  |
| `subIcon` | `string?` |  |

| Return | Type | Notes |
|---|---|---|
| `ready` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
ready = C_Texture.IsTitleIconTextureReady(titleID, version)
```

| Argument | Type | Notes |
|---|---|---|
| `titleID` | `string` |  |
| `version` | [`TitleIconVersion`](#titleiconversion) |  |

| Return | Type | Notes |
|---|---|---|
| `ready` | `bool` |  |

### C_Texture.SetTitleIconTexture

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
C_Texture.SetTitleIconTexture(texture, titleID, version, subIcon?)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `titleID` | `string` |  |
| `version` | [`TitleIconVersion`](#titleiconversion) |  |
| `subIcon` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail:**

```lua
C_Texture.SetTitleIconTexture(texture, titleID, version?, subIcon?)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `titleID` | `string` |  |
| `version` | [`TitleIconVersion?`](#titleiconversion) | Pass nil to automatically choose based on size of texture. |
| `subIcon` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
C_Texture.SetTitleIconTexture(texture, titleID, version)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `titleID` | `string` |  |
| `version` | [`TitleIconVersion`](#titleiconversion) |  |

### C_Texture.SetURLTexture

**Versions:** all flavors `[FRETM]`

```lua
C_Texture.SetURLTexture(texture, url)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `url` | `cstring` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [URL_TEXTURE_REQUEST_RESULT](#url_texture_request_result) | ✓ | ✓ | ✓ | ✓ | ✓ |

### URL_TEXTURE_REQUEST_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `result` | [`UrlTextureResult`](#urltextureresult) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### AtlasInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `elementName` | `cstring` |  |
| `width` | `number` |  |
| `height` | `number` |  |
| `rawSize` | `vector2 (Vector2DMixin)` |  |
| `leftTexCoord` | `number` |  |
| `rightTexCoord` | `number` |  |
| `topTexCoord` | `number` |  |
| `bottomTexCoord` | `number` |  |
| `tilesHorizontally` | `bool` |  |
| `tilesVertically` | `bool` |  |
| `file` | `fileID?` |  |
| `filename` | `string?` |  |
| `sliceData` | [`UITextureSliceData?`](UITextureConstants.md#uitextureslicedata) |  |

### GetTitleIconTextureCallback

*CallbackType* · **Versions:** all flavors `[FRETM]`

```lua
function(success: bool, texture: fileID)
```

### TitleIconVersion

Lua: `Enum.TitleIconVersion`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Small` | 0 |
| `Medium` | 1 |
| `Large` | 2 |

### UrlTextureResult

Lua: `Enum.UrlTextureResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Found` | 1 |
| `NotFound` | 2 |
| `Requested` | 3 |
| `NotAllowed` | 4 |
