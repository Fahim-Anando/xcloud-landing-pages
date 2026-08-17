"""Features — Figma 1457:113944 (1600×1111, full-bleed).

Body of the section is the same component-instance set as node 1457:106001 on the
sibling WordPress page, so the CSS / markup / copy below are a verbatim lift out of
build.py.  Only the wrapper differs: this frame is 1600 wide and sits at page x=0,
i.e. it breaks out of the 1200px `.mid` column.
"""
from common import svg, img, data_uri, E, btn_primary, section_head

# ── Content data — character-identical to build.py's FEATURE_TABS / MEGA /
#    FEATURE_BENTO, re-verified against get_design_context on 1457:113944.
#    Whitespace oddities below are intentional (Figma reports whitespace-pre):
#    the double space in "NGINX  FastCGI Caching", the trailing space after
#    "bypassing PHP processing. ", and the double space before "performance.".
FEATURE_TABS = [("1baf98d2cf11141929a869a9730fe816e13b0b60.svg", "Performance", False, "1457:113953"),
                ("d7fda44bb67cb9bcb2db40a260caebe6bf6fad2e.svg", "Server Management", False, "1457:113969"),
                ("181e62809fa0c611d08060bd5816dd76cdd3a9dc.svg", "Site Management", True, "1457:113983"),
                (None, "Security", False, "1457:113999")]

MEGA = [("1457:114021", "NGINX LEMP Stack",
         "xCloud automatically installs a highly efficient LEMP Stack, optimized with PHP-FPM for superior performance."),
        ("1457:114027", "OLS Stack",
         "Experience a fully integrated OpenLightSpeed stack, meticulously prepared and ready to host websites seamlessly, ensuring optimal speed and reliability.")]

FEATURE_BENTO = [
    ("1457:114034", "NGINX&nbsp; FastCGI Caching",
     "Boost your WordPress site&rsquo;s performance effortlessly. With just one click, activate full-page NGINX FastCGI caching and serve pages at lightning speed, bypassing PHP processing. "),
    ("1457:114035", "Object Caching",
     "You can handle more visitors without slowing down and clear the cache directly from xCloud using Redis Object caching."),
    ("1457:114036", "1-Click NGINX Configuration",
     "Configure Rocket-NGINX for WP Rocket, Standard WP NGINX for WP Super Cache, W3 Total Cache easily. These plugins can optimize caching &amp; enhance&nbsp; performance."),
]


CSS = """/* ═══ Features (1457:113944) ═══════════════════════════════════════════ */
/* Shared section-heading scaffolding — lifted verbatim from build.py's PAGE_CSS.
   Declarations are byte-identical to the sibling page, so re-emitting them from
   another section module (or hoisting them centrally) is a no-op. */
/* .sec-head / .t-plain / .t-serif live in common.CSS_SECTION_HEAD */

/* Figma gives the serif run the same -3% tracking as the Inter runs; build.py's
   global .t-serif omits it, so scope the correction to this page's headings. */
.features--bleed .t-serif { letter-spacing: -1.08px; }

/* Section wrapper.  1457:113944 is 1600 wide at page x=0: it lives in the 1200px
   `.mid` flex column but pulls itself back out to the full frame width.  Nothing
   inside actually bleeds — the header is stretched to 1600 and centre-aligned, and
   1600/2 == the centre of the 200…1400 column, so the render is identical to a
   centred 1200 column. */
.features { display: flex; flex-direction: column; gap: 48px; align-items: center; width: 1200px; height: 1120px; }
.features--bleed { width: 1600px; height: 1111px; margin-left: -200px; flex: none; }
.features__body { display: flex; flex-direction: column; align-items: center; gap: 48px; width: 100%; height: 791px; flex: none; }
/* header (1457:113945) stretches to the full 1600; the body (1457:113951) stays
   on the 1200 column and is centred inside it. */
.features--bleed > .features__body { width: 1200px; }
.features__cta { display: flex; width: 155px; height: 48px; flex: none; }
.features__cta > .btn { width: 100%; }

/* Tab row (1457:113952) — 4 × 300.75 with a -1px overlap == exactly 1200. */
.ftabs { display: flex; align-items: center; flex: none; }
.ftab { display: flex; align-items: flex-start; justify-content: center; gap: var(--spacing-md);
        width: 300.75px; height: 74px; padding: var(--spacing-lg); overflow: hidden; margin-right: -1px; flex: none;
        border: 1px solid var(--color-border-old-border-tertiary); }
.ftab:last-child { margin-right: 0; }
.ftab--on { background: var(--color-surface-old-surface-dark-teriary); }
.ftab span { font-weight: var(--pr-typo-font-weight-font-weight-regular);
             font-size: var(--typography-size-text-paragraph-large); line-height: 1.6;
             color: var(--color-text-color-text-tertiary-inverse); white-space: nowrap; }
.ftab--on span { color: var(--color-text-color-text-primary-inverse); }
.ftab .icon { width: 24px; height: 24px; }
.ftab:hover:not(.ftab--on) { background: var(--color-surface-old-surface-dark-secondary); }

/* Mega row (1457:114020) + bento row (1457:114033) inside 1457:114019. */
.fgrid { display: flex; flex-direction: column; align-items: flex-start; width: 1200px; }
.fgrid__row { display: flex; align-items: center; width: 100%; height: 181px; }
.mega { display: flex; flex-direction: column; gap: var(--spacing-sm); align-items: flex-start;
        flex: 1 0 0; min-width: 0; height: 181px; padding: var(--spacing-lg); overflow: hidden;
        background: var(--color-surface-old-surface-dark-secondary);
        border-top: 1px solid var(--color-border-old-border-tertiary);
        border-bottom: 1px solid var(--color-border-old-border-tertiary);
        border-right: 1px solid var(--color-border-old-border-tertiary); }
.mega__ico { position: relative; width: 48px; height: 48px; border-radius: var(--radius-xs); overflow: hidden;
             background: var(--color-surface-old-surface-dark-teriary);
             border: 1.2px solid var(--color-border-old-border-tertiary); flex: none; }
.mega__ico svg { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%); width: 19.2px; height: 19.2px; }
.mega__txt { display: flex; flex-direction: column; gap: 4px; align-items: flex-start; width: 100%; }
.mega__txt b { width: 100%; color: var(--color-text-color-text-primary-inverse); }
.mega__txt p { width: 100%; color: var(--color-text-color-text-tertiary); }
.bcard__inner { display: flex; flex-direction: column; gap: 4px; align-items: flex-start; width: 100%; }
.bcard__t { color: var(--color-text-color-text-primary-inverse); }
.bcard__d { color: var(--color-text-color-text-tertiary-inverse); width: 100%; }
.fbento { display: flex; align-items: center; overflow: hidden; width: 1200px; }
.fbcard { position: relative; width: 400px; height: 488px; overflow: hidden; flex: none;
          background: var(--color-surface-old-surface-dark-secondary);
          border-right: 1px solid var(--color-border-old-border-tertiary); }
.fbcard__body { position: absolute; left: 0; top: 0.01px; width: 399.655px; display: flex; flex-direction: column;
                align-items: flex-start; padding: var(--spacing-lg); }
/* Slot spans y 176→520 inside a 488 card (32px clipped) and the placeholder spans
   y 34→371 inside a 344 slot (27px clipped); both clips are Figma-accurate. */
.fbcard__slot { position: absolute; left: 0; top: 176px; width: 400px; height: 344px; overflow: hidden;
                background: var(--u-bento-slot-bg); }
.fbcard__slot .ph { position: absolute; right: 0; top: calc(50% + 30.5px); transform: translateY(-50%);
                    width: 357px; height: 337px; }

/* ═══ Responsive ══════════════════════════════════════════════════════════
   All of it inside media queries, so the >=1600 frame is untouched.        */

/* ── fluid desktop: unpin 1600/1200/1111 and let the rows breathe ───────── */
@media (max-width: 1599px) {
  /* JUDGEMENT CALL: the >=1600 rule bleeds this section to the full 1600 frame,
     but nothing inside it actually bleeds — .features__body is pinned back to
     the 1200 column and the section itself is transparent.  Below 1600 it is
     therefore snapped to the .mid content column instead of the viewport.
     A real 100vw bleed would need the gutter width (owned centrally) and,
     done with 100vw, would re-introduce scrollbar-width horizontal overflow. */
  .features, .features--bleed { width: 100%; height: auto; margin-left: 0; }
  .features--bleed > .features__body { width: 100%; }
  .features__body { width: 100%; height: auto; }

  .features .sec-head          { height: auto !important; }
  .features .sec-head__title   { width: 100% !important; height: auto !important; }
  .features .sec-head__title > .ttl { white-space: normal; }
  .features .sec-head__body    { width: 100%; }
  .features .sec-head__body p  { width: 100% !important; }

  /* Tabs: 4 x 300.75 is exactly 1200 and cannot shrink; let them flex. */
  .ftabs { width: 100%; }
  .ftab  { width: auto; flex: 1 1 0; min-width: 0; }

  .fgrid { width: 100%; }
  /* align-items:center is harmless while every child is a pinned height; once
     the heights go auto it staggers the row, so stretch them to match. */
  .fgrid__row { height: auto; align-items: stretch; }
  .mega  { height: auto; min-height: 181px; }

  /* Bento: the card is a 488px box with an absolutely-placed body and slot.
     Release both into a column so a narrower card grows instead of colliding.
     stretch + margin-top:auto on the slot keeps the three bodies top-aligned
     and the three media slots bottom-flush at any card height. */
  .fbento { width: 100%; align-items: stretch; }
  .fbcard { width: auto; flex: 1 1 0; min-width: 0; height: auto; min-height: 488px;
            display: flex; flex-direction: column; }
  .fbcard__body { position: static; width: 100%; flex: none; }
  /* relative, not static: .ph is absolute and 337px tall, so a static slot
     would hand it to .fbcard and let it escape the slot's own clip.  top/left
     must be zeroed or the 176px/0 offsets start acting as a relative shift. */
  .fbcard__slot { position: relative; top: auto; left: auto;
                  width: 100%; height: 344px; flex: none; margin-top: auto; }
  .fbcard__slot .ph { width: 100%; }
}

/* ── tablet: tabs wrap 2x2, mega grid goes 1-up ─────────────────────────── */
@media (max-width: 1024px) {
  /* 4 tabs at ~190px each overflow a 720px content column at 768, which is the
     tight end of this range — so wrap rather than shrink.  flex-basis 45%
     forces exactly two per row; the -1px margins keep the borders collapsed. */
  .ftabs { flex-wrap: wrap; }
  .ftab  { flex: 1 1 45%; }
  /* collapse the seam inside each row (1|2, 3|4) and between the two rows;
     the row-ending tabs keep margin 0 so a row is exactly the container width. */
  .ftab:nth-child(2n)   { margin-right: 0; }
  .ftab:nth-child(-n+2) { margin-bottom: -1px; }

  .fgrid__row { flex-direction: column; align-items: stretch; }
  .mega { flex: none; width: 100%; min-height: 0; }
  .mega + .mega { border-top: 0; }
}

/* ── mobile (375 reference): bento 1-up, tabs become a scroll strip ─────── */
@media (max-width: 767px) {
  /* The mobile reference (731:89482) has no tab row at all, so this is a
     judgement call: keep all four tabs and scroll them inside .ftabs — at
     2x2 the 343px column leaves ~115px for "Server Management", which clips. */
  .ftabs { flex-wrap: nowrap; justify-content: flex-start; width: 100%;
           overflow-x: auto; overflow-y: hidden; overscroll-behavior-x: contain;
           scroll-snap-type: x proximity; -webkit-overflow-scrolling: touch; }
  .ftab  { flex: 0 0 auto; width: auto; height: 56px; align-items: center;
           padding: var(--spacing-md); gap: var(--spacing-xs);
           margin-bottom: 0; scroll-snap-align: start; }
  /* back to a single strip: undo the 2x2 seam rules from the tablet block. */
  .ftab:nth-child(-n+2) { margin-bottom: 0; }
  .ftab:nth-child(2n)   { margin-right: -1px; }
  .ftab:last-child      { margin-right: 0; }
  .ftab span { font-size: var(--typography-size-text-paragraph-medium); }

  /* Bento 1-up — matches the reference, which stacks BentoCards at 343 wide. */
  .fbento { flex-direction: column; }
  .fbcard { flex: none; width: 100%; min-height: 0;
            border: 1px solid var(--color-border-old-border-tertiary); }
  .fbcard + .fbcard { border-top: 0; }
  .fbcard__slot { height: 240px; }

  /* mobile type ramp (731:86719): text-heading-small 32 / 1.2 / -3%.
     Colours stay exactly as they are — the reference is a light-theme page. */
  .features .t-plain, .features .t-serif,
  .features--bleed .t-serif { font-size: 32px; letter-spacing: -0.03em; }
  .features .t-serif { line-height: 1.2 !important; }
}
"""


def _security_icon():
    """Tab 4 has no single exported glyph — Figma emits it as five vectors.

    Parts 3 and 4 were re-exported by Figma under new hashes (fcc76e57… /
    858460949…) that are byte-identical to the 853e54f1… / 0cc65741… files
    already in assets/, so the original names are kept.
    """
    return ('<span class="icon" style="overflow:hidden">'
            '<span style="position:absolute;left:50%%;transform:translateX(-50%%);top:3.13px;'
            'width:9.65px;height:11.537px">%s</span>'
            '<span style="position:absolute;left:calc(50%% - 1.83px);top:14.62px;width:3.655px;height:1.5px">%s</span>'
            '<span style="position:absolute;left:16.08px;top:14.36px;width:5.011px;height:4.836px;'
            'transform:scaleY(-1) rotate(180deg)">%s</span>'
            '<span style="position:absolute;left:2.91px;top:14.36px;width:5.017px;height:4.836px">%s</span>'
            '<span style="position:absolute;left:10.5px;top:17.89px;width:2.982px;height:2.982px">%s</span>'
            '</span>') % (svg("e95f64defc0c4536e4a2ad7e007ecd5f414ad73c.svg"),
                          svg("fbef052479bfaa52c94223009112594f472d2d48.svg"),
                          svg("853e54f1ba03f92c28b5a099ca27eaac9bb12f2d.svg"),
                          svg("0cc65741d4753134f4249d602b125855c8afa764.svg"),
                          svg("2e1459d4c0a934c5f529db2de8846a595caecdb9.svg"))


def html():
    P = []
    add = P.append

    add('<section class="features features--bleed" data-node="1457:113944">')
    add(section_head(
        "FEATURES",
        "Powerful Features For Transforming Your<br>",
        "Cloud Hosting",
        "Blog, website, or online store, we&rsquo;ve got a plan that fits perfectly. Flexible, simplified "
        "solutions for your web presence and commerce needs",
        494, head_w=676, sec_h=176, title_h=81, serif_lh="1.1",
        tail="&nbsp;Experience", extra=' data-node="1457:113945"'))

    add('  <div class="features__body" data-node="1457:113951">')
    add('    <div class="ftabs" role="tablist" data-node="1457:113952">')
    for fn, label, on, node in FEATURE_TABS:
        icon = ('<span class="icon">%s</span>' % svg(fn)) if fn else _security_icon()
        add('      <button class="ftab%s" role="tab" aria-selected="%s" type="button" data-node="%s">'
            '%s<span>%s</span></button>'
            % (" ftab--on" if on else "", "true" if on else "false", node, icon, label))
    add('    </div>')

    add('    <div class="fgrid" data-node="1457:114019"><div class="fgrid__row" data-node="1457:114020">')
    for node, title, desc in MEGA:
        add('      <article class="mega" data-node="%s"><span class="mega__ico">%s</span><div class="mega__txt">'
            '<b class="text-heading-xxsmall-emp">%s</b><p class="text-paragraph-medium">%s</p></div></article>'
            % (node, svg("1266d5c886d6c3915a498b54cf9c2f5779366996.svg"), title, desc))
    add('    </div><div class="fbento" data-node="1457:114033">')
    for node, title, desc in FEATURE_BENTO:
        # 1457:116998 "Explore More" inside each card is hidden="true" in Figma — not rendered.
        add('      <article class="fbcard" data-node="%s"><div class="fbcard__body"><div class="bcard__inner">'
            '<p class="bcard__t text-heading-xxsmall">%s</p>'
            '<p class="bcard__d text-paragraph-medium">%s</p></div></div>'
            '<div class="fbcard__slot"><span class="ph"></span></div></article>' % (node, title, desc))
    add('    </div></div>')
    add('  </div>')

    add('  <div class="features__cta" data-node="1466:163837">%s</div>' % btn_primary("Explore More"))
    add('</section>')
    return P


# Feature tabs (1457:113952) — the only interaction in this section that cannot
# be expressed in CSS alone.  Buttons are natively tab-reachable and Enter/Space
# fire click, so no key handling is needed beyond this.
SCRIPT = """  document.querySelectorAll('.ftab').forEach(function (tab) {
    tab.addEventListener('click', function () {
      tab.parentElement.querySelectorAll('.ftab').forEach(function (t) {
        t.classList.remove('ftab--on'); t.setAttribute('aria-selected', 'false');
      });
      tab.classList.add('ftab--on'); tab.setAttribute('aria-selected', 'true');
    });
  });"""
