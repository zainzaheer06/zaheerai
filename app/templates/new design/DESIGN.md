# Design System Specification: The Analytic Sentinel

This design system is engineered to transform high-density CCTV data into an authoritative, calm, and premium enterprise experience. It rejects the "default SaaS" look in favor of an editorial-grade interface that feels like a high-end physical dashboard—precise, layered, and profoundly professional.

## 1. Creative North Star: The Digital Curator
The design system operates on the principle of **The Digital Curator**. Unlike standard dashboards that clutter the screen with grids and borders, this system treats data as a curated exhibit. We achieve "Modern Enterprise" through:
*   **Intentional Asymmetry:** Using whitespace as a structural element rather than a "gap."
*   **Tonal Depth:** Replacing harsh lines with sophisticated, layered surface shifts.
*   **Technical Elegance:** Balancing the geometric warmth of 'DM Sans' with the brutalist precision of 'IBM Plex Mono.'

---

## 2. Color & Surface Architecture

The palette transitions from deep, authoritative teals to ethereal, airy backgrounds. To maintain a premium feel, we strictly follow these atmospheric rules:

### The "No-Line" Rule
**Prohibit 1px solid borders for sectioning.** Boundaries must be defined through background color shifts. A `surface-container-low` section sitting on a `surface` background creates a clear, sophisticated edge without the visual noise of a stroke.

### Surface Hierarchy & Nesting
Treat the UI as a series of physical layers—stacked sheets of fine paper.
*   **Base:** `surface` (#f8f9ff)
*   **Navigation/Sidebar:** `surface-container-low` (#eff4ff)
*   **Primary Workcards:** `surface-container-lowest` (#ffffff)
*   **Contextual Overlays:** `surface-container-highest` (#d3e4fe)

### The Glass & Gradient Rule
To move beyond "out-of-the-box" UI, use **Glassmorphism** for floating elements (e.g., video player controls, floating action bars). 
*   **Formula:** `surface` color at 70% opacity + `backdrop-blur: 12px`.
*   **Signature Texture:** Main CTAs should use a subtle linear gradient from `primary` (#005c55) to `primary_container` (#0f766e) at a 135° angle to provide a "lit from within" professional polish.

---

## 3. Typography: The Voice of Authority

The interplay between geometric headings and technical body type creates a "Consultant-meets-Engineer" tone.

| Role | Token | Font Family | Size | Case/Weight |
| :--- | :--- | :--- | :--- | :--- |
| **Hero Metric** | `display-lg` | Plus Jakarta Sans* | 3.5rem | Bold |
| **Section Head** | `headline-sm` | Plus Jakarta Sans* | 1.5rem | Medium |
| **Data Label** | `label-md` | Inter* | 0.75rem | Medium, All Caps |
| **Technical Data**| `body-md` | IBM Plex Mono | 0.875rem | Regular |

*\*Note: DM Sans/Inter is mapped to our Plus Jakarta Sans/Inter equivalents for maximum geometric clarity.*

---

## 4. Elevation & Depth: Tonal Layering

We avoid traditional "shadow-heavy" UI. Depth is achieved through **Tonal Layering.**

*   **The Layering Principle:** Place a `surface-container-lowest` card on a `surface-container-low` section. This creates a soft, natural lift without the "dirty" look of grey shadows.
*   **Ambient Shadows:** For floating modals, use an extra-diffused shadow: `0 12px 32px rgba(11, 28, 48, 0.06)`. The tint is derived from `on-surface`, ensuring the shadow feels like part of the environment.
*   **The "Ghost Border" Fallback:** If a border is required for accessibility, use the `outline-variant` token at **15% opacity**. 100% opaque, high-contrast borders are strictly forbidden.

---

## 5. Component Logic

### Buttons: The Weighted Action
*   **Primary:** Gradient-filled (`primary` to `primary_container`), 12px (`xl`) radius. Text: `label-md` in `on_primary`.
*   **Secondary:** Ghost style. No background, `outline-variant` at 20% opacity. 
*   **Tertiary:** Text-only with a subtle teal hover state from `primary_fixed`.

### Analytics Cards
*   **Rule:** Forbid divider lines. Use `spacing-6` (1.5rem) as a vertical gutter to separate the metric from the graph.
*   **Background:** Always `surface-container-lowest` (#ffffff) to make them "pop" against the `surface` background.

### Input Fields: The Subtle Tray
*   **Default:** `surface-container-low` background, no border.
*   **Active:** 1px border using `primary` and a 4px "glow" shadow using `primary_fixed_dim` at 30% opacity.

### CCTV Status Chips
*   **Success:** `primary_fixed` background with `on_primary_fixed` text.
*   **Critical:** `error_container` background with `on_error_container` text.
*   **Style:** Pill-shaped (`full` roundedness), low-saturation backgrounds only.

---

## 6. Do’s and Don’ts

### Do
*   **Do** use `IBM Plex Mono` for all timestamps, object counts, and currency. It implies mathematical precision.
*   **Do** use asymmetrical layouts for dashboards (e.g., a wide 8-column main view and a 4-column "Insights" side panel).
*   **Do** leverage "Negative Space" as a grouping tool. If two elements are related, use `spacing-2`; if not, use `spacing-8`.

### Don't
*   **Don't** use pure black (#000) for text. Always use `on_surface` (#0b1c30).
*   **Don't** use purple, pink, or overly vibrant gradients. We are building for the boardroom, not a gaming app.
*   **Don't** use borders to separate list items. Use a background shift of 2% on hover to indicate interactivity.