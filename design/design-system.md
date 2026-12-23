# Design system

![Documented brand palette swatches](../assets/palette.svg)

The source describes blue and navy as the primary palette with amber accents. The team's rationale was visual trust and clear hierarchy for recruitment workflows. The swatch is newly drawn from the documented exact values, not a screenshot.

| Token | Value | Intended role |
|---|---|---|
| Deep blue | `#1D4E9E` | Primary palette, interactive content |
| Dark navy | `#122C5D` | Primary palette, navigation and hierarchy |
| Amber | `#F4A42C` | Accent and call-to-action emphasis |

The typography is Inter (Regular through Bold). Layout uses an 8px spacing grid and 24px screen padding. Named styles also include text dark/mid/light, border and success, but their exact values were not recorded in recovered text. They are intentionally absent from [tokens.json](tokens.json).

## Component library

The report states 12 main Figma components. Eight explicit component names were identified:

- `HF/Button/Primary`, `HF/Button/Secondary`
- `HF/Input/Field`
- `HF/Card/JobCard`, `HF/Card/Metric`
- `HF/Nav/TopBar`, `HF/Nav/BottomBar`
- `HF/Badge/Status`

These components support reuse across all screens. Auto Layout and shared colour/text styles are documented; any missing variants, precise dimensions, and unlisted component names are not reconstructed as originals.

## Accessibility

Contrast calculations for the three documented colors and white are included in the [validation checklist](../tests/validate.py). Dark navy text on amber and white text on the two blues are suitable high-contrast example pairings. The full prototype's text sizes, accessibility, interaction states and contrast compliance were not independently verified.
