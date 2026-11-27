# C_PhotoSharing

- **Present in:** all flavors
- **Namespace:** `C_PhotoSharing` (functions are called as `C_PhotoSharing.Name(...)`)
- **Blizzard system name(s):** PhotoSharingUI
- **Source file(s):** `PhotoSharingUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BeginAuthorizationFlow](#c_photosharingbeginauthorizationflow) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearAuthorization](#c_photosharingclearauthorization) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CompleteAuthorizationFlow](#c_photosharingcompleteauthorizationflow) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCropRatio](#c_photosharinggetcropratio) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPhotoSharingAuthURL](#c_photosharinggetphotosharingauthurl) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStatus](#c_photosharinggetstatus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAuthorized](#c_photosharingisauthorized) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEnabled](#c_photosharingisenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetScreenshotPreviewTexture](#c_photosharingsetscreenshotpreviewtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TakePhoto](#c_photosharingtakephoto) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UploadPhotoToService](#c_photosharinguploadphototoservice) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_PhotoSharing.BeginAuthorizationFlow

**Versions:** all flavors `[FRETM]`

```lua
C_PhotoSharing.BeginAuthorizationFlow()
```

### C_PhotoSharing.ClearAuthorization

**Versions:** all flavors `[FRETM]`

```lua
C_PhotoSharing.ClearAuthorization()
```

### C_PhotoSharing.CompleteAuthorizationFlow

**Versions:** all flavors `[FRETM]`

```lua
C_PhotoSharing.CompleteAuthorizationFlow(callbackURL)
```

| Argument | Type | Notes |
|---|---|---|
| `callbackURL` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PhotoSharing.GetCropRatio

**Versions:** all flavors `[FRETM]`

```lua
cropRatio = C_PhotoSharing.GetCropRatio()
```

| Return | Type | Notes |
|---|---|---|
| `cropRatio` | `number` |  |

### C_PhotoSharing.GetPhotoSharingAuthURL

**Versions:** all flavors `[FRETM]`

```lua
authUrl = C_PhotoSharing.GetPhotoSharingAuthURL()
```

| Return | Type | Notes |
|---|---|---|
| `authUrl` | `cstring` |  |

### C_PhotoSharing.GetStatus

**Versions:** all flavors `[FRETM]`

```lua
status = C_PhotoSharing.GetStatus()
```

| Return | Type | Notes |
|---|---|---|
| `status` | [`PhotoSharingStatus`](ImageSharingConstants.md#photosharingstatus) |  |

### C_PhotoSharing.IsAuthorized

**Versions:** all flavors `[FRETM]`

```lua
authorized = C_PhotoSharing.IsAuthorized()
```

| Return | Type | Notes |
|---|---|---|
| `authorized` | `bool` |  |

### C_PhotoSharing.IsEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_PhotoSharing.IsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_PhotoSharing.SetScreenshotPreviewTexture

**Versions:** all flavors `[FRETM]`

```lua
C_PhotoSharing.SetScreenshotPreviewTexture(textureObject)
```

| Argument | Type | Notes |
|---|---|---|
| `textureObject` | `SimpleTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PhotoSharing.TakePhoto

**Versions:** all flavors `[FRETM]`

```lua
C_PhotoSharing.TakePhoto()
```

### C_PhotoSharing.UploadPhotoToService

**Versions:** all flavors `[FRETM]`

```lua
C_PhotoSharing.UploadPhotoToService(optionalTitle, optionalDescription)
```

| Argument | Type | Notes |
|---|---|---|
| `optionalTitle` | `cstring` | default `` |
| `optionalDescription` | `cstring` | default `` |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [PHOTO_SHARING_AUTHORIZATION_NEEDED](#photo_sharing_authorization_needed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PHOTO_SHARING_AUTHORIZATION_UPDATED](#photo_sharing_authorization_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PHOTO_SHARING_PHOTO_UPLOAD_STATUS](#photo_sharing_photo_upload_status) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PHOTO_SHARING_SCREENSHOT_READY](#photo_sharing_screenshot_ready) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PHOTO_SHARING_THIRD_PARTY_AUTHORIZATION_NEEDED](#photo_sharing_third_party_authorization_needed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### PHOTO_SHARING_AUTHORIZATION_NEEDED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PHOTO_SHARING_AUTHORIZATION_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `showNotification` | `bool` |  |

Flags: `SynchronousEvent`

### PHOTO_SHARING_PHOTO_UPLOAD_STATUS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `uploadStatus` | [`PhotoSharingUploadStatus`](ImageSharingConstants.md#photosharinguploadstatus) |  |

Flags: `SynchronousEvent`

### PHOTO_SHARING_SCREENSHOT_READY

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PHOTO_SHARING_THIRD_PARTY_AUTHORIZATION_NEEDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `authUrl` | `string` |  |

Flags: `SynchronousEvent`
