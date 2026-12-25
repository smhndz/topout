# Motion

Follow the user's answer.

**None:** colour changes on hover and focus. Nothing else.

**Small touches:** motion that explains something.
- A menu opens from its button. A new order slides into its place. A changed total counts to its new value.
- 120 to 250 ms, one easing curve. Animate `transform` and `opacity` only, and name the properties.
- At most one entrance on page load. Not every section fading up, no floating shapes, no pulsing.

**A page that moves as you scroll:** for the public page only, never for work screens.
- Write the story first, three to six scenes, one line each, from how the business really works. The last scene lands on the action, such as ordering or booking.
- A tall section holds a `position: sticky` stage of one screen height. One value, the eased scroll position, drives everything, so scrolling back plays it in reverse.
- Slow down where people read. One idea and one large line per scene. Text never lies on top of the subject.
- Draw with SVG, canvas or CSS. Do not scrub a `<video>` by setting its time, it stutters.
- The text is in the HTML, so the page works without JavaScript and can be found by search engines.
- Check every scene at 390 px wide.

**Always:** under `prefers-reduced-motion: reduce`, show the end state without movement. Nothing important appears only through motion. Add a library only if CSS and a small script cannot do it.
