# C_EncodingUtil

- **Present in:** all flavors
- **Namespace:** `C_EncodingUtil` (functions are called as `C_EncodingUtil.Name(...)`)
- **Blizzard system name(s):** EncodingUtil
- **Source file(s):** `EncodingUtilDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CompressString](#c_encodingutilcompressstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DecodeBase64](#c_encodingutildecodebase64) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DecodeHex](#c_encodingutildecodehex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DecompressString](#c_encodingutildecompressstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeserializeCBOR](#c_encodingutildeserializecbor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeserializeJSON](#c_encodingutildeserializejson) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EncodeBase64](#c_encodingutilencodebase64) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EncodeHex](#c_encodingutilencodehex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SerializeCBOR](#c_encodingutilserializecbor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SerializeJSON](#c_encodingutilserializejson) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_EncodingUtil.CompressString

**Versions:** all flavors `[FRETM]`

```lua
output = C_EncodingUtil.CompressString(source, method, level)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `stringView` |  |
| `method` | [`CompressionMethod`](#compressionmethod) | default `Deflate` |
| `level` | [`CompressionLevel`](#compressionlevel) | default `Default` |

| Return | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.DecodeBase64

**Versions:** all flavors `[FRETM]`

```lua
output = C_EncodingUtil.DecodeBase64(source, variant)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `stringView` |  |
| `variant` | [`Base64Variant`](#base64variant) | default `Standard` |

| Return | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.DecodeHex

**Versions:** all flavors `[FRETM]`

```lua
output = C_EncodingUtil.DecodeHex(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.DecompressString

**Versions:** all flavors `[FRETM]`

```lua
output = C_EncodingUtil.DecompressString(source, method)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `stringView` |  |
| `method` | [`CompressionMethod`](#compressionmethod) | default `Deflate` |

| Return | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.DeserializeCBOR

**Versions:** all flavors `[FRETM]`

```lua
value = C_EncodingUtil.DeserializeCBOR(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `stringView` |  |

| Return | Type | Notes |
|---|---|---|
| `value` | `LuaValueVariant?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.DeserializeJSON

**Versions:** all flavors `[FRETM]`

```lua
value = C_EncodingUtil.DeserializeJSON(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `value` | `LuaValueVariant?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.EncodeBase64

**Versions:** all flavors `[FRETM]`

```lua
output = C_EncodingUtil.EncodeBase64(source, variant)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `stringView` |  |
| `variant` | [`Base64Variant`](#base64variant) | default `Standard` |

| Return | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.EncodeHex

**Versions:** all flavors `[FRETM]`

```lua
output = C_EncodingUtil.EncodeHex(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `stringView` |  |

| Return | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.SerializeCBOR

**Versions:** all flavors `[FRETM]`

```lua
output = C_EncodingUtil.SerializeCBOR(value?, options?)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `LuaValueVariant?` |  |
| `options` | [`CBORSerializationOptions?`](#cborserializationoptions) |  |

| Return | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.SerializeJSON

**Versions:** all flavors `[FRETM]`

```lua
output = C_EncodingUtil.SerializeJSON(value?, options?)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `LuaValueVariant?` |  |
| `options` | [`JSONSerializationOptions?`](#jsonserializationoptions) |  |

| Return | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### Base64Variant

Lua: `Enum.Base64Variant`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Standard` | 0 |
| `StandardUrlSafe` | 1 |

### CBORSerializationOptions

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ignoreSerializationErrors` | `bool` | default `False`; If true, attempt to ignore errors from unsupported values and instead replace them where applicable with 'undefined' CBOR items. |

### CompressionLevel

Lua: `Enum.CompressionLevel`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Default` | 0 |
| `OptimizeForSpeed` | 1 |
| `OptimizeForSize` | 2 |

### CompressionMethod

Lua: `Enum.CompressionMethod`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Deflate` | 0 |
| `Zlib` | 1 |
| `Gzip` | 2 |

### JSONSerializationOptions

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ignoreSerializationErrors` | `bool` | default `False`; If true, attempt to ignore errors from unsupported values and instead replace them where applicable with 'null' JSON values. |
