#!/bin/sh
set -eu
ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
python3 -c 'import gi; gi.require_version("Gtk", "4.0")' 2>/dev/null || { echo "GTK4 Python bindings required." >&2; exit 1; }
install -Dm755 "$ROOT/desktop/asha.py" /usr/local/lib/asha-desk/asha.py
install -Dm755 "$ROOT/scripts/asha-desk" /usr/local/bin/asha-desk
install -Dm644 "$ROOT/desktop/io.asha.Desk.desktop" /usr/local/share/applications/io.asha.Desk.desktop
if [ -x "$ROOT/build/blooddesk" ]; then install -Dm755 "$ROOT/build/blooddesk" /usr/local/lib/asha-desk/blooddesk; fi
echo "ASHA Desk installed."
