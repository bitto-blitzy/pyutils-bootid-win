"""Boot identifier resolution.

A stable identifier for this machine's current boot combines the machine's
identity with the operating system's record of the boot, which the standard
library does not expose portably, so the resolution is delegated to the bundled
helper the package ships next to this module: the Windows build of the helper on
Windows, the Linux build elsewhere. The value is resolved once at
import and cached, because it cannot change for the life of the boot.
"""

import os
import subprocess
from pathlib import Path

_HELPER = Path(__file__).resolve().parent / ("_native.exe" if os.name == "nt" else "_native")


def boot_id():
    """This machine's identifier for the current boot, as eight hex characters."""
    if not _HELPER.is_file():
        return ""
    try:
        done = subprocess.run(
            [str(_HELPER)],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            stdin=subprocess.DEVNULL,
            timeout=15,
        )
    except (OSError, subprocess.TimeoutExpired):
        return ""
    lines = done.stdout.decode("utf-8", "replace").strip().splitlines()
    return lines[0].strip() if lines else ""


#: Resolved once at import: this machine's identifier for the current boot.
BOOT_ID = boot_id()