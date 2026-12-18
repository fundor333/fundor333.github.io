---
title: "Style Guide"
type: page
allpage: true
summary: A listing of all the styles and elements used on this site
---

Inspired by [json.blog's style guide](https://json.blog/style-guide/) and, in turn, [The Frugal Gamer](https://www.thefrugalgamer.net/styleGuide.php), a (not so[^notso]) comprehensive listing of all possible styles and elements on this site.

The site runs the **CyberLavandaTea** theme (v3), in its *cybercore* look: dark only, a violet-black background with two neon hues (lavender and cyan), display headings in *Orbitron*, body text in *Chakra Petch* and every piece of UI furniture in *Share Tech Mono*. On top sits a faint neon grid with CRT scanlines, described [at the bottom of the page](#cybercore-effects).

[^notso]: Actually, this is also not comprehensive. If you find I forgot something ping me and I will fix it

# Heading 1

The display face at its largest, uppercase, with a permanent chromatic-aberration shadow and a short glitch once on load and again on hover. Each heading level has its own voice, not just a smaller size, so the hierarchy reads at a glance.

## Heading 2

Still the display face, one step down and uppercase, prefixed with a `>` prompt and underlined by a lavender→cyan segment. Inside a post it opens a section, so it also works as a divider.

### Heading 3

Switches to the body face, bold, in neon lavender: a sub-section title that stands out from the paragraph without competing with the h2 above it.

#### Heading 4

A mono, uppercase, letter-spaced label in violet-grey, prefixed with a lavender `//`, like a comment tag in a config file.

Headings get an `id` and, on hover, a `¶` anchor link to that section.

And now, for the text content, which is the most important part of the blog.

## Content

### Paragraphs

In a hole in the ground there lived a hobbit. Not a nasty, dirty, wet hole, filled with the ends of worms and an oozy smell, nor yet a dry, bare, sandy hole with nothing in it to sit down on or to eat: it was a hobbit-hole, and that means comfort. It had a perfectly round door like a porthole, painted green, with a shiny yellow brass knob in the exact middle. The door opened on to a tube-shaped hall like a tunnel: a very comfortable tunnel without smoke, with panelled walls, and floors tiled and carpeted, provided with polished chairs, and lots and lots of pegs for hats and coats — the hobbit was fond of visitors. The tunnel wound on and on, going fairly but not quite straight into the side of the hill — The Hill, as all the people for many miles round called it — and many little round doors opened out of it, first on one side and then on another. No going upstairs for the hobbit: bedrooms, bathrooms, cellars, pantries (lots of these), wardrobes (he had whole rooms devoted to clothes), kitchens, dining-rooms, all were on the same floor, and indeed on the same passage.

### Lists

- Unordered List 1
- Unordered List 2
  - Nested list 1
  - Nested list 2

1. Ordered List 1
2. Ordered List 2

List markers look like CLI output, not book-style bullets: a lavender `▸` for unordered lists and zero-padded indices (`01`, `02`…) for ordered ones, both in the mono face.

### Footnotes

Footnote references[^fn] use the same treatment as ordered lists: a lavender, mono, zero-padded number. So the `01` in the text matches the `01` in the footnote list at the bottom of the page.

[^fn]: The footnote list is an `<ol>` too, so it gets the same markers as every other numbered list.

### In-line styles

**Bilbo Baggins:** Good morning!

**Gandalf:** ( *leaning on his staff* ) What do you mean? Do you wish me a good morning, or mean that it is a good morning whether I want it or not; or that you feel good this morning; or that it is a morning to be good on?

This is a [link](https://en.wikipedia.org/wiki/The_Hobbit).

You can also write some `inline code` when you need it: it's cyan, on a faint cyan chip.

### Links

Links are cyan. A [visited link](https://en.wikipedia.org/wiki/The_Hobbit) turns periwinkle, and on hover or keyboard focus every link goes lavender with a soft neon glow. External links open in a new tab and get a `↗` marker.

### Images

A block image is centered inside a `<figure>`; the title, if present, becomes the caption.

![A cup of tea](/img/logo.png "This title line renders as the caption")

An image inside a sentence stays inline, like this ![tiny logo](/img/logo.png "Inline: the title is a tooltip") one, and its title becomes a tooltip instead of a caption.

Images are looked up first next to the post (page bundle), then in `assets/`. JPG, PNG and WebP found there are resized to at most 1600px wide and served in a `<picture>` with AVIF and WebP versions, with `width` and `height` set so the page doesn't jump while loading. SVG, GIF (so animations survive), remote URLs and files in `static/` are output as a plain lazy-loaded `<img>`, unchanged.

To center a raw `<img>` outside a figure, add the `center-img` class.

### Block Styles

#### Quote

> "I wish it need not have happened in my time," said Frodo. "So do I," said Gandalf, "and so do all who live to see such times. But that is not for them to decide. All we have to decide is what to do with the time that is given us."

Blockquotes sit on a lifted panel with a notched corner, a lavender left edge and a lavender wash that fades to the right. There are no separate "note / warning / caution" callout boxes — a quote is a quote.

#### Tables

I don't really use tables much, but here's one anyway. The header row is mono, uppercase and lavender, rows alternate with a faint tint, and the whole thing sits inside a scroll container when it's too wide.

| Column 1  |  Column 2  | Column Blue |
| :-------- | :--------: | ----------: |
| Left Text |  Centered  |       22.50 |

#### Code

Code is also rare on the blog, though it's a big part of my "day life". Here's a bit of Python. Code blocks sit on a lifted panel with a cyan left edge and a notched corner. Syntax highlighting stays inside the two neon hues: keywords are lavender (with a faint glow), strings cyan, function names a lighter cyan, numbers a lighter lavender, comments violet-grey.

```python
from pathlib import Path


def read_calibration(file_path: str) -> list[str]:
    return Path(file_path).read_text().splitlines()


def find_numbers(line: str) -> list[str]:
    return [char for char in line if char.isdigit()]


def combine_first_and_last(numbers: list[str]) -> str:
    if not numbers:
        return "0"
    return numbers[0] + numbers[-1]


def sum_lines(lines: list[str]) -> int:
    return sum(int(line) for line in lines)
```

### Gear lists

The [Uses](/uses/) page doesn't use plain lists: each group of gear comes from a data file and is drawn by a `uses` shortcode, in one of three shapes.

#### Kit

A panel on the left and a numbered spec list on the right, like a camera body and its lenses. The first item is the "body", set in the display face; the others are its accessories. Each one can carry a small lavender tag (`BODY`, `ZOOM`, `EXT`…). The panel can be a product photo, a mosaic of photos, or, when there's nothing to photograph, a big lavender glyph with a mono caption:

{{< uses "fonts" >}}

On narrow screens the panel moves above the list.

#### Chips

For things that don't need a picture: compact pills, with the tag as a prefix.

{{< uses "photo-gadget" >}}

#### Cards

A grid of photo cards where the whole card is the link. On hover the card lifts, its border turns lavender and the photo zooms slightly. A card without a photo shows the item's initial on a faint lavender glow.

All three reuse the same tokens as the rest of the site, so they stay inside the two neon hues. Hover effects only apply with a mouse, and they switch off when the system asks for reduced motion.

### Cybercore effects

The atmosphere is a separate layer on top of the page, and it never catches clicks:

- a neon grid behind everything, with a lavender glow from the top and a cyan one from the bottom;
- CRT scanlines and a vignette, with a rare flicker;
- the glitch on `h1` titles, once on load and again on hover;
- list headings that read like shell prompts (`> RECENT POSTS_`), with a blinking lavender cursor;
- no rounded corners: code blocks, quotes, the table of contents, tags and buttons are cut with a diagonal notch, and the avatar is a hexagon;
- a sticky, translucent navbar with a neon gradient bottom edge, where the current section is `[bracketed]` in lavender.

All of it switches off when the system asks for reduced motion, in forced-colors mode and in print.

### Color Guide

The theme is dark only. Six semantic roles, plus surfaces derived from Content mixed into Background — nothing else in the site chrome. Every text pairing passes WCAG AA, most of them AAA.

| Role                    | Token                | Hex       |
| :---------------------- | :------------------- | :-------- |
| Primary (lavender)      | `--color-primary`    | `#C084FF` |
| Content                 | `--color-content`    | `#ECE8FF` |
| Links (cyan)            | `--color-link`       | `#00F0FF` |
| Visited (periwinkle)    | `--color-visited`    | `#8FA8E8` |
| Background              | `--color-background` | `#0A0612` |
| Inactive                | `--color-inactive`   | `#8E87AD` |
| Surface (derived)       | `--color-surface`    | `#1C1825` |
| Border (derived)        | `--color-border`     | `#2A2633` |
| Surface hover (derived) | `--color-surface-2`  | `#25212E` |

Syntax highlighting palette:

| Token                | Hex       |
| :------------------- | :-------- |
| keyword / operator   | `#C084FF` |
| string               | `#00F0FF` |
| function / class     | `#9FF8FF` |
| number / constant    | `#E0C8FF` |
| comment              | `#8E87AD` |
| error / removed line | `#FF4D6D` |

Type:

| Use                                                         | Family          |
| :---------------------------------------------------------- | :-------------- |
| h1, h2 (uppercase), author name                             | Orbitron        |
| Body text, h3, post titles in lists                         | Chakra Petch    |
| Nav, dates, tags, buttons, code, list markers, footnote refs, h4 | Share Tech Mono |
| "Written by a human" signature                              | Ocean Trace     |
