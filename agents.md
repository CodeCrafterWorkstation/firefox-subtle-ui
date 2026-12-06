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

3. **Icon Assets (`icons/`) & Sourcing**:
    - **Sourcing**: Icons must be sourced from the local project directory `/phosphor-icons/phosphor-icons/SVGs/regular/`.
    - **Workflow**: When adding a new icon:
        1. Find the corresponding `.svg` in the Phosphor "Regular" folder.
        2. Copy it into the `/icons/` directory.
        3. Extract the SVG path data and convert it into a Data-URI for use in `userChrome.css` (specifically for the sidebar/chrome overrides mentioned in Rule 2).
    - **Naming**: Always use official **Phosphor Icon** filenames (e.g., `devices.svg`, `bookmark-simple.svg`).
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

6. **Bottom Panel & Link Display (Statuspanel)**:
    - **Goal**: The URL shown when hovering a link (`#statuspanel` / `#statuspanel-label`) must appear *inside* the 28px Bottom Panel, vertically centered. Not above it, not behind it.
    - **Architecture**: The Bottom Panel is not a real element but the pseudo-element `#main-window::after` (`position: fixed; bottom: 0; height: 28px; border-top: 1px solid #DBDBDB`).
    - **Why `z-index` alone fails**: `#statuspanel` lives inside a container with its own stacking context, while `#main-window::after` sits at window level. A `z-index` on `#statuspanel` only applies within its own context and can never beat the panel. Raising it (even to `2147483647`) has no effect.
    - **Rule**: Do not fight stacking contexts and do not guess container IDs (an attempt with `#browser-bottombox { z-index: 10 }` had no effect). Change the structure so that order no longer matters:
        - Put the panel at the very back: `#main-window::after { z-index: -1 !important; pointer-events: none !important; }`.
        - Reserve space for it so it never covers page content: `#browser { margin-bottom: 28px !important; }`.
        - Keep `#statuspanel` fixed at the window bottom (`position: fixed !important; bottom: 0 !important;`), so it lands exactly inside the panel.
    - **Neutralize Firefox defaults on `#statuspanel`**: Firefox applies its own offset and look. Always override `top: auto`, `margin: 0`, `padding: 0`, `transform: none`, `translate: none`, `min-width: 0`, `max-width: 100%`, `height: 28px`, plus `background: transparent`, `border: none`, `box-shadow: none`.
    - **Keep it left**: `left: 0 !important; right: auto !important;`. Firefox sets the `[mirror]` attribute to move the panel to the right when the mouse approaches. These values prevent that. Also set `pointer-events: none` on `#statuspanel`.
    - **Vertical centering**: The panel has a 1px `border-top`, so the usable area is 27px. On `#statuspanel-label` use `display: block; box-sizing: border-box; height: 28px; padding: 1px 8px 0 8px; line-height: 27px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;` plus transparent background, no border, no radius, no shadow. More `padding-top` moves the text down, less moves it up.
    - **Changing the panel height**: Adjust all four places together: `#main-window::after { height }`, `#browser { margin-bottom }`, `#statuspanel { height }`, and `#statuspanel-label { height; line-height }` (height minus 1px for the border).
    - **Debugging**: Do not guess, measure. Open the Browser Toolbox (`Ctrl+Shift+Alt+I`), select `#statuspanel` in the Inspector and check its parent elements and computed `top`/`bottom`. To check overlap problems, temporarily set the covering element to `opacity: 0.5`.
    - **Status**: The z-order fix (panel to back, reserved space) was confirmed working. The vertical centering via `line-height` was written without access to Firefox and still needs a visual check.

7. **Sidebar Icon Scaling**:
    - **Goal**: Increase icon sizes (e.g., to 20px) without affecting sidebar width or causing layout shifts.
    - **Header & Switcher**: Update `width` and `height` (e.g., `20px !important`) on the `#sidebar-switcher-target::before` pseudo-element and the `#sidebar-icon` selector.
    - **Tree View Icons**: Update `width` and `height` for `treechildren::-moz-tree-image` (and specific variants like `::before` or `(leaf)`).
    - **Row Height Adjustment**: When scaling tree icons, the row height MUST be increased via `treechildren::-moz-tree-row { height: 27px !important; }` to provide enough vertical padding and prevent clipping.
    - **Global Attribute Selectors**: Maintain consistency by updating the `width`/`height` in global attribute selectors (`image[src*="bookmark"]`, `image[src*="history"]`, etc.) that intercept dynamic internal graphics.

8. **Sidebar CSS Variables & Spacing (Customizer-controlled)**:
    - **Variables**: `--sidebar-icon-size`, `--sidebar-icon-gap` and `--sidebar-tree-row-height` are controlled by the Customizer (`customizer.html` → `server.py` → `userChrome.css`).
    - **Scope problem (root cause of "slider has no effect")**: The Bookmarks/History sidebars are separate documents (see Rule 1). Custom properties defined in the main window's `:root` are **not inherited** into them, so `var(--sidebar-tree-row-height, 27px)` silently falls back to its default there.
    - **Rule**: Always define these three variables **twice**: once in the main `:root` and once in a `:root { ... }` block inside the `@-moz-document url-prefix("chrome://browser/content/places/") ...` block. `server.py` replaces every occurrence, so both stay in sync. Never add a new Customizer variable to only one of the two places.
    - **What `--sidebar-icon-gap` means**: It is the horizontal distance between icon and text, not the vertical distance between entries. It is applied as `margin-inline-end` on `#sidebar-switcher-target::before` (header) and on `treechildren::-moz-tree-image` (tree entries).
    - **Vertical spacing between entries**: Trees have no margin/gap between rows. The only lever is the row height: `--sidebar-tree-row-height = icon size + spacing`. `server.py` computes this from the "Zeilenabstand / Höhe" slider.
    - **Customizer/server rules**:
        - `server.py` must use `re.subn` and print how many places were changed per variable. A count of `0` means the CSS no longer matches the pattern, and the problem must be fixed instead of ignored.
        - Every value the server writes needs a matching control in `customizer.html` (do not hardcode values such as `sidebarIconGap: 8` in the payload).
        - Changes only apply after a full Firefox restart.

9. **Collapsed Sidebar Launcher Buttons (`sidebar-main`, Shadow DOM)**:
    - **Goal**: Hover, pressed and active (open panel) state of each launcher button fill the **whole** sidebar width and the full button height (no gaps to the next button), with **no border and no small box around the icon**. Icon position, spacing and sidebar width stay unchanged.
    - **Status**: Confirmed working by the user (Firefox 161, December 2026). Took many iterations; the facts below are what finally explained it. Read them before changing anything.

   **DOM facts (verified from `moz-button.css`/`.mjs` and `sidebar-main.css` on Firefox `main`, and from the user's Toolbox):**
    - The launcher buttons are `moz-button` elements inside `button-group.actions-list` in the **shadow DOM of `<sidebar-main>`**. A "copy outer HTML" of the window does **not** contain them. To see them, expand `#shadow-root` under `sidebar-main` in the Browser Toolbox.
    - Four buttons are `type="icon ghost"`, but `viewCPMSidebar` (the key/passwords button) is only `type="icon"`. The two types have different default border/background behaviour. Any fix must cover both.
    - Inside each `moz-button`'s own shadow root: `<button id="main-button">` (width/height 100%, **carries the outer padding** via `--button-outer-padding-block/-inline[-start|-end]`) contains `<span class="button-background" part="button">`. The `part="button"` is on the **span** (the icon-sized square), not on the `<button>`.
    - The square is what Firefox paints for hover, active and selected state: `background-color` and `border-color` via `--button-background-color-*` / `--button-border-color-*`, plus `border: var(--button-border)` in every state and `outline: var(--focus-outline)` on `:focus-visible`. For icon buttons the **icon itself is a `background-image`** on that same span.
    - The selected state is driven by `aria-selected="true"` on the **inner** `<button>`. The outer `moz-button` host does **not** reliably carry it, so `moz-button[aria-selected="true"]` never matches.
    - `.actions-list > moz-button:not(.tools-overflow)` gets `--button-outer-padding-*` from `sidebar-main.css`, with extra rules for `:first-of-type` and `:last-of-type`. Override them with `!important` on the custom property.

   **Rules that follow from this:**
    - Custom properties **inherit into the shadow DOM** and are the reliable lever. Declare them with `!important` on `.actions-list > moz-button:not(.tools-overflow)`.
    - Put the vertical spacing into the **inner button's padding** (via `--button-outer-padding-block*`), not into host `padding`/`margin`. Host margin/padding is outside every hover surface and creates gaps.
    - Paint hover/active/selected on the **inner `button#main-button`** (it covers the full area including its padding). Disable the square's own colours/border/outline through the variables, so the two never overlap.
    - Unscoped selectors like `button#main-button:hover` match **every** `moz-button` in the browser (e.g. the search engine button in the URL bar). This is made harmless by a gate: the colour comes from `var(--sidebar-hover-bg, transparent)`, and those variables are only defined on the launcher buttons. Everywhere else the result is `transparent`, i.e. the default.
    - Do **not** use the `background:` shorthand on the square (`::part(button)` or `.button-background`). It also resets `background-image` and **deletes the icon**. Use `background-color` only.
    - Do **not** rely on `::part(button)` alone to remove the border or colour of the square. It did not take effect reliably here; the variables did.
    - Do **not** force the sidebar width (`#sidebar-main { width: ... }`, `min-width` on the button). Collapsed width comes from the buttons' content; keep Firefox's own inline padding (`--button-outer-padding-inline`) and it stays identical.

   **Working reference (user's file):**
   ```css
   .actions-list {
       align-items: stretch !important;
       padding-block-start: var(--sidebar-item-padding, 5px) !important;
   }

   .actions-list > moz-button:not(.tools-overflow) {
       width: 100% !important;
       margin: 0 !important;
       padding: 0 !important;

       /* spacing lives in the inner button so its background fills it */
       --button-outer-padding-block: var(--sidebar-item-padding, 5px) !important;
       --button-outer-padding-block-start: var(--sidebar-item-padding, 5px) !important;
       --button-outer-padding-block-end: var(--sidebar-item-padding, 5px) !important;

       /* colours of the full-area highlight (gated vars, see above) */
       --sidebar-hover-bg: var(--custom-hover-bg, #EDEDED);
       --sidebar-active-bg: var(--custom-border-color, #DBDBDB);
       --sidebar-selected-bg: var(--custom-border-color, #DBDBDB);

       /* the icon square: no border, no focus ring, never its own colour */
       --button-border: none !important;
       --focus-outline: none !important;
       --button-background-color: transparent !important;
       --button-background-color-hover: transparent !important;
       --button-background-color-active: transparent !important;
       --button-background-color-selected: transparent !important;
       --button-background-color-ghost: transparent !important;
       --button-background-color-ghost-hover: transparent !important;
       --button-background-color-ghost-active: transparent !important;
       --button-background-color-ghost-selected: transparent !important;
       --button-background-color-toolbar: transparent !important;
       --button-background-color-toolbar-hover: transparent !important;
       --button-background-color-toolbar-active: transparent !important;
       --button-background-color-toolbar-selected: transparent !important;
   }

   .actions-list > moz-button:not(.tools-overflow)::part(button) {
       background-color: transparent !important;
       border: none !important;
       outline: none !important;
       box-shadow: none !important;
   }

   button#main-button[aria-selected="true"] { 
       background-color: var(--sidebar-selected-bg, transparent) !important;
       box-shadow: inset 3px 0 0 0 var(--sidebar-selected-edge, transparent) !important;
   }
   button#main-button:hover                 { background-color: var(--sidebar-hover-bg, transparent) !important; }
   button#main-button:hover:active          { background-color: var(--sidebar-active-bg, transparent) !important; }
   ```
   - **Active/Selected Accent Border (Left Edge)**:
     - To visually set off the currently clicked/selected side panel button at the edge of the hover area, an inner box shadow is used: `box-shadow: inset 3px 0 0 0 var(--sidebar-selected-edge, transparent) !important;` on `button#main-button[aria-selected="true"]`.
     - Variable definition: `--sidebar-selected-edge: #CBCBCB;` inside `.actions-list > moz-button:not(.tools-overflow)`.
     - This creates a 3px dark grey accent stripe on the left edge of the button that remains visible even during hover, without shifting layout or button width.
    - Order matters: `selected`, then `hover`, then `hover:active`, so the more specific state wins.
    - **Known trade-off**: `--focus-outline: none` and `outline: none` also remove the keyboard focus indicator on launcher buttons.
    - **What did not work (do not retry)**: `moz-button[aria-selected]` on the host; colouring the host with `:hover` only (square still lit, selected state missing); host `padding`/`margin` for spacing; `min-width` or `#sidebar-main` width to preserve width; `::part(button)` rules with `background:`; only overriding `--button-border-color-*` (the base `border` of `type="icon"` remained).

10. **Debugging Shadow DOM Styles (lessons learned)**:
- Userchrome rules do apply inside shadow roots (a rule such as `button#main-button { ... }` matches there), but an **ancestor from another tree cannot be part of the selector** (`.actions-list > moz-button button` does not cross the boundary). Use custom properties set on the host, or `::part()`, to scope.
- Before writing a rule, **read the component's own CSS** (`toolkit/content/widgets/<component>/*.css`, `*.mjs` on `mozilla-firefox/firefox`, `main`) and inspect the real elements in the Browser Toolbox. Several rounds of guessing were wasted here.
- To identify an unknown colour or border: inspect the element, filter the Rules panel for the colour value, or use the Computed tab and follow the arrow to the rule. A temporary `outline: 2px solid red/blue/lime` on the host, the `::part()` and the inner element shows which one is drawn.
- Always compare the **actual `type` and attributes** of every instance (here: `icon ghost` vs `icon`).

## General Notes

- Changes to `userChrome.css` only take effect after a full Firefox restart. `toolkit.legacyUserProfileCustomizations.stylesheets` must be `true` in `about:config`.
- IDs such as `#statuspanel`, `#statuspanel-label` and `#browser` are internal Firefox elements and may change between versions. The same applies to `sidebar-main` and `moz-button` internals (`.actions-list`, `part="button"`, `--button-*` variables).
- When a CSS variable or selector "has no effect", check in this order: (1) is it defined in the document where the element lives (Rule 8), (2) does the selector match more than intended or cross a shadow boundary (Rules 9 and 10), (3) was Firefox fully restarted, (4) is the braces/syntax in the file balanced (one stray `}` makes the browser drop the following rule; a doubled `}}` after the first `:root` block was found once).