#!/bin/bash
# Copy your saved BX configs (e.g. "custom gr86 base") from BeamNG into configs/ for backup.
R="$(cd "$(dirname "$0")" && pwd)"
cp "${BEAMNG_USER:-$LOCALAPPDATA/BeamNG/BeamNG.drive/current}/vehicles/bx/"* "$R/configs/" && echo "configs synced"
