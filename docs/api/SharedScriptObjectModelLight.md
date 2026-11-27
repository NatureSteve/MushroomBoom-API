# SharedScriptObjectModelLight

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SharedScriptObjectModelLight
- **Source file(s):** `SharedScriptObjectModelLightDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### ModelLight

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `omnidirectional` | `bool` | default `False` |
| `point` | `vector3 (Vector3DMixin)` | If this light is omnidirectional then point refers to a position, otherwise it refers to a direction |
| `ambientIntensity` | `number` | default `0` |
| `ambientColor` | `colorRGB (ColorMixin)?` |  |
| `diffuseIntensity` | `number` | default `0` |
| `diffuseColor` | `colorRGB (ColorMixin)?` |  |
