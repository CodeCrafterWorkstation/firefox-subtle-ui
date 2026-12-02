# Firefox Custom Theme (Vivaldi-Inspired)

A custom CSS and icon theme for Mozilla Firefox, providing a sleek, compact, Vivaldi-inspired UI design with customized tab dimensions, toolbar styling, and custom SVG icons.

## Features
- **Compact & Modern UI**: Tailored tab heights, custom styling, and clean panel appearance.
- **Custom SVG Icons**: Customized navigation and panel icons (Back, Forward, Stop, Reload, Home, NewTab, PanelToggle, Bookmarks, History, Logo).
- **Custom UserContent**: Tailored styling for internal pages via `userContent.css`.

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

## Version Control
This theme folder is initialized as a standalone Git project.
