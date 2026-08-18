#!/usr/bin/env python3
from pathlib import Path

PROFILE = 'fluent-high-contrast'
DISPLAY_NAME = 'Fluent High Contrast'
SOURCE = 'https://github.com/tetunori/fluent-emoji-webfont'

def main() -> int:
    print(f"{DISPLAY_NAME} ({PROFILE}) — {SOURCE}")
    print("Perfil de metadatos instalado; no se incluye ninguna fuente propietaria.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
