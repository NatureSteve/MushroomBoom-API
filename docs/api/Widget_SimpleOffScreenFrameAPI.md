# SimpleOffScreenFrameAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleOffScreenFrameAPI
- **Source file(s):** `SimpleOffScreenFrameAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ApplySnapshot](#objapplysnapshot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Flush](#objflush) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxSnapshots](#objgetmaxsnapshots) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSnapshotValid](#objissnapshotvalid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMaxSnapshots](#objsetmaxsnapshots) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TakeSnapshot](#objtakesnapshot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TestPrintToFile](#objtestprinttofile) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UsesNPOT](#objusesnpot) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ApplySnapshot

**Versions:** all flavors `[FRETM]`

```lua
success = obj:ApplySnapshot(texture, snapshotID)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `snapshotID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### Flush

**Versions:** all flavors `[FRETM]`

```lua
obj:Flush()
```

### GetMaxSnapshots

**Versions:** all flavors `[FRETM]`

```lua
maxSnapshots = obj:GetMaxSnapshots()
```

| Return | Type | Notes |
|---|---|---|
| `maxSnapshots` | `number` |  |

### IsSnapshotValid

**Versions:** all flavors `[FRETM]`

```lua
isValid = obj:IsSnapshotValid(snapshotID)
```

| Argument | Type | Notes |
|---|---|---|
| `snapshotID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMaxSnapshots

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMaxSnapshots(maxSnapshots)
```

| Argument | Type | Notes |
|---|---|---|
| `maxSnapshots` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### TakeSnapshot

**Versions:** all flavors `[FRETM]`

```lua
snapshotID = obj:TakeSnapshot()
```

| Return | Type | Notes |
|---|---|---|
| `snapshotID` | `number?` |  |

### TestPrintToFile

**Versions:** all flavors `[FRETM]`

```lua
success = obj:TestPrintToFile(snapshotID, filename)
```

> Unavailable in public builds

| Argument | Type | Notes |
|---|---|---|
| `snapshotID` | `number` |  |
| `filename` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UsesNPOT

**Versions:** all flavors `[FRETM]`

```lua
usesNPOT = obj:UsesNPOT()
```

| Return | Type | Notes |
|---|---|---|
| `usesNPOT` | `bool?` |  |
