# Agent Instructions & Technical Guidelines (Firefox Subtle UI)

This document provides technical instructions and architecture guidelines for AI coding agents working on this Firefox theme repository.

## Architecture & Styling Rules

1. **Firefox Chrome & Sub-Documents (`userChrome.css` & `userContent.css`)**:
   - The main browser chrome window is styled via `userChrome.css`.
   - Internal sidebar panels (History & Bookmarks sub-documents) are loaded inside separate XUL/XHTML documents (`historySidebar.xhtml`, `bookmarksSidebar.xhtml`). To style elements inside them (such as search boxes and tree views), always use `@-moz-document url-prefix("chrome://browser/content/places/")`.

2. **Sidebar Icon Overrides**:
   - Firefox dynamically overrides sidebar header icon `src` attributes via JavaScript (`sidebar.js`).
   - **Rule**: Never rely solely on `list-style-image` or `background-image` for sidebar header icons. Instead, hide the native `#sidebar-icon` (`display: none !important;`) and inject the icon via a `::before` pseudo-element on `#sidebar-switcher-target` using SVG Data-URIs stored as CSS variables in `:root`.
   - Use global attribute selectors (`image[src*="bookmark"]`, `image[src*="history"]`) to intercept dynamic internal Firefox graphics.

3. **Icon Assets (`icons/`)**:
   - Always use official **Phosphor Icon** filenames in Light or Regular weight (e.g., `bookmark-simple-light.svg`, `clock-light.svg`, `caret-left-light.svg`).
   - Never introduce legacy or proprietary brand icons.

4. **Tree View Styling (`treechildren`)**:
   - When customizing tree items in places/bookmarks/history views, always include `-moz-image-region: auto !important;` to prevent default sprite sheet clipping.
   - Set tree row heights (`treechildren::-moz-tree-row`) explicitly when scaling icon sizes.

5. **Toolbar & Tab Separator Logic (1px line)**:
   - The global separator line under `#TabsToolbar` and `#nav-bar` is implemented using `box-shadow: inset 0 -1px 0 0 #b5b5b5 !important;`.
   - **Inactive Tabs**: Inactive tab backgrounds are opaque and cover the toolbar shadow. They must restore the line using a pseudo-element: `.tabbrowser-tab:not([selected])::after` (1px height, `#b5b5b5` background).
   - **Active Tab (0px line)**: The active tab must hide the separator. This is achieved by:
     - Setting `z-index: 10 !important;` on `.tabbrowser-tab[selected]`.
     - Applying an *outer* shadow to `.tabbrowser-tab[selected] .tab-background` using `box-shadow: 0 1px 0 0 #F5F6F6 !important;` (color must match tab background). This shadow projects downwards to mask the toolbar's separator line.
     - **Warning**: Do not use `border-bottom` or negative margins to achieve this, as it causes layout shifts and thickness inconsistencies (2px lines) across different tab states.
