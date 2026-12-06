# Firefox Subtle UI - Customizer

> [!CAUTION]
> **IMPORTANT NOTICE:** This tool is still under development (**Work in Progress**). It currently only works partially and may lead to unexpected behavior in your `userChrome.css`. Use at your own risk!

This tool allows you to customize the design of your Firefox browser (colors, icon sizes, spacing) via a graphical interface without having to manually edit `userChrome.css`.

## How it works

The customizer consists of two parts:
1.  **`server.py`**: A small Python server that receives changes and writes them directly to your `userChrome.css`.
2.  **`customizer.html`**: The web interface for color selection and parameter settings.

## Usage

### 1. Start the server
Open a terminal in the `customizer` folder and start the server:

```bash
python3 server.py
```

The server is now running at `http://localhost:8765`.

### 2. Open the interface
Open Firefox (or another browser) and go to:
[http://localhost:8765/customizer.html](http://localhost:8765/customizer.html)

### 3. Make changes
*   Select your desired colors.
*   Adjust the sliders for sidebar icon size and spacing.
*   Click **"Save & Replace"**.

### 4. Restart Firefox
Since Firefox loads CSS files at startup, you must restart the browser for the changes to take effect.

## Important Notes
*   **Backup**: The tool overwrites values directly in `userChrome.css`. It is advisable to create a backup of the file beforehand.
*   **Security**: The server is only accessible locally. Close the terminal (Ctrl+C) when you are finished.
