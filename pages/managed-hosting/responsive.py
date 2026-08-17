"""Responsive layer for xcloud-managed-hosting.html.

The page is a pixel-exact reproduction of a fixed 1600px Figma frame, and that
must stay true: every rule here lives inside a media query, so at >=1600px the
computed layout is byte-for-byte what the numeric harness verified.

Layout and type below 1600 follow the mobile variant, Figma node 731:86719
(375 x 8376) — LAYOUT AND FONT SIZE ONLY.  That frame is a light-theme page for
a different product, so not one colour is taken from it; every colour here is
the dark-theme token the desktop page already uses.

Breakpoints
    <=1599   fluid desktop — the 1200 column becomes 100% - 2*gutter
    <=1024   tablet        — multi-column grids halve, nav collapses to a burger
    <= 767   mobile        — single column, 375-frame type scale

Gutter follows the reference's proportions: 200 -> 40 -> 24 -> 16.
"""

CSS = """/* ═══ 12. Responsive ═══════════════════════════════════════════════════ */
/* Reference: Figma 731:86719 (375 × 8376) — layout + type scale only.
   Every rule is inside a media query so the ≥1600px reproduction is untouched. */
:root { --gutter: 200px; }

/* ── Fluid desktop ─────────────────────────────────────────────────────── */
@media (max-width: 1599px) {
  :root { --gutter: 40px; }

  /* Shell: the frame stops being a fixed 1600 box and the page grows with content. */
  .page  { min-width: 0; width: 100%; height: auto; }
  .stack { width: 100%; }
  /* The two page hairlines are a 1200px-column artefact; once the column is
     fluid they no longer line up with anything, so they are retired. */
  .page__grid { display: none; }

  .mid { width: 100%; padding-left: var(--gutter); padding-right: var(--gutter); gap: 96px; }
  .mid > * { width: 100%; max-width: 100%; }
  /* Full-bleed sections escape the gutter with margins rather than 100vw, so
     they can never add the scrollbar's width to the document.
     align-self:stretch is load-bearing: .mid is a COLUMN flex container with
     align-items:flex-start, so on a flex item `width:auto` is shrink-to-fit,
     not fill — without stretch these sections collapse to their content width.
     With stretch the used width is (column - margins) = column + 2*gutter,
     i.e. exactly the viewport. */
  .mid > .bleed,
  .mid > .features--bleed,
  .mid > .intg--bleed { align-self: stretch; width: auto; max-width: none;
                        margin-left: calc(-1 * var(--gutter));
                        margin-right: calc(-1 * var(--gutter)); }

  /* Navbar */
  .navbar__inner { width: 100%; padding: 0 var(--gutter); border-left: 0; border-right: 0; }
  .navbar__menu { gap: var(--spacing-xxs); }

  /* Section headings: the fixed head/body widths were measured for the 1200 column. */
  .sec-head__title, .sec-head__body p { width: 100% !important; max-width: 100%; }
  .sec-head__title { height: auto !important; }
  .sec-head__title > .ttl { white-space: normal; }
  .sec-head { height: auto !important; }

  /* Testimonials: the wall keeps its clipped-column look, just shorter. */
  .tst { width: 100%; height: auto; }
  .tst__head { position: static; width: 100%; height: auto; }
  .tst__head h2, .tst__head p { width: 100%; height: auto; }
  .tst__wall { position: relative; top: 0; width: 100%; height: 1000px; margin-top: 48px; }
  .tst__col { position: relative; left: 0 !important; width: auto; height: auto;
              flex: 1 1 0; min-width: 0;
              display: flex; flex-direction: column; gap: var(--spacing-md); }
  .tst__wall { display: flex; gap: var(--spacing-md); }
  /* Card tops/heights are inline styles computed for a 389px column; once the
     column is fluid the text reflows, so they have to be released. */
  .tcard { position: relative !important; top: auto !important; height: auto !important;
           width: 100%; }
  .tst__fade-t, .tst__fade-b { width: 100%; left: 0; }
  .tst__fade-b { top: auto; bottom: 0; }

  /* CTA band + footer stop being absolutely positioned inside a 1600 box. */
  .band { width: 100%; height: auto; padding: 120px var(--gutter) 0; }
  .band__rule { display: none; }
  .support { position: relative; left: auto; top: auto; width: 100%; height: 536px; }
  .footer { position: relative; left: auto; top: auto; width: 100%; height: auto;
            margin-top: 120px; }
  .fcards { flex-wrap: wrap; }
  .fcard  { width: 50%; flex: 1 0 50%; }
  .fbody  { height: auto; }
  .fnews  { width: 100%; flex-wrap: wrap; height: auto; }
  .fnews__r { width: 100%; }
  .fcols  { width: 100%; height: auto; flex-wrap: wrap; }
  .fcol   { width: 50%; flex: 1 0 50%; height: auto; }
  .fcol__grp, .fitem { width: 100%; }
  .faddr  { width: 100%; height: auto; flex-wrap: wrap; }
  .faddr__l, .faddr__r { width: 100%; height: auto; }
  .fbar   { width: 100%; }
  .fbar > div { width: 50%; height: auto; }
}

/* ── Tablet ────────────────────────────────────────────────────────────── */
@media (max-width: 1024px) {
  :root { --gutter: 24px; }
  .mid { gap: 80px; }

  /* Nav collapses to the burger disclosure (Figma Navbar/Mobile 731:86722). */
  .navbar { height: 68px; }
  .navbar__inner { padding: 0 var(--gutter); }
  .navbar__burger { display: flex; align-items: center; justify-content: center;
                    width: 20px; height: 20px; flex: none; cursor: pointer; margin-left: auto; }
  /* At <=767 common.CSS_NAVBAR lays the bar out with a gap and pushes the
     brand with margin-right:auto, so the burger must stop claiming the slack. */
  @media (max-width: 767px) { .navbar__burger { margin-left: 0; } }
  .navbar__burger svg { width: 100%; height: 100%; }
  .navbar__menu { position: absolute; left: 0; top: 68px; width: 100%;
                  flex-direction: column; align-items: stretch; gap: 0;
                  padding: var(--spacing-xs) var(--gutter) var(--spacing-md);
                  background: var(--color-surface-old-surface-dark-primary);
                  border-bottom: 1px solid var(--color-border-old-border-tertiary);
                  display: none; }
  .navbar--open .navbar__menu { display: flex; }
  .menu-item { justify-content: space-between; padding: 12px 0; }
  .navbar .btn--old { margin-left: auto; }   /* neutralised at <=767, see CSS_NAVBAR */

  .tst__wall { height: 800px; }
  .tst__col:nth-child(3) { display: none; }

  .fcards { flex-wrap: wrap; }
  .fcard  { width: 50%; flex: 1 0 calc(50% - 1px); }
}

/* ── Mobile — Figma 731:86719, 375 frame / 343 column / 16px gutters ────── */
@media (max-width: 767px) {
  :root { --gutter: 16px; }
  .mid { gap: 64px; }

  /* Type scale from the reference: text-heading-small 32/1.2/-3%. */
  .t-plain, .t-serif { font-size: 32px; line-height: 1.2; letter-spacing: -0.96px; }
  .sec-head { gap: var(--spacing-sm); }
  .sec-head__body p { font-size: var(--typography-size-text-paragraph-medium); }

  /* One testimonial column, shorter wall. */
  .tst__wall { height: 600px; }
  .tst__col:nth-child(2) { display: none; }
  .tst__head h2 { font-size: 32px; line-height: 1.2; }

  /* Support CTA: the 909px arc illustration cannot survive 375px — the copy
     carries the section, exactly as the reference's CTA blocks do. */
  .band { padding-top: 64px; }
  .support { height: auto; padding: 48px var(--spacing-lg); }
  .support__art { display: none; }
  .support__copy { position: relative; left: auto; top: auto; transform: none;
                   width: 100%; gap: var(--spacing-lg); }
  .support__copy h2 { font-size: 32px; line-height: 1.2; }
  .support__copy p { width: 100%; }
  .support__btns { flex-wrap: wrap; justify-content: center; }

  /* Footer: everything to one column. */
  .footer { margin-top: 64px; }
  .fcard  { width: 100%; flex: 1 0 100%; height: auto; }
  .fnews  { padding: var(--spacing-lg); }
  .fnews__l .logo { width: 92.25px; }
  .fcol   { width: 100%; flex: 1 0 100%; }
  .faddr__l, .faddr__r { border-right: 0; }
  .faddr__l { padding: var(--spacing-lg); }
  .fsocial { width: 50%; }
  .fbar   { flex-wrap: wrap; }
  .fbar > div { width: 100%; }
  .fbar p { padding: var(--spacing-md) var(--spacing-lg); }
}
"""

# Burger is invisible until the tablet breakpoint turns it on.
BASE_CSS = """.navbar__burger { display: none; background: none; border: 0; padding: 0;
                 color: var(--color-icon-icon-secondary-inverse); }
"""

SCRIPT = """  // Mobile nav disclosure (Figma Navbar/Mobile 731:86722)
  var burger = document.querySelector('.navbar__burger');
  if (burger) {
    var bar = burger.closest('.navbar');
    burger.addEventListener('click', function () {
      var open = bar.classList.toggle('navbar--open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
    // Collapse when the viewport grows back past the breakpoint.
    window.addEventListener('resize', function () {
      if (window.innerWidth > 1024 && bar.classList.contains('navbar--open')) {
        bar.classList.remove('navbar--open');
        burger.setAttribute('aria-expanded', 'false');
        burger.setAttribute('aria-label', 'Open menu');
      }
    });
  }"""
