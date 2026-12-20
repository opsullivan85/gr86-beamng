#!/bin/bash
# Regenerate the GR86 mod from vanilla BX sources and install it into BeamNG.
# Usage: bash deploy.sh            (generate + install)
#        bash deploy.sh --no-gen   (just install mod/ as committed)
set -e
R="$(cd "$(dirname "$0")" && pwd)"
GAME="${BEAMNG_GAME:-C:/Program Files (x86)/Steam/steamapps/common/BeamNG.drive}"
USERDIR="${BEAMNG_USER:-$LOCALAPPDATA/BeamNG/BeamNG.drive/current}"
DEST="$USERDIR/mods/unpacked/gr86_2025_bx"
if [ "$1" != "--no-gen" ]; then
  [ -f "$R/bx/tires_F_17x7_sport.jbeam" ] || python "$R/tools/extract_bx.py" "$R" "$GAME"
  python "$R/tools/gen.py" "$R"
  python "$R/tools/gen_chassis.py" "$R"
  python "$R/tools/gen_tires.py" "$R"
  python "$R/tools/genpc.py" "$R"
fi
mkdir -p "$DEST"
cp -r "$R/mod/vehicles" "$R/mod/lua" "$DEST/"
echo "installed to $DEST (enable 'gr86_2025_bx' in the in-game Mod Manager if it is off)"
