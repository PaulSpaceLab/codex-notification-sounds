# Codex Notification Sounds for macOS and Windows

[![No Anthropic](https://img.shields.io/badge/No-Anthropic-C62828)](LICENSE)

A small, unofficial custom sound helper for the Codex CLI. It listens for the CLI's `agent-turn-complete` notification: the end of an agent turn, not a guarantee that a longer task succeeded.

## Want a JARVIS-style notification?

Once the helper is set up, drop a PCM WAV file into `sounds/` to change the voice without restarting Codex. For help or to ask about ready-to-use clips, [open an issue](https://github.com/PaulSpaceLab/codex-notification-sounds/issues/new?title=JARVIS-style%20notification) with your OS, or message me privately if we're already in touch. I only share audio I have permission to redistribute. Issues are public, so please leave out audio files and personal contact details.

**想换成贾维斯风格的提示音？** 配置好后，把 PCM WAV 文件放进 `sounds/` 即可，无需重启。需要替换帮助或想问有没有现成的音频，可以[提个 Issue](https://github.com/PaulSpaceLab/codex-notification-sounds/issues/new?title=JARVIS-style%20notification)，告诉我你用的是 Windows 还是 macOS。已有联系方式的朋友也可以私聊我。我只分享有权分发的音频。Issue 是公开的，请勿上传音频或留下私人联系方式。

## Set up once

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

Restart the Codex CLI. If you already have a `notify` setting, back it up and do not add a duplicate or overwrite an integration you need. Remove this line or restore your original to uninstall. The helper never edits your configuration. See the [official Codex config reference](https://developers.openai.com/codex/config-reference).

## Change the sound

Drop one or more local PCM WAV files into `sounds/`. Multiple files are chosen at random. When the folder has no supported audio, the helper uses the Windows system beep or the macOS built-in Glass sound. No restart is needed just to change clips. The repository ignores personal audio in this folder by default.

The author's private setup uses separately sourced voice clips for local experimentation. Those clips are not included, linked, or licensed by this project. Use your own recordings or sounds that you have permission to use.

This project targets the **Codex CLI on Windows and macOS**, not the hosted Codex Cloud or the Desktop app's native notification system. The helper does not record, store, or upload any part of the Codex notification payload.

## Tests

Run `python -m unittest -v`. Tests use generated silent audio and mock playback. The macOS playback command can be tested separately with the preview above.

## License

The original helper, tests, configuration and documentation are offered under the [Public No-Anthropic License 1.0](LICENSE) (`LicenseRef-PNAL-1.0`). See [NOTICE](NOTICE) for scope, credits and prior grants.

Eligible users may use, modify and distribute the covered material commercially under these terms. Anthropic and other Excluded Parties receive no general grant. Keep covered material out of Claude and other Restricted Tools, including through repository access, indexing or automated review. See sections 4 and 9 for narrow exceptions.

Earlier MIT grants remain effective for the versions they cover. No audio, brand or third-party rights are granted.
