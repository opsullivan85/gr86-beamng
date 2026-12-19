# GR86 (2025, base, white) for BeamNG.drive

A BeamNG mod that turns the vanilla **BX** into a 2025 Toyota GR86 base manual, configured to match the real car as closely as BeamNG allows.

- **Engine:** FA24-style 2.4 L flat-four. 228 hp @ 7,000 rpm, 250 Nm @ 3,700 rpm, 7,400 rpm limiter, Sunburst 2.5 boxer sound.
- **Drivetrain:** 6-speed manual (3.626 / 2.188 / 1.541 / 1.213 / 1.000 / 0.767), 4.10 final drive, Torsen-style limited-slip diff.
- **Chassis:** GR86 spring rates, dampers, anti-roll bars, ride height, brakes (294 mm vented front / 290 mm solid rear), 50 L fuel tank, 215/45R17 tyres.
- **Steering:** 13.5:1 rack, 2.5 turns lock to lock (450° each way), GR86 electric power steering curve.
- **VSC/TRAC:** four modes, cycled with the "Toggle ESC Mode" binding or the radial menu: Normal, Track, TRAC Off, VSC Off. ABS is always on, as on the real car.
- **Active Sound Control:** engine and exhaust get louder from 4,000 to 7,000 rpm, scaled by throttle. Tyre noise is louder and cabin muffling is lower (`lua/vehicle/controller/gr86_2025/activeSoundControl.lua`).

## Layout
| Path | What |
|---|---|
| `mod/` | The mod as installed: `vehicles/bx/gr86_2025/*.jbeam`, `gr86_2025_base_M.pc`, and the Lua controller |
| `tools/` | Generators that patch vanilla BX parts into the GR86 parts. Tuning inputs: `chassis_params.json`, `curve.json`, `dse_part.txt` |
| `configs/` | Your own saved BX configs, e.g. "custom gr86 base" |
| `bx/` | Vanilla BX source files, extracted from the game by `tools/extract_bx.py` (git-ignored) |

## Use
```bash
bash deploy.sh             # extract vanilla sources if needed, regenerate mod/, install into BeamNG
bash deploy.sh --no-gen    # install mod/ as committed
bash sync_configs.sh       # back up your saved configs from BeamNG into configs/
```
To restore saved configs, copy `configs/*` into `%LOCALAPPDATA%/BeamNG/BeamNG.drive/current/vehicles/bx/`.

The mod must be enabled in the in-game Mod Manager as **gr86_2025_bx**. BeamNG disables all mods after a game update.

If a BeamNG update changes the vanilla BX files, the generators may fail on their asserts (they patch by line ranges and exact strings). In that case `mod/` is still a working snapshot of the last good build.
