# JARVIS v1.0.1 — KyZer Gems Promo

## New promo experience

- Add a **💎 PROMO** button to the Jarvis top bar.
- Show the Jarvis-specific code **Jarvis-6945**, worth **280 Gems**.
- Add **COPY CODE** and **OPEN GEMS SHOP** actions.
- Teach Jarvis's voice assistant to answer directly with its own promo code and reward when asked.
- Tell users to sign in to their KyZer account before redeeming.

## Compatibility and privacy

- Keep the existing assistant identity, voice, settings, API keys, memory, and installer upgrade behaviour.
- Keep installer exclusions for secrets and personal data; test files stay out of the installed application.

## Verification

The Windows workflow compiles Python sources, tests promo UI/prompt wiring, runs the existing maths and plugin smoke tests, validates installer inputs and PowerShell bootstrap, then builds and publishes Jarvis-Setup.exe.
