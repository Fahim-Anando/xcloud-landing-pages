"""Data Centers — Figma 1466:164174 (1200×735).

Heading scaffolding is shared with `sections.features` (identical .sec-head lift out
of build.py); everything below the heading is new.  The stage is a Figma *group*
(1466:163988) rendered as an absolute overlay stack; DOM order below is Figma's
paint order, bottom → top: globe → stats → bottom fade → map dots + location pills.
"""
from common import svg, img, data_uri, E, btn_primary, section_head

# Stat rows: (node id, label, is-live, width).  "100% Uptime  " keeps its two
# trailing spaces — Figma reports whitespace-pre on that text node.  Widths come
# from metadata: rows 1-2 hug (165 / 143), row 3 is a fixed 165.
DC_STATS = [("1466:163995", "162,368 Sites", True, 165),
            ("1466:163999", "100% Uptime  ", False, 143),
            # BUG: 1466:164003 is pinned to w=165 while rows 1-2 hug; its content is
            #      only 154px wide, so it carries 11px of trailing slack.
            ("1466:164003", "31 Locations", False, 165)]

# Map dots inside 1466:164008 — (node id, left, top); all 21.307 square.
DC_DOTS = [("1466:164009", 225.851, 0), ("1466:164011", 544.391, 56.465),
           ("1466:164013", 0, 220.527), ("1466:164015", 610.438, 267.402),
           ("1466:164017", 345.172, 186.436)]


CSS = """/* ═══ Data Centers (1466:164174) ═══════════════════════════════════════ */
/* .sec-head / .t-plain / .t-serif are defined in sections/features.py (a verbatim
   lift out of build.py).  Only the tracking correction is scoped here. */
.dc .t-serif { letter-spacing: -1.08px; }

/* APPROVED DEVIATION from Figma: the frame is 735px tall, but the bottom-fade
   asset goes fully opaque at 77.7% of its height, so the globe is gone by y=672
   and the last 63px render as flat page background.  Trimmed to 672 at the
   user's request; the stage keeps its Figma 552px height and the section clips
   the dead tail, so nothing visible is lost.  Page height 12201 -> 12138. */
.dc { display: flex; flex-direction: column; gap: 48px; align-items: flex-start;
      width: 1200px; height: 672px; overflow: hidden; flex: none;

  /* untokenized ─ values with no Figma variable (see build report) */
  --u-dc-mono: 'Geist Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  --u-dc-led-tile-bg: rgba(255,255,255,0.06);          /* LED tile fill */
  --u-dc-led-border: #202023;                          /* LED tile 0.571px stroke */
  --u-dc-led-shadow: 0 0 11.429px 1.143px rgba(22,22,34,0.13);
  --u-dc-led-inner: inset 0 0 3.429px 2.286px rgba(255,255,255,0.02);
  --u-dc-led-off: rgba(255,255,255,0.33);              /* inactive LED core fill */
  --u-dc-led-core-shadow: 0 0 8px 1.333px rgba(26,26,34,0.42);
  --u-dc-led-core-radius: 1.333px;
  --u-dc-glass-shadow: 0 4.261px 17.045px 0 rgba(0,0,0,0.12);  /* map dots + pills */
  --u-dc-glass-blur: 12px;    /* backdrop blur — sampled from the Figma render, see report */
  --u-dc-dot-bg: rgba(255,255,255,0.2);                /* map dot fill */
  --u-dc-dot-radius: 59.659px;                         /* Figma's "full circle" value */
  --u-dc-pill-bg: rgba(255,255,255,0.16);              /* location pill fill */
  --u-dc-pill-radius: 8.523px;
  --u-dc-pill-city-size: 14.915px;
  --u-dc-pill-country-size: 12.784px;
  --u-dc-pill-country: #ccd0d4;                        /* pill country label colour */
}

/* 1466:163988 — a Figma group, so it has no fill/clip of its own.  1199 wide inside
   the 1200 column, left-aligned: 1px of slack on the right, reproduced as-is. */
.dc__stage { position: relative; width: 1199px; height: 552px; flex: none; }

/* 1466:163989 clips the globe on left, right and top. */
.dc__mapclip { position: absolute; left: 224px; top: 0; width: 750px; height: 552px; overflow: hidden; }
.dc__map { position: absolute; left: -177.914px; top: -142.756px;
           width: 1073.864px; height: 693.537px; overflow: hidden; }
/* 658×658 source drawn 1073.864 square, top-anchored, cropped at 693.537 (154.84%). */
.dc__globe { position: absolute; left: 0; top: 0; width: 100%; height: 154.84%; }

/* 1466:164007 — raster fade, transparent at the top, solid #0f111e from 77.7% down.
   Paints over the globe and the stats block, under the dots and pills. */
.dc__fade { position: absolute; left: 0; top: 271.012px; width: 1199px; height: 280.62px;
            object-fit: cover; pointer-events: none; }

/* 1466:163992 — "Global Reach...." + LED stat list. */
.dc__stats { position: absolute; left: 101px; top: 32.486px; display: flex; flex-direction: column;
             gap: var(--spacing-xxl); align-items: flex-start; width: 173px; }
.dc__mono { font-family: var(--u-dc-mono); font-weight: var(--typography-weight-regular);
            font-size: var(--typography-size-text-heading-xxsmall); line-height: 1.5;
            letter-spacing: 0; white-space: pre; }
.dc__stats > h3 { width: 173px; color: var(--color-text-color-text-primary-inverse); }
.dc__list { display: flex; flex-direction: column; gap: 10px; align-items: flex-start; }
/* Widths are pinned from metadata so the layout does not depend on Geist Mono loading. */
.dc__stat { display: flex; gap: var(--spacing-xs); align-items: center; height: 28px; flex: none; }
.dc__stat > span { color: var(--color-text-color-text-tertiary-inverse); }
.dc__led { position: relative; width: 16px; height: 16px; flex: none; overflow: hidden;
           border-radius: var(--radius-xxs); background: var(--u-dc-led-tile-bg);
           border: 0.571px solid var(--u-dc-led-border);
           box-shadow: var(--u-dc-led-shadow), var(--u-dc-led-inner); }
.dc__led > i { position: absolute; left: 4.43px; top: 4.43px; width: 6px; height: 6px;
               border-radius: var(--u-dc-led-core-radius); background: var(--u-dc-led-off);
               box-shadow: var(--u-dc-led-core-shadow); }
.dc__stat--on .dc__led > i { background: var(--pr-color-blue-500); }

/* 1466:164008 — marker layer.  Figma reports NO clip here and the Los Angeles pill
   sits at top:-28.764, so it must be allowed to escape the top edge. */
.dc__markers { position: absolute; left: 283px; top: 157.762px; width: 631.747px; height: 289.346px; }
.dc__dot { position: absolute; width: 21.307px; height: 21.307px; overflow: hidden;
           border-radius: var(--u-dc-dot-radius); background: var(--u-dc-dot-bg);
           box-shadow: var(--u-dc-glass-shadow);
           -webkit-backdrop-filter: blur(var(--u-dc-glass-blur));
           backdrop-filter: blur(var(--u-dc-glass-blur)); }
.dc__dot > i { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%);
               width: 6.392px; height: 6.392px; border-radius: var(--u-dc-dot-radius);
               background: var(--pr-color-base-white); }
.dc__pill { position: absolute; height: 73.509px; overflow: hidden;
            border-radius: var(--u-dc-pill-radius); background: var(--u-dc-pill-bg);
            box-shadow: var(--u-dc-glass-shadow);
            -webkit-backdrop-filter: blur(var(--u-dc-glass-blur));
            backdrop-filter: blur(var(--u-dc-glass-blur)); }
.dc__pill__row { position: absolute; left: 17.045px; top: 17.045px; width: 148.082px;
                 display: flex; gap: 12.784px; align-items: flex-start; }
.dc__flag { position: relative; width: 34.091px; height: 34.091px; overflow: hidden; flex: none; }
.dc__pill__txt { display: flex; flex-direction: column; justify-content: space-between;
                 width: 100.142px; height: 39.418px; flex: none; }
.dc__pill__txt > b { width: 100%; font-weight: var(--typography-weight-medium);
                     font-size: var(--u-dc-pill-city-size); line-height: 1.2;
                     color: var(--pr-color-base-white); }
.dc__pill__txt > span { width: 100%; font-weight: var(--typography-weight-regular);
                        font-size: var(--u-dc-pill-country-size); line-height: 1.2;
                        color: var(--u-dc-pill-country); }

/* ── Responsive ─────────────────────────────────────────────────────────────
   Everything below this line lives inside a media query: the >=1600 layout is
   the verified Figma reproduction and must not move by a pixel.

   STRATEGY (option a, "scale the stage as one unit", down to the mobile
   breakpoint).  .dc__stage is ~30 absolutely-positioned px boxes whose entire
   meaning is that five dots and two pills land on specific cities of the globe
   raster.  Any reflow of that stage — narrowing it, re-percentaging it, letting
   the marker layer shrink while the dot offsets stay in px — drifts the markers
   off the map, which is the one failure mode worth avoiding here.  A uniform
   scale is the only transform that cannot drift: the whole composition, globe
   included, keeps its internal geometry exactly.

   The scale factor has to be (available width / 1199), and `tan(atan2(a, b))`
   is CSS's only way to divide two lengths into the unitless number scale()
   needs (Chrome 111+/Safari 15.4+/Firefox 118+; if it is ever unsupported the
   transform is simply dropped and .dc's overflow:hidden crops the stage instead
   of overflowing the page).  min(1, …) means the raster is never upscaled, so
   between 1279px and 1599px the stage just sits at its native 1199 and centres.
   scale() does not change layout size, so the leftover box height is taken back
   with a negative margin-bottom of exactly the height the transform removed. */
@media (max-width: 1599px) {
  /* container-type is what makes 100cqw below mean "the width of this column";
     it is declared here rather than at :root so it cannot exist at >=1600. */
  .dc { width: 100%; height: auto; container-type: inline-size; }
  /* the .sec-head pins (inline width/height, nowrap title) are released centrally */

  .dc__stage { --dc-s: min(1, tan(atan2(100cqw, 1199px)));
               transform: scale(var(--dc-s)); transform-origin: left top;
               margin-bottom: calc(-552px * (1 - var(--dc-s)));
               margin-inline: auto; }

  /* The 173/165/143 widths are pinned only so the 1600px harness cannot depend
     on Geist Mono having loaded; below that the rows hug their text. */
  .dc__stats, .dc__stats > h3 { width: auto; }
  .dc__stat { width: auto !important; }
}

/* MOBILE (the 375 reference).  Here the scale strategy runs out: 375px of
   viewport is 0.29 of the stage, which would set the 18px Geist Mono stat block
   at 5px and the pill labels at 4px.  The stats are content, not decoration, so
   the stage stops being a canvas and becomes a column — stat block first, then a
   cropped globe with the same bottom-fade PNG over it.  Dots and pills are
   dropped rather than repositioned: their coordinates only mean anything against
   the uncropped 1199×552 globe, so re-placing them would be inventing data. */
@media (max-width: 767px) {
  .dc { gap: var(--spacing-lg); }
  /* 32px/-0.96px is the central mobile ramp; only the tracking has to be
     restated, because this section's own -1.08px pin out-ranks it. */
  .dc .t-serif { letter-spacing: -0.96px; }
  /* the authored <br> in the body copy is KEPT: it is the only whitespace
     between "audience" and "with", so display:none welds the two words
     together, and at 343px the first line wraps on its own anyway. */

  .dc__stage { transform: none; margin-bottom: 0; width: 100%; height: auto;
               display: flex; flex-direction: column; gap: var(--spacing-lg); }
  .dc__stats { order: -1; position: static; width: 100%; }
  .dc__mapclip { position: relative; left: auto; top: auto; width: 100%; height: 200px; }
  .dc__map { left: 0; top: 0; width: 100%; height: 100%; }
  .dc__globe { height: 100%; object-fit: cover; }
  /* .dc__stage is still the containing block and the map is its last in-flow
     child, so bottom:0 puts the fade over the bottom of the globe, as designed. */
  .dc__fade { top: auto; bottom: 0; width: 100%; height: 140px; }
  .dc__markers { display: none; }
}
"""


def html():
    P = []
    add = P.append

    add('<section class="dc" data-node="1466:164174">')
    # BUG: the eyebrow reads "DATA CANTERS LOCATIONS" in Figma (1466:164035) — the
    #      typo is reproduced verbatim rather than corrected to "CENTERS".
    # BUG: the paragraph (1466:164039) ends mid-clause, "…with a worldwide network
    #      of"; the copy is unfinished in the design file. Reproduced as-is.
    add(section_head(
        "DATA CANTERS LOCATIONS",
        "",
        "30+ Data",
        "Deliver seamless experiences to your audience<br>with a worldwide network of",
        316, head_w=576, sec_h=135, title_h=40, serif_lh="1.1",
        tail="&nbsp;Centers Around The World", extra=' data-node="1466:164034"'))

    add('  <div class="dc__stage" data-node="1466:163988">')

    # 1. globe (1466:163989 → 163990 → 163991)
    add('    <div class="dc__mapclip" data-node="1466:163989"><div class="dc__map">%s</div></div>'
        % img("7da709475d4e95f63675019417ea0523dcf35e96.png", cls="dc__globe"))

    # 2. "Global Reach...." + stats (1466:163992)
    add('    <div class="dc__stats" data-node="1466:163992">')
    add('      <h3 class="dc__mono" data-node="1466:163993">Global Reach....</h3>')
    add('      <div class="dc__list" data-node="1466:163994">')
    for node, label, live, w in DC_STATS:
        add('        <div class="dc__stat%s" style="width:%dpx" data-node="%s">'
            '<span class="dc__led"><i></i></span><span class="dc__mono">%s</span></div>'
            % (" dc__stat--on" if live else "", w, node, E(label)))
    add('      </div>')
    add('    </div>')

    # 3. bottom fade (1466:164007) — over globe + stats, under dots + pills
    add('    %s' % img("a7a91bce59ba0ad862459e63684fe45e16f66bc5.png", cls="dc__fade"))

    # 4. markers (1466:164008)
    add('    <div class="dc__markers" data-node="1466:164008">')
    for node, left, top in DC_DOTS:
        add('      <span class="dc__dot" style="left:%spx;top:%spx" data-node="%s"><i></i></span>'
            % (left, top, node))
    pills = [
        # node, left, top, width, flag asset, city, country
        ("1466:164019", 379.266, 160.867, 182.173,
         "a7df743a43e00bd2638fe8dc78b0a289e6d09dd8.png", "Toronto", "Canada"),
        # BUG: 1466:164025 is w=216.264 while its content box needs only
        #      17.05 + 148.082 + 17.05 = 182.18 (exactly the Toronto pill).
        #      ~34px of dead space on the right — a stale manual resize on an
        #      otherwise-hugging auto-layout frame. Reproduced verbatim.
        ("1466:164025", 257.813, -28.764, 216.264,
         "2ba5e5e8dbe864f7435d126ce432cf115c820e5b.png", "Los Angeles", "United States"),
    ]
    for node, left, top, w, flag, city, country in pills:
        add('      <div class="dc__pill" style="left:%spx;top:%spx;width:%spx" data-node="%s">'
            '<div class="dc__pill__row"><span class="dc__flag">%s</span>'
            '<span class="dc__pill__txt"><b>%s</b><span>%s</span></span></div></div>'
            % (left, top, w, node, img(flag, cls="cover", alt=""), city, country))
    add('    </div>')

    add('  </div>')
    add('</section>')
    return P
