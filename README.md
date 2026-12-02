# Firefox Subtle UI (Compact)

> Firefox `userChrome.css` theme visually inspired by Vivaldi Subtle. Not affiliated with or endorsed by Vivaldi Technologies.  
> Icons by [Phosphor Icons](https://phosphoricons.com/) (MIT License) — used for legal and licensing compliance reasons.

> [!WARNING]
> **Pre-Release Version**: This is an early pre-release version. Graphical glitches may still occur, some features might be missing, and any help, contributions, and layout cleanups (code cleanups) are very welcome!

A custom CSS and icon theme for Mozilla Firefox, providing a sleek, compact UI design with Phosphor Icons for all icons (both custom UI icons and original Mozilla/branding icons).

## Features
- **Compact & Modern UI**: Tailored tab heights, custom styling, and clean panel appearance.
- **Phosphor Icons**: All toolbar, navigation, sidebar, bookmark, history, new tab, star, and menu icons have been replaced with Phosphor Icons.
- **Custom UserContent**: Tailored styling and Phosphor branding for internal pages via `userContent.css`.

## Notes on Replacing Icons in the Side Panel (Sidebar)

Since Firefox dynamically sets and overrides icons in the sidebar (e.g. bookmarks, history) via JavaScript (`sidebar.js`), simply referencing image files is often not enough. 

When customizing or replacing side panel icons in `userChrome.css`, keep the following in mind:
1. **Hide Native Icon**: Disable the original `#sidebar-icon` using `display: none !important;` to prevent conflicts with dynamic `src` attributes.
2. **Use Pseudo-Elements**: Inject the desired Phosphor icon via a `::before` pseudo-element on `#sidebar-switcher-target` using an SVG Data-URI (as a CSS variable in `:root`) and CSS masking (`mask-image`).
3. **Use Attribute Selectors**: Global attribute selectors (`image[src*="bookmark"]`, `image[src*="history"]`, etc.) intercept dynamically loaded internal Firefox graphics.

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
