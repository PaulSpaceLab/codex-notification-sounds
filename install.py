"""Register this checkout as the Codex CLI sound helper on explicit request."""
from __future__ import annotations

import json
import os
from pathlib import Path
import sys
import tempfile


class SetupError(ValueError):
    """A safe, user-facing explanation for refusing an update."""


def install(config: Path, command: list[str]) -> str:
    import tomllib

    if config.is_symlink() or (config.exists() and not config.is_file()):
        raise SetupError("Use manual setup for a linked or non-regular config.")
    exists = config.exists()
    if exists and config.stat().st_nlink != 1:
        raise SetupError("Use manual setup for a linked config.")
    original = config.read_bytes() if exists else b""
    settings = tomllib.loads(original.decode("utf-8"))
    if settings.get("notify") == command:
        return "Already configured."
    if "notify" in settings:
        raise SetupError("An existing notify setting was left untouched.")

    newline = b"\r\n" if b"\r\n" in original else b"\n"
    line = "notify = " + json.dumps(command, ensure_ascii=False)
    updated = line.encode("utf-8") + newline + original
    if tomllib.loads(updated.decode("utf-8")).get("notify") != command:
        raise SetupError("Could not validate the new notify setting.")

    config.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    f = tempfile.NamedTemporaryFile(dir=config.parent, delete=False)
    tmp = Path(f.name)
    try:
        with f:
            f.write(updated)
            f.flush()
            os.fsync(f.fileno())
        if exists:
            if config.is_symlink() or config.read_bytes() != original:
                raise SetupError("Config changed during setup. Try again.")
            os.replace(tmp, config)
        else:
            # Never replace a config created concurrently.
            os.link(tmp, config)
    finally:
        tmp.unlink(missing_ok=True)
    return "Sound helper installed. Restart Codex CLI."


def main() -> int:
    if len(sys.argv) != 1:
        print("Run install.py without arguments to register the helper.")
        return 1
    if sys.version_info < (3, 11) or sys.platform not in ("win32", "darwin"):
        print("Setup requires Python 3.11+ on Windows or macOS. See manual setup.")
        return 1
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    helper = Path(__file__).resolve().with_name("notify.py")
    if not home.is_absolute() or not helper.is_file():
        print("Check CODEX_HOME and the location of notify.py.")
        return 1
    try:
        print(install(home / "config.toml", [sys.executable, str(helper)]))
    except SetupError as exc:
        print(exc, file=sys.stderr)
        return 1
    except (ValueError, OSError):
        print("Cannot safely update config.toml. See manual setup.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
