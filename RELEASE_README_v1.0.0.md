# JARVIS 1.0.0 — Mark KH Edition

**Created by KyZer_HADOC**  
**Platform:** Windows 10/11 (64-bit)  
**Installer:** `Jarvis-Setup.exe`

JARVIS is a personal AI assistant designed to bring natural voice interaction, computer control, memory, and useful everyday tools into one desktop application.

## What's included

- **Gemini Live voice assistant** for real-time spoken conversations.
- **Voice and keyboard interaction**, with configurable assistant identity, voice, and appearance.
- **Computer actions** for supported tasks such as opening applications, working with files, browser control, desktop operations, and system settings.
- **Persistent memory** for saved preferences and project context, with controls to review and remove stored facts.
- **Plugin system** for extending the assistant with additional tools.
- **Reminders and proactive features** for supported scheduled and background tasks.
- **Visual HUD** with an animated avatar, audio-reactive interface, and supported video display.
- **Model fallback and request timeouts** for supported Gemini calls, helping the assistant recover from quota or service errors.

Some capabilities depend on the selected provider, installed optional components, permissions, and internet access.

## Download and install

Download **`Jarvis-Setup.exe`** from the Assets section of this GitHub Release.

1. Close any previous JARVIS / Mark KH Edition session.
2. Run `Jarvis-Setup.exe` and follow the installer.
3. Choose whether to create a desktop shortcut.
4. Browser downloads are optional. Select Chromium or Firefox only when you need browser automation.
5. Launch **Mark KH Edition** from the Start menu or desktop shortcut.

**Default install location**

```text
%LOCALAPPDATA%\Programs\Jarvis
```

The installer does not require administrator rights. It uses an existing Python 3.11+ installation when available; otherwise it can install a private Python 3.12 runtime inside the application folder. It then creates a virtual environment and installs the required packages.

An internet connection is required during setup to obtain Python (when needed), Python packages, and any optional browser downloads.

## First launch: configure Gemini

Gemini is required for the core assistant.

1. Create an API key in [Google AI Studio](https://aistudio.google.com/apikey).
2. Keep the key private.
3. Start JARVIS and enter the key when prompted, or update it in the app's API/connection settings.

Google controls API access, model availability, quotas, and any applicable billing. Check the provider's current terms and limits.

### Optional provider keys

Only configure these when you use a feature that needs the provider:

| Provider | Used for | Key page |
|---|---|---|
| Groq | Supported transcription and AI tools | [Groq Console](https://console.groq.com/keys) |
| OpenRouter | Supported alternative AI models | [OpenRouter](https://openrouter.ai/keys) |
| Pollinations | Optional image generation | [Pollinations](https://enter.pollinations.ai/keys) |

Add keys through **PLUGIN SETTINGS** in the application. Never post API keys in screenshots, public issues, chat messages, or source-code commits.

## Updating an existing installation

Close JARVIS and run the newer `Jarvis-Setup.exe` over the existing installation. The installer keeps the user's API keys and memory during an upgrade.

## Uninstalling

The uninstaller offers separate choices for personal data and application components. Read these options carefully:

- API keys and connection credentials
- Python runtime, installed packages, and downloaded models
- Community or extra plugins
- Personal memory and saved local data

Leave personal-data options unchecked to preserve them for a later reinstall.

## Privacy

JARVIS stores its configuration and memory locally. However, voice conversations are sent to Google's Gemini Live API while a live session is active. Other plugins may send the information needed for a requested feature to the provider configured for that feature. Review each provider's terms before sending sensitive material.

Treat files containing API keys as passwords. Do not share them.

## Requirements

- Windows 10 or Windows 11, 64-bit.
- Internet access for installation and cloud AI features.
- A microphone and speakers for voice interaction.
- A Gemini API key for core assistant features.
- A dedicated GPU is not required for the software-rendered HUD/avatar.

## Troubleshooting

**The installer cannot finish installing packages**  
Check your internet connection, then use the **Repair Mark KH Edition** shortcut in the Start menu. The installer log is saved as `install.log` inside the application folder.

**Gemini reports an authentication or quota error**  
Check that the API key is correct and review the key's model access and current quota in Google AI Studio.

**A plugin does not load**  
Confirm that its required files are in the installed `plugins` folder, add any required provider key, restart JARVIS, and inspect the Activity Log.

**Voice input or output is unavailable**  
Check Windows microphone permissions and select the correct microphone and speaker in the application's audio settings.

## Links

- [GitHub repository](https://github.com/KyZer-HADOC/Jarvis)
- [Build Windows installer workflow](https://github.com/KyZer-HADOC/Jarvis/actions/workflows/build-installer.yml)
- [Google AI Studio — API keys](https://aistudio.google.com/apikey)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs/api-key)

## License

This project is licensed for **personal, non-commercial use only** under the terms in the repository's [LICENSE](LICENSE). See [NOTICE.md](NOTICE.md) for upstream attribution.
