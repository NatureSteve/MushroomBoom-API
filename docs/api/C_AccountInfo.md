# C_AccountInfo

- **Present in:** all flavors
- **Namespace:** `C_AccountInfo` (functions are called as `C_AccountInfo.Name(...)`)
- **Blizzard system name(s):** AccountInfo
- **Source file(s):** `AccountInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetIDFromBattleNetAccountGUID](#c_accountinfogetidfrombattlenetaccountguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGUIDBattleNetAccountType](#c_accountinfoisguidbattlenetaccounttype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGUIDRelatedToLocalAccount](#c_accountinfoisguidrelatedtolocalaccount) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_AccountInfo.GetIDFromBattleNetAccountGUID

**Versions:** all flavors `[FRETM]`

```lua
battleNetAccountID = C_AccountInfo.GetIDFromBattleNetAccountGUID(battleNetAccountGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `battleNetAccountGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `battleNetAccountID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountInfo.IsGUIDBattleNetAccountType

**Versions:** all flavors `[FRETM]`

```lua
isBNet = C_AccountInfo.IsGUIDBattleNetAccountType(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isBNet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountInfo.IsGUIDRelatedToLocalAccount

**Versions:** all flavors `[FRETM]`

```lua
isLocalUser = C_AccountInfo.IsGUIDRelatedToLocalAccount(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isLocalUser` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
