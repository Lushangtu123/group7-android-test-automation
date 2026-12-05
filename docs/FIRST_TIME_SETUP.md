# First-time deployment (macOS / Apple silicon)

Follow these steps on a new machine. The existing launchers start services; they do not install dependencies, create an emulator or log in to the apps. The reference environment uses Python 3.13, Node.js 24.22.3, JDK 21, Appium 4.0.0, UiAutomator2 9.2.1 and a Pixel 7 ARM64 emulator running Android 15 / API 35. A fresh deployment may require different inspected selectors if the installed apps have changed.

### 1. Install the host tools and Android SDK

Install Git, [Python 3.13](https://www.python.org/downloads/), [Node.js](https://nodejs.org/en/download), JDK 21 and [Android Studio for Apple silicon](https://developer.android.com/studio). Appium 4.0.0 requires Node.js `^22.22.2 || ^24.15.0 || >=26.0.0` and npm 10 or newer; the project's recorded Node.js 24.22.3 meets those requirements. See the [official Appium requirements](https://appium.io/docs/en/latest/quickstart/requirements/).

In Android Studio's SDK Manager, install **Android SDK Platform 35**, **SDK Build-Tools**, **Android SDK Platform-Tools**, **Android SDK Command-line Tools (latest)** and **Android Emulator**. In Device Manager, create a **Pixel 7** with a **Google Play ARM64 Android 15 / API 35** image. The reference AVD name is `Group7_Pixel7_API35`. See [Android's AVD guide](https://developer.android.com/studio/run/managing-avds).

Set the following in each Terminal used for this project, adjusting the SDK path if necessary:

```bash
export ANDROID_HOME="$HOME/Library/Android/sdk"
export ANDROID_SDK_ROOT="$ANDROID_HOME"
export JAVA_HOME="$(/usr/libexec/java_home -v 21)"
export PATH="$JAVA_HOME/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$ANDROID_HOME/cmdline-tools/latest/bin:$PATH"

python3.13 --version
node --version
npm --version
java -version
adb version
```

### 2. Clone the project and install Python dependencies

```bash
git clone https://github.com/Lushangtu123/group7-android-test-automation.git
cd group7-android-test-automation
shasum -a 256 -c --quiet MANIFEST.sha256

python3.13 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r engine/requirements-mac-installed.txt
```

The requirements file records the Python dependencies observed in the project environment. A failed dependency installation must be resolved before starting a real run; do not treat an unverified replacement version as a reproduction of the recorded environment.

### 3. Install Appium and its Android driver

Use a user-owned installation directory, then keep these environment variables available in the Terminal that starts Appium:

```bash
export GROUP7_APPIUM_PREFIX="$HOME/.local/share/group7-appium"
export APPIUM_HOME="$HOME/.local/share/group7-appium-drivers"
export PATH="$GROUP7_APPIUM_PREFIX/bin:$PATH"

npm install --global --prefix "$GROUP7_APPIUM_PREFIX" appium@4.0.0
appium driver install uiautomator2@9.2.1
appium --version
appium driver list --installed
appium driver doctor uiautomator2
```

Resolve required Doctor failures before testing. Appium and the UiAutomator2 driver are separate installations; see the [official setup guide](https://appium.io/docs/en/latest/quickstart/).

### 4. Prepare the emulator, accounts and inspected configuration

Start the AVD in Android Studio and wait for Android to finish booting. Use its Play Store to install **ChatGPT** and **Gemini**, update the Google app when required, and manually complete account login and first-use screens. Confirm both apps can send and finish a test prompt. Keep account passwords and verification codes out of project files.

```bash
adb devices -l
```

Use the actual device ID from that output for both apps. The checked-in `engine/data/android_appium_config.local.json` contains sanitized paths and selectors from the recorded device. Back it up before adapting it. For example, if your connected device is `emulator-5554`, this updates only the local ADB path and device identifiers:

```bash
export GROUP7_DEVICE="emulator-5554"
.venv/bin/python - <<'PY'
import json, os, shutil
from datetime import datetime, timezone
from pathlib import Path

config = Path("engine/data/android_appium_config.local.json")
backup = Path("runtime/config_backups") / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ.json")
backup.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(config, backup)
data = json.loads(config.read_text())
data["adb_path"] = str(Path(os.environ["ANDROID_HOME"]) / "platform-tools/adb")
for app in data["apps"].values():
    app["capabilities"]["appium:udid"] = os.environ["GROUP7_DEVICE"]
    app["capabilities"]["appium:deviceName"] = os.environ["GROUP7_DEVICE"]
config.write_text(json.dumps(data, indent=2) + "\n")
print("Configuration updated; previous copy saved to", backup)
PY
```

Verify installed package/activity names and inspect the actual prompt, send, new-chat and response controls with [Appium Inspector](https://github.com/appium/appium-inspector). Preserve the completed-response and current-prompt checks when adapting selectors. Gemini's launcher and Google-hosted activity can differ. The environment readiness button checks the reference launcher package names, so it cannot establish compatibility with a different app layout. Do not guess locators or weaken the oracle to make a pilot pass. The older `engine/mac_tools/config_validator.py` does not recognize the current Gemini `native_full_response` mode and is not a readiness gate for this version.

### 5. Start the services and verify one real scenario

In **Terminal 1**, from the repository root, use the SDK, Java, PATH and APPIUM_HOME settings above, then start Appium:

```bash
bash "Start Appium.command"
```

In **Terminal 2**, from the same repository root, set the SDK environment as in step 1 and start the workbench with the new Python environment:

```bash
GROUP7_PYTHON="$PWD/.venv/bin/python" bash "Start Live Demo.command"
```

Open **http://127.0.0.1:8770**, click **Check readiness**, select only **GEN-009**, choose **ChatGPT + Gemini**, and set **Runs per app** to **1**. This plans **two new Android attempts**. Start the run and inspect each actual app screen, prompt/response pair, Attempt ID, turn count and saved evidence. A readiness check alone does not prove login, backend health or reliable capture.

Once collection works for both apps, add **TC-MEM-01** to check two-turn context and use **2** repeats to reproduce the eight-attempt demonstration plan. Keep every PASS, FAIL, REVIEW and ERROR. New outputs are saved under `runtime/runs/<run-id>/`; they do not overwrite the historical 114 results. Use **Export evidence** for a privacy derivative and keep the raw run locally. This guide documents a fresh setup path; it does not claim a new clean-machine deployment was executed during the README update.

[Back to the project README](../README.md)
