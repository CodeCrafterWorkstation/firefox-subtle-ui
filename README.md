# Firefox Subtle UI (Compact)

> Firefox `userChrome.css` theme visually inspired by Vivaldi Subtle. Not affiliated with or endorsed by Vivaldi Technologies.  
> Icons by [Phosphor Icons](https://phosphoricons.com/) (MIT License).

## Installation

1. **Enable Custom Stylesheets**:
   - Type `about:config` in the Firefox address bar and accept the warning.
   - Search for `toolkit.legacyUserProfileCustomizations.stylesheets` and set it to `true`.

2. **Copy Required Files & Folders**:
   - Copy the following items into your active Firefox profile `chrome/` directory (`~/.config/mozilla/firefox/<profile>/chrome/`):
     - `userChrome.css`
     - `userContent.css`
     - `icons/` (folder)
   - Restart Firefox.

> [!WARNING]
> **Pre-Release Version**: This is an early pre-release version. Graphical glitches may still occur, and contributions are very welcome!

A custom CSS and icon theme for Mozilla Firefox, providing a sleek, compact UI design with Phosphor Icons for all icons.

## Preview

![UI Preview](UI.png)

## Features
- **Compact & Modern UI**: Tailored tab heights, custom styling, and clean panel appearance.
- **Phosphor Icons**: All toolbar, navigation, sidebar (including AI/Sparkle), bookmark, history, synced tabs (devices), new tab, and menu icons have been replaced with Phosphor Icons.
- **Custom UserContent**: Tailored styling and branding for internal pages via `userContent.css`.

## Installation & Setup

1. **Enable Custom Stylesheets in Firefox**:
   - Open Firefox and type `about:config` in the address bar.
   - Search for `toolkit.legacyUserProfileCustomizations.stylesheets`.
   - Set it to `true`.

2. **Directory Structure**:
   - Ensure this `chrome/` directory is located inside your active Firefox profile folder (`~/.config/mozilla/firefox/<profile>.default-release/chrome/`).

3. **Customization**:
   - Modify `userChrome.css` for browser chrome UI adjustments.
   - Modify `userContent.css` for web content / internal page adjustments.
   - Update SVG icons in the `icons/` folder as needed.

## Contributing & Help
Contributions, layout cleanups, bug fixes, and feature additions are very welcome! Feel free to open issues or submit pull requests.

## Version Control
This theme folder is initialized as a standalone Git project.
