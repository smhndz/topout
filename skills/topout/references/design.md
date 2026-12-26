# Brand and screens

The usual generated look is recognisable at once: a purple gradient, equal rounded cards, emoji as icons, a centred headline that fits any product. Aim for a screen that only this business could have. If the user described a look, follow it, even where it breaks a rule here.

## 1. Direction

Write `docs/BRAND.md`, short:

- **What it is**, for whom, in one plain sentence.
- **Character:** two or three concrete words. "Clean", "modern", "premium" and "minimal" say nothing.
- **World:** the place and materials of this business. A grill house has smoke, steel, butcher paper and order tickets. Colours and shapes come from there.
- **One signature detail**, used in few places.
- **First idea I dropped:** name the look you would give any business of this kind, and what you do instead.

## 2. Colour, type, space

- One neutral ramp for background, surfaces, lines and text, and one accent for the main action or the selected item. Red, green and amber only carry meaning.
- Avoid the common defaults unless the business asks for them: violet to blue, cream with terracotta, near black with one acid colour, a gradient in text, coloured glows.
- Work screens used for hours, such as a kitchen or a cash desk, stay neutral and large. The public page can carry more colour.
- Text contrast at least 4.5 to 1.
- One typeface, or two that differ clearly. Pick it for the character, with real weights for every language used. Host the font files with the app. A few sizes, two or three weights, sentence case, aligned digits in tables.
- A 4 px grid. Less space inside a group than between groups. Rows of one list share one height.

## 3. Logo

Large companies use simple marks: one idea, few shapes, one colour, readable at the size of a browser tab.

1. Write down three ideas that differ in kind: a letter changed by something from the business, an object reduced to a few shapes, and a sign for what the business does, such as a path, a stack or a meeting point.
2. Drop what every competitor uses. For a restaurant that is a fork, a chef's hat or a flame. Drop anything close to a known company's mark.
3. Draw the best one as SVG on a 64 grid: at most four shapes, one line width, round numbers for coordinates, solid fill. No gradient, shadow, sparkle or text inside the mark.
4. Look at it at 16, 32 and 200 px, in black on white and white on black. If it is unclear at 16, remove a shape.
5. Save `mark.svg`, `logo.svg` with the name beside it, and a favicon. In `logo.svg` the name is outlines, or the page sets it as real text in the brand font. An SVG used as an image cannot load the font.

Tell the user it is a starting point and that nobody searched trademark registers.

## 4. Screens

- Start with the screen people use most, not the landing page.
- Each role has its own menu and its own first page. Before the first screen, write in `docs/BUILD.md` for every role: what they open the system for, what waits for them on the first page, the menu in their order and words, and what they never see. Someone who runs things starts from work: unanswered questions, orders to approve, what is late. A customer starts from what concerns them.
- One menu for everybody, with a few extra buttons for staff, is the lazy version. If two roles have the same menu, there must be a reason. Someone who holds two roles, such as a manager who is also a customer, reaches the personal part from one clearly named item.
- People who manage see at the top of every page which role they are in and which part they look after.
- Every screen has one main thing. Make it clearly the largest. Avoid rows of equal cards.
- Phones first for customers. Touch targets at least 44 px. No sideways scrolling.
- Line icons from one set. No emoji as icons.
- Words: say what happens. "Send to kitchen", not "Submit". An error says what went wrong and what to do. No hype, no exclamation marks.
- Never invent customers, reviews, ratings or numbers. Seed data is marked as sample data in the handover.
- Pictures: use the user's own. Without them, use drawn shapes or type, and leave a named place for photos.
- Keyboard focus is visible, fields have labels, colour is never the only sign.

## 5. Arabic and other right-to-left languages

- `lang` and `dir="rtl"` on the root, and logical CSS such as `margin-inline-start` everywhere.
- A typeface drawn for the script. No letter spacing, no italics. Line height 1.6 or more for text.
- Mirror arrows, not clocks, ticks or logos. Wrap numbers, prices, codes and foreign names in `<bdi>`.
- Phone, email and code fields stay left to right.
- One kind of digits everywhere, and `،` and `؟` in the text.

## 6. Being found

For public pages only. Send work screens `noindex`.

- The content is in the HTML the server sends.
- One `h1`, a title and a description that belong to that page, a canonical address, `robots.txt` and `sitemap.xml`.
- Structured data that is true, such as `Restaurant` with real opening hours. Leave out what you do not know, and never add ratings.
- `hreflang` if there are several languages.
- Images with a width, a height, a description and a modern format. Aim for the main content within 2.5 seconds on a phone.

## 7. Check

Run `prove.py look`. It finds common marks in the code, not whether the design is good. Then look at the screens and ask: with the logo covered, could this be another business? If yes, change the largest thing on the screen.
