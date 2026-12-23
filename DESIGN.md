---
name: Deck Evaluation Form
description: Commander deck evaluation results set as a racing form's past-performance page.
colors:
  paper: "#f1f0ec"
  paper-shade: "#e7e5df"
  ink: "#121212"
  ink-soft: "#4f4d48"
  ink-faint: "#74716a"
  dot-rule: "#9b988f"
  rail-red: "#c8312b"
  post-red: "#d3302b"
  post-white: "#ffffff"
  post-blue: "#1f5fae"
  post-yellow: "#e9c43b"
  post-green: "#2e7d46"
typography:
  masthead:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "56px"
    fontWeight: 800
    lineHeight: 0.9
    letterSpacing: "-0.01em"
  figure:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "66px"
    fontWeight: 800
    lineHeight: 1
    fontFeature: "tnum"
  headline:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "30px"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "-0.005em"
  title:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "25px"
    fontWeight: 800
    lineHeight: 1.05
  subhead:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "21px"
    fontWeight: 800
    lineHeight: 1.1
  body:
    fontFamily: "Source Serif 4, Georgia, serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.55
  note:
    fontFamily: "Source Serif 4, Georgia, serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.45
  data:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "16px"
    fontWeight: 500
    lineHeight: 1.3
    fontFeature: "tnum"
  nav:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "14px"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "0.05em"
  label:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "12px"
    fontWeight: 700
    letterSpacing: "0.06em"
spacing:
  cell: "12px"
  row: "8px"
  block: "22px"
  section: "34px"
  gutter: "44px"
  page: "56px"
components:
  saddle-cloth:
    backgroundColor: "{colors.post-red}"
    textColor: "{colors.post-white}"
    typography: "{typography.headline}"
    size: "52px"
  run-line:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-soft}"
    typography: "{typography.data}"
    padding: "4px 12px 4px 0"
  run-line-pick:
    textColor: "{colors.ink}"
  section-strip:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
    padding: "9px 0 7px"
  button-copy:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    padding: "5px 10px"
  button-copy-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  code-block:
    backgroundColor: "{colors.paper-shade}"
    textColor: "{colors.ink}"
    typography: "{typography.data}"
    padding: "10px 14px"
---

# Design System: Deck Evaluation Form

## Overview

**Creative North Star: "The Past-Performance Page"**

Each deck is a numbered entry on a racing form, and its packages (current, binder only, with buying) are its run lines. The page reads like newsprint set by a handicapper: gray-white paper, black ink, heavy horizontal rules, and dense condensed columns of tabular figures that a practiced eye scans down rather than across. A verdict sits at the right of every entry head, the way a form prints its pick.

The world is grounded, not decorative. Structure comes from rules of different weights, never from boxes, cards or fills. Color is rationed: it lives only in the saddle-cloth number squares (post-position red, white, blue, yellow, green) and in one red rail rule that marks the live section and focus. Everything else is ink on paper. The page refuses the analytics-dashboard default: no stat tiles, no bar charts, no gradient badges, no rounded cards.

Two voices share the page. Barlow Condensed sets every number, label, heading and the masthead, always uppercase where it labels and always tabular where it counts. Source Serif 4 carries the reading prose, the keys and the notes, so explanation never looks like data.

**Key Characteristics:**
- Newsprint paper and black ink, with color only in saddle cloths and the red rail.
- A rule hierarchy (6px, 3px, 2px, 1.5px, 1px dotted) does all the structuring.
- Condensed uppercase labels and tabular figures in tight columns.
- Serif prose for anything meant to be read as sentences.
- Square corners everywhere; no shadows that lift anything off the page.

## Colors

Newsprint and ink, with the post-position colors of a starting gate as the only hues.

### Primary
- **Ink** (#121212): All text, every heavy rule, the filled swap box, the pick marker and the hover fill of the copy button.
- **Rail Red** (#c8312b): The active section underline in the strip, link underline on hover, summary hover and the focus outline. One red, used as a signal, never as a fill.

### Neutral
- **Newsprint** (#f1f0ec): The page ground and the sticky strip background.
- **Newsprint Shade** (#e7e5df): Inline code and the import list block; the only tonal step.
- **Soft Ink** (#4f4d48): Secondary text: notes, keys, commander names, gains, column heads.
- **Faint Ink** (#74716a): The arrow and "before" figure in the glance number, and the scrollbar thumb. Large type only.
- **Dot Rule** (#9b988f): Dotted row rules, resting link underlines, empty pick markers.

### Post-position colors
- **Post Red** (#d3302b), **Post White** (#ffffff, with a 1.5px ink inset edge), **Post Blue** (#1f5fae), **Post Yellow** (#e9c43b, ink numeral), **Post Green** (#2e7d46): Saddle-cloth squares for entries 1 to 5, in that order, white numerals except on white and yellow.

### Named Rules
**The Saddle Cloth Rule.** Post-position colors appear only inside the numbered entry squares, in gate order. They never tint a table, a row, a chart or a verdict.

**The One Red Rule.** Rail Red marks where you are (active section, hover, focus) and nothing else. If red appears on a number, it is wrong.

## Typography

**Data Font:** Barlow Condensed (Arial Narrow, sans-serif), self-hosted at 500 to 800. Narrow, upright and loud at heavy weights; built for columns.
**Reading Font:** Source Serif 4 (Georgia, serif), self-hosted variable roman and italic. Calm, bookish, for sentences.

### Hierarchy
- **Masthead** (800, 56px, line-height 0.9, -0.01em, uppercase): The page title, once, over the 6px rule. Drops to 40px under 1000px.
- **Figure** (800, 66px, line-height 1, tabular): The single headline number in the glance column.
- **Headline** (800, 30px, line-height 1, uppercase): Section openers. The saddle-cloth numeral uses the same weight at 32px.
- **Title** (800, 25px, line-height 1.05, uppercase): Entry names.
- **Subhead** (800, 21px, uppercase, 3px rule beneath): Glance and split-column heads; 18px with a 2px rule inside full entries. Layer heads in the method section sit at 20px.
- **Body** (400, 17px, line-height 1.55, measure 68ch): Prose; the lede is 18px at 66ch.
- **Note** (400, 14px, line-height 1.45): Keys, hints and fact descriptions in Soft Ink.
- **Data** (500, 16px, line-height 1.3, tabular): Every table cell. Row heads 700 uppercase; the picked line 800.
- **Nav** (700, 14px, 0.05em, uppercase): Section strip links. Verdict calls and inline bold labels use the same family at 15 to 17px, 700 to 800.
- **Label** (700, 12px, 0.06em, uppercase): Table column heads in Soft Ink. The copy button uses 13px.

### Named Rules
**The Two Voices Rule.** Numbers, labels and headings are Barlow Condensed; sentences are Source Serif 4. A number set in serif or a paragraph set in condensed breaks the page.

**The Tabular Figures Rule.** Every column of figures uses tabular numerals and right alignment, so decimals line up down a run line.

## Layout

A single centered column (max-width 1320px, 56px side padding, 22px under 1000px). The first viewport is a two-column board: entries on the left and a 340px glance column on the right (44px gap), the glance sticky at 58px with a 1.5px ink rule on its left. Paired content (swaps and measures, blind spots, open decisions) uses two equal or 1.2 to 1 columns at the same 44px gap; the method section uses three columns divided by dotted rules. Everything stacks to one column under 1000px, and wide tables scroll horizontally inside a wrapper rather than reflow.

Sections open with 34px of top space and a race-header opener: heading at left, a short Soft Ink descriptor at right, both on a 3px ink rule. Density is high: table cells pad 4px vertical and 12px trailing, fact rows 8px, list lines 8px. Run-line columns are fixed widths (142px package, 96px figures, 84px cost) so entries line up down the board, and only the first entry on the board shows the column heads.

The masthead sits over a 6px rule; a sticky section strip on a 1.5px rule follows; the footer closes on another 6px rule.

## Elevation & Depth

Flat. Nothing is lifted, layered or blurred; depth comes only from rule weight and the one tonal step (Newsprint Shade).

**Shadow Vocabulary:**
- `inset 0 0 0 1.5px #121212`: A drawn ink edge on the white saddle cloth and the swap box. It is a border, not a shadow.
- `inset 0 0 0 1.5px #9b988f`: The empty pick marker.

### Named Rules
**The Rule Weight Rule.** Hierarchy is carried by rule weight: 6px closes the page (masthead and footer), 3px opens a section or a subhead, 2px opens an entry, 1.5px sits under column heads and the strip, 1px dotted separates rows. Never add a box or a drop shadow to separate content.

## Shapes

Square everywhere: no border radius on any element. Saddle cloths are exact squares (52px, 44px under 1000px), the pick marker a 9px square, the swap box a 13px square. Borders are horizontal rules; the only vertical lines are the glance column's left rule and the dotted dividers between method layers.

## Components

### Saddle Cloth
The signature mark: a solid square carrying the entry's post number. 52px square, numeral in Barlow Condensed 800 at 32px, centered. Colors follow gate order (red, white with ink edge, blue, yellow with ink numeral, green). Decorative (`aria-hidden`), since the entry name carries the meaning.

### Entry Head
A three-part grid on a 2px ink rule: saddle cloth (52px), the entry name in Title type with the commander in Soft Ink beside it, and the call at right: the verdict in 800 uppercase over a one-line reason in Soft Ink. Under 1000px the call drops below the name.

### Run Line Table
The package rows for one entry. Data type, tabular, dotted row rules, column heads in Label type over a 1.5px ink rule. Each row starts with a 9px pick marker; the picked package fills the marker with ink and sets the whole row in 800 Ink, while the other rows keep gains in Soft Ink. The note column is Soft Ink with 18px leading space. The full entry adds median, stress and bracket columns.

### Section Opener
Headline type at left, descriptor at right in 600 uppercase Soft Ink, baseline-aligned on a 3px ink rule.

### Section Strip
A sticky bar of Nav links on Newsprint over a 1.5px ink rule, scrolling sideways without a scrollbar when narrow. Each link carries a 3px transparent underline: Dot Rule on hover, Rail Red when its section is in view.

### Glance Facts
A definition list of large figures: the figure in 800 at 22px (92px column) beside a Note description, each row on a dotted rule.

### Swap Table and Boxes
Out, In (bold), From (Soft Ink, bold Ink when bought), role and figures, then centered 13px square boxes per package: ink-filled when the swap is in that package, empty with an ink edge otherwise, each with a screen-reader yes or no.

### Copy Button
The only button. Transparent with a 1.5px ink border, Label type at 13px, 5px by 10px padding. Hover fills Ink with Newsprint text (160ms ease-out); active nudges down 1px; focus shows the 2px Rail Red outline at 2px offset. On click the label reads "Copied" for 1.8 seconds.

### Import List
A `details` row between dotted rules with an uppercase condensed summary that turns Rail Red on hover; open, it shows the list in a Newsprint Shade block (Data type at 15px, max 300px tall, scrolling).

## Do's and Don'ts

### Do:
- **Do** separate content with rules of the established weights (6px, 3px, 2px, 1.5px, 1px dotted) on Newsprint (#f1f0ec).
- **Do** set every figure in Barlow Condensed with tabular numerals, right aligned.
- **Do** set prose, keys and notes in Source Serif 4, with prose held to 68ch.
- **Do** mark the chosen package with the filled ink pick marker and an 800-weight row.
- **Do** keep Rail Red (#c8312b) for the active strip link, hover underlines and the 2px focus outline.
- **Do** number entries with saddle cloths in gate order and keep them square.

### Don't:
- **Don't** use stat tiles, bar charts, cards or tinted panels; this is a form, not a dashboard.
- **Don't** put post-position colors anywhere but the saddle cloths.
- **Don't** round any corner or add a drop shadow.
- **Don't** set numbers in the serif or paragraphs in the condensed face.
- **Don't** use Faint Ink (#74716a) for small text; it is for large figures only.
- **Don't** add a second accent color; red is the only hue outside the saddle cloths.
