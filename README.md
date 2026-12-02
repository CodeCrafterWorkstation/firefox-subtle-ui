# Firefox Custom Theme (Phosphor Icons - Light)

A custom CSS and icon theme for Mozilla Firefox, providing a sleek, compact UI design with Phosphor Icons in Light stroke weight for all icons (both custom UI icons and original Mozilla/branding icons).

## Features
- **Compact & Modern UI**: Tailored tab heights, custom styling, and clean panel appearance.
- **Phosphor Icons (Light)**: All toolbar, navigation, sidebar, bookmark, history, new tab, star, and menu icons have been replaced with Phosphor Icons in Light stroke weight.
- **Custom UserContent**: Tailored styling and Phosphor branding for internal pages via `userContent.css`.

## Hinweise zum Ersetzen von Icons im Seitenpanel (Sidebar)

Da Firefox in der Seitenleiste (z. B. Lesezeichen, Chronik) Icons dynamisch per JavaScript (`sidebar.js`) setzt und überschreibt, reicht ein simples Verweisen auf Bilddateien oft nicht aus. 

Beim Anpassen oder Ersetzen von Seitenpanel-Icons in `userChrome.css` ist Folgendes zu beachten:
1. **Natives Icon ausblenden**: Das originale `#sidebar-icon` wird per `display: none !important;` deaktiviert, um Konflikte mit dynamischen `src`-Attributen zu vermeiden.
2. **Pseudo-Element verwenden**: Das gewünschte Phosphor-Icon wird über ein `::before`-Pseudo-Element an `#sidebar-switcher-target` mittels SVG-Data-URI (als CSS-Variable im `:root`) und CSS-Maskierung (`mask-image`) injiziert.
3. **Attribut-Selektoren nutzen**: Globale Attribut-Selektoren (`image[src*="bookmark"]`, `image[src*="history"]`, etc.) fangen dynamisch geladene interne Firefox-Grafiken ab.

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
