# Test Checklist

Mark each item **passed / failed / not measured**. Don't call something passed if you didn't measure it.

## Design (by looking at screenshots)
- [ ] The main idea builds two, at most three, sections besides the hero; the other sections aren't forced onto the same metaphor
- [ ] Rival test: the hero and the sections the idea builds can't be moved as-is to a competitor in the same sector
- [ ] The idea doesn't make text hard to read or cover photos; the first screen shows right away what the site is about
- [ ] The rhythm keeps changing after the hero; sections don't all open with the same heading + paragraph + image pattern
- [ ] The page has real photos; its visual material isn't all drawn in code
- [ ] Copy reads like everyday speech; at most two witty or aphorism-like lines
- [ ] Photos are sharp, well cropped, with matching light and colors; nothing distracting in the frame
- [ ] Idea, palette, fonts and hero differ from earlier projects in the sector notes

## Honesty
- [ ] Every verifiable claim comes from the user or is marked as a sample on the page
- [ ] No invented reviews, names, prices or figures that look real
- [ ] The form says what it really does

## Working
- [ ] No horizontal scroll, shifted or overlapping elements at 390, 768, 1024, 1440 and 1920 px (`scrollWidth > clientWidth`)
- [ ] Menu, links, form and error messages work; the menu closes with Esc
- [ ] No console errors or broken images
- [ ] Images below the first screen use `loading="lazy"`; images have `width` / `height`

## Accessibility and SEO
- [ ] Text contrast at least 4.5:1 (3:1 for large headings)
- [ ] On mobile, links and buttons are at least 44 px tall (except links inside paragraphs)
- [ ] Keyboard navigation works with visible focus; form fields have `label`, images have `alt`
- [ ] With `prefers-reduced-motion` on, all content still shows
- [ ] One `h1`, headings in order, a meaningful `title` and meta description
