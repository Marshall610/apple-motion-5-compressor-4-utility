# Apple Motion 5 & Compressor 4 (v3.6.7) — Portable Workspace Helper (build a1cede9a)
import json
import os
import platform

APP_METADATA = {
    "name": "Apple Motion 5 & Compressor 4",
    "version": "v3.6.7",
    "build_id": "a1cede9a",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
