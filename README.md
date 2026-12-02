# Firefox Custom Theme (Phosphor Icons - Light)

A custom CSS and icon theme for Mozilla Firefox, providing a sleek, compact UI design with Phosphor Icons in Light stroke weight (`stroke-width="1.5"`) for all icons (both custom UI icons and original Mozilla/branding icons).

## Features
- **Compact & Modern UI**: Tailored tab heights, custom styling, and clean panel appearance.
- **Phosphor Icons (Light)**: All toolbar, navigation, sidebar, bookmark, history, new tab, star, and menu icons have been replaced with Phosphor Icons in Light stroke weight.
- **Custom UserContent**: Tailored styling and Phosphor branding for internal pages via `userContent.css`.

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
