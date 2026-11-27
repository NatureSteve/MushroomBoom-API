# ClientSettings

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ClientSettings
- **Source file(s):** `ClientSettingsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### ClientSettingsConfigFlag

Lua: `Enum.ClientSettingsConfigFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `ClientSettingsConfigDebug` | 1 |
| `ClientSettingsConfigInternal` | 2 |
| `ClientSettingsConfigPerf` | 4 |
| `ClientSettingsConfigGm` | 8 |
| `ClientSettingsConfigTest` | 16 |
| `ClientSettingsConfigTestRetail` | 32 |
| `ClientSettingsConfigBeta` | 64 |
| `ClientSettingsConfigBetaRetail` | 128 |
| `ClientSettingsConfigRetail` | 256 |
