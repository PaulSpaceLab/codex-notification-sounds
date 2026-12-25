# Codex Notification Sounds for macOS and Windows

[![No Anthropic](https://img.shields.io/badge/No-Anthropic-C62828)](LICENSE)

A small, unofficial custom sound helper for the Codex CLI. It listens for the CLI's `agent-turn-complete` notification: the end of an agent turn, not a guarantee that a longer task succeeded.

![Silent demo showing setup and sound selection before and after adding a WAV](docs/setup.gif)

## One-command setup

[Download the ZIP](https://github.com/PaulSpaceLab/codex-notification-sounds/archive/refs/heads/main.zip) and extract it to a permanent folder, or clone this repository. With Python 3.11 or newer, open a terminal in that folder and run the command for your system.

| Platform | Install | Check sound selection silently |
| --- | --- | --- |
| Windows | `py -3 install.py` | `py -3 notify.py --preview --dry-run` |
| macOS | `python3 install.py` | `python3 notify.py --preview --dry-run` |

Restart Codex CLI. To hear the sound, run the check without `--dry-run`. The system default works immediately. To use a custom sound, [add your own WAV](#change-the-sound).

The optional installer adds one top-level `notify` setting in your user configuration. It uses `CODEX_HOME` when set and defaults to `~/.codex`. It stores the paths to your Python interpreter and this copy of `notify.py`. Keep both in place. It stops if it finds a different notification command or cannot safely parse the file.

To uninstall, remove only the `notify` line pointing to this helper, then restart Codex CLI.

**中文快速安装**　解压后将文件夹放在固定位置，在该目录运行表中的安装命令，然后重启 Codex CLI。已有其他通知配置时，安装程序会停止。将自己的 PCM WAV 放进 `sounds/` 即可更换提示音。

## Manual setup with Python 3.10 or newer

1. Clone or download this repository. Keep it in a stable folder.
2. Install Python 3.10 or later. Preview with `py -3 notify.py --preview` on Windows or `python3 notify.py --preview` on macOS. Add `--dry-run` to check silently.
3. In your **user** Codex `config.toml` (normally `~/.codex/config.toml`), add just one top-level `notify` line. Replace the example absolute path with yours:

```toml
# Windows (forward slashes are intentional)
notify = ["py", "-3", "C:/Tools/codex-notification-sounds/notify.py"]
```

```toml
# macOS
notify = ["python3", "/Users/YOUR_NAME/Tools/codex-notification-sounds/notify.py"]
```

Restart the Codex CLI. If you already have a `notify` setting, back it up and do not add a duplicate or overwrite an integration you need. Remove this line or restore your original to uninstall. Only the optional installer edits your configuration. See the [official Codex config reference](https://developers.openai.com/codex/config-reference/).

## Change the sound

Drop one or more local PCM WAV files into `sounds/`. Multiple files are chosen at random. When the folder has no supported audio, the helper uses the Windows system beep or the macOS built-in Glass sound. No restart is needed just to change clips. The repository ignores personal audio in this folder by default.

Bring your own recordings or sounds you have permission to use. This project does not provide audio files. For setup help, [open an issue](https://github.com/PaulSpaceLab/codex-notification-sounds/issues/new) with your OS and the problem you encountered. Please leave out audio files and personal contact details.

**更换提示音**：把自录或有权使用的 PCM WAV 文件放进 `sounds/`，无需重启。本项目不提供音频文件。如需配置帮助，请[提个 Issue](https://github.com/PaulSpaceLab/codex-notification-sounds/issues/new)，说明操作系统和遇到的问题。请勿上传音频或留下私人联系方式。

This project targets the **Codex CLI on Windows and macOS**, not the hosted Codex Cloud or the Desktop app's native notification system. The helper does not record, store, or upload any part of the Codex notification payload.

## Tests

Run `python -m unittest -v`. Tests use generated silent audio and mock playback. The macOS playback command can be tested separately with the preview above.

## License

The original helper, tests, configuration and documentation are offered under the [Public No-Anthropic License 1.0](LICENSE) (`LicenseRef-PNAL-1.0`). See [NOTICE](NOTICE) for scope, credits and prior grants.

Eligible users may use, modify and distribute the covered material commercially under these terms. Anthropic and other Excluded Parties receive no general grant. Keep covered material out of Claude and other Restricted Tools, including through repository access, indexing or automated review. See sections 4 and 9 for narrow exceptions.

Earlier MIT grants remain effective for the versions they cover. No audio, brand or third-party rights are granted.
