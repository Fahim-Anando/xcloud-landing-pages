"""Integrations — Figma 1466:164041 (1600×880)."""
from common import svg, img, data_uri, E, section_head  # noqa: F401 — section_head is
# deliberately unused: it emits an eyebrow + plain/serif split heading, and this section
# has neither (single plain 40px Inter string, letter-spacing 0).  See spec §5.2.

# ─────────────────────────────────────────────────────────────────────────────
# xCloud badge glyph — 1466:164118, 7 vectors in a 57.143×57.143 box.
# NOT common.LOGO_VECTORS: that is the 12-vector *wordmark*, this is the *mark*.
# ─────────────────────────────────────────────────────────────────────────────
GLYPH_VECTORS = [
    ("7a5d4e885adad13011cff130ac036a18242aa35f.svg", "0 1.21% 39.36% 0.04%"),
    ("5d41d03bf71f532fa26add470bc974cffa65615b.svg", "26.69% 73.86% 39.36% 0"),
    ("ca32158a3fe67c916dc6f6926f20742dfb5a0444.svg", "20.6% 5.45% 41.32% 51.56%"),
    ("491b142175871f928504d8ea671d808f9d7bd813.svg", "20.58% 12.09% 68.72% 51.51%"),
    ("cc6b40e8bf63518d96df0aa12f384bb39723324d.svg", "38.82% 21.69% 15.81% 22.48%"),
    ("a14730be411531f0f8066f65375864531a30ee74.svg", "66.21% 11.43% 1.43% 52.56%"),
    ("ec15101adfabbb339a4879a261d55fb6c159254b.svg", "38.92% 52.68% 41.73% 22.06%"),
]

CSS = """/* ═══ Integrations (1466:164041) ══════════════════════════ */
/* untokenized ─ values with no Figma variable.  Every name is namespaced --u-intg-*
   so it cannot collide with the --u-* group already declared in common.py's :root
   (notably --u-tile-border, which is the deploy-CTA tile stroke, not ours). */
.intg {
  --u-intg-bg: #151725;              /* section + stage fill and the vignette colour.
                                        Raw hex, no variable binding.  NOT the token
                                        --color-surface-old-surface-dark-secondary
                                        (#151724) — one unit off.  Reproduced literally. */
  --u-intg-pad-y: 120px;             /* section vertical padding — no spacing token (tokens stop at 32) */
  --u-intg-pad-x: 410px;             /* section horizontal padding — no spacing token */
  --u-intg-row-gap: 48px;            /* tile gap inside a logo row — no spacing token */
  --u-intg-tile-bg: rgba(255,255,255,0.04);      /* logo tile fill */
  --u-intg-tile-stroke: rgba(255,255,255,0.08);  /* logo tile + badge stroke */
  --u-intg-tile-radius: 20px;        /* logo tile radius — radius tokens are 4/8/12/16 only */
  --u-intg-badge-radius: 26.667px;   /* frosted xCloud badge radius */
  --u-intg-badge-bg: rgba(5,17,35,0.1);
  --u-intg-badge-blur: 6px;          /* badge backdrop-filter */
  --u-intg-badge-pad: 20px;          /* badge padding — no spacing token */
  --u-intg-badge-stroke-w: 1.5px;    /* badge stroke width */
  --u-intg-badge-shadow: 0 10px 26.667px 0 rgba(18,58,115,0.08);
  --u-intg-badge-inner: inset 0 1px 3px 2px rgba(255,255,255,0.17);
  --u-intg-vignette: inset 0 4px 250px 80px var(--u-intg-bg);  /* logo-stage fade */
}

/* BUG: 410 + 779 + 410 = 1599, not 1600 — Figma's padding and its child's width are 1px
   short of the frame.  align-items:flex-start (never justify-content:center) so the child
   pins to x=410 and the 1px of slack falls on the right, exactly as Figma renders it. */
.intg { position: relative; height: 880px; flex: none;
        display: flex; flex-direction: column; align-items: flex-start;
        padding: var(--u-intg-pad-y) var(--u-intg-pad-x); }
/* The section fill runs the full viewport width, not just the 1600px frame, so it
   still reaches both edges on a wider monitor.  `.page` is width:100% with
   overflow:hidden, so this 100vw layer is clipped by the canvas and cannot raise a
   horizontal scrollbar — the usual objection to 100vw does not apply inside it.
   Layout geometry is untouched: this paints only, the 1600px box still measures 1600. */
.intg::before { content: ""; position: absolute; z-index: 0; top: 0; bottom: 0;
                left: calc(50% - 50vw); width: 100vw;
                background: var(--u-intg-bg); }
.intg > * { position: relative; z-index: 1; }
/* The nine mid-page sections sit in a 1200px column at page x=200; this one is
   full-bleed 1600 at page x=0, so it breaks out of the column. */
.intg--bleed { width: 1600px; margin-left: -200px; }

.intg__col { width: 779px; height: 640px; flex: none;
             display: flex; flex-direction: column; align-items: center; gap: var(--spacing-sm); }

/* Logo stage.  This is the only box in the section that clips (verified by export:
   see .intg__row). */
.intg__stage { position: relative; width: 779px; height: 476px; flex: none;
               overflow: hidden; background: var(--u-intg-bg); }

/* Figma paints a frame's inner-shadow effect ABOVE that frame's children; a CSS `inset`
   box-shadow paints in the element's background layer, i.e. BELOW its descendants.  So the
   vignette cannot live on .intg__stage — it gets its own overlay layer, stacked last. */
.intg__vignette { position: absolute; inset: 0; pointer-events: none;
                  box-shadow: var(--u-intg-vignette); }

/* BUG: rows 1 and 3 declare w=728 but hold 6×88 + 5×48 = 768px of non-shrinking tiles, so
   their content overflows 40px to the right.  The rows do NOT clip — verified empirically
   by exporting 1466:164044 / 1466:164119, both of which come back at the full 768px content
   width with all six tiles intact, against the control 1466:164618 (declared 1200×1309,
   content 5393 tall) which comes back pinned to its 1309px frame box.  Pinned = clips,
   expanded = does not.  Hence overflow stays visible here and only the 779px stage clips. */
.intg__row { position: absolute; height: 88px;
             display: flex; align-items: center; gap: var(--u-intg-row-gap); }
.intg__row--1 { left: -24px; top: 58px;  width: 728px; }
.intg__row--2 { left:  26px; top: 194px; width: 632px; }
.intg__row--3 { left: -48px; top: 330px; width: 728px; }

/* Figma strokes do not grow the frame → border-box, or the tile renders 90px. */
.intg__tile { position: relative; box-sizing: border-box; width: 88px; height: 88px; flex: none;
              display: flex; align-items: center; justify-content: center;
              border-radius: var(--u-intg-tile-radius); overflow: hidden;
              background: var(--u-intg-tile-bg);
              border: 1px solid var(--u-intg-tile-stroke); }

.intg__ico { position: relative; flex: none; }
.intg__ico > svg { width: 100%; height: 100%; }
.intg__ico > img { width: 100%; height: 100%; object-fit: cover; }
.intg__ico > span { position: absolute; }
.intg__ico > span > svg { width: 100%; height: 100%; }
/* Figma exports these two logos as art + a full-bleed alpha mask; both masks are a solid
   black rect, so they are identity masks — carried through for structural fidelity. */
.intg__mask { -webkit-mask-image: var(--m); mask-image: var(--m);
              -webkit-mask-size: 100% 100%; mask-size: 100% 100%;
              -webkit-mask-repeat: no-repeat; mask-repeat: no-repeat; }

/* `Integration Asset` component instance (56×56 → 42×42 → 35×35 raster). */
.intg__asset { width: 56px; height: 56px; flex: none;
               display: flex; align-items: center; justify-content: center;
               border-radius: var(--radius-xxs); overflow: hidden; }
.intg__asset > span { width: 42px; height: 42px; flex: none;
                      display: flex; align-items: center; justify-content: center; }
.intg__asset img { width: 35px; height: 35px; object-fit: cover; }

/* Frosted xCloud badge.  1.5px stroke on a 120×120 frame — border-box, height pinned. */
.intg__badge { position: absolute; left: 330px; top: 178px;
               box-sizing: border-box; width: 120px; height: 120px;
               display: flex; flex-direction: column; align-items: center; justify-content: center;
               padding: var(--u-intg-badge-pad); overflow: hidden;
               border-radius: var(--u-intg-badge-radius);
               border: var(--u-intg-badge-stroke-w) solid var(--u-intg-tile-stroke);
               background: var(--u-intg-badge-bg);
               -webkit-backdrop-filter: blur(var(--u-intg-badge-blur));
               backdrop-filter: blur(var(--u-intg-badge-blur));
               box-shadow: var(--u-intg-badge-shadow), var(--u-intg-badge-inner); }
.intg__glyph { position: relative; display: block; width: 57.143px; height: 57.143px; flex: none; }
.intg__glyph > span { position: absolute; }
.intg__glyph svg { width: 100%; height: 100%; }

.intg__copy { width: 779px; height: 152px; flex: none;
              display: flex; flex-direction: column; align-items: center; gap: var(--spacing-xxl); }
.intg__head { width: 779px; height: 152px; flex: none;
              display: flex; flex-direction: column; align-items: center;
              gap: var(--spacing-sm); text-align: center; }
/* letter-spacing is 0 here — this h2 emits no tracking, unlike .tst__head h2 (-1px)
   and .t-plain (-1.08px).  Do not carry a tracking value across. */
.intg__head h2 { width: 779px; height: 88px;
                 font-weight: var(--typography-weight-regular);
                 font-size: var(--typography-size-text-heading-large);
                 line-height: 1.1; letter-spacing: 0;
                 color: var(--color-text-color-text-primary-inverse); }
/* text-paragraph-LARGE (16/1.6) — not -medium like the Testimonials sub-head. */
.intg__head p { width: 579px; height: 52px;
                color: var(--color-text-color-text-tertiary-inverse); }

/* ── Responsive ─────────────────────────────────────────────────────────────
   Everything below is inside a media query; the >=1600 layout is the verified
   Figma reproduction and does not move.

   STRATEGY: the stage keeps its 88px tiles at full size and loses tiles to the
   clip, rather than scaling the whole stage down.  The rows already overflow
   their declared width by design and are already cropped by the 779px stage at
   1600 — narrowing the stage is the same operation, only more of it, so the
   composition degrades the way it was drawn to.  Scaling instead would shrink
   88px tiles to 39px at 375 and turn recognisable vendor logos into mush, and
   this block is a "we integrate with everything" texture: fewer legible logos
   beats twelve illegible ones. */
@media (max-width: 1599px) {
  /* Below 1600 .mid is width:100% with padding-inline:var(--gutter), so a
     full-bleed section spans the viewport by cancelling exactly that padding.
     Deliberately NOT 100vw: 100vw includes the scrollbar gutter, which is how
     a full-bleed band ends up 15px wider than the viewport and raises a
     horizontal scrollbar.  max-width:none is required because the central
     `.mid > *` rule caps children at 100% — which would clamp this back to the
     column and leave a gutter-wide strip of page background down each side.

     The selector carries `.mid >` only to out-rank the central
     `.mid > .bleed, .mid > .features--bleed, .mid > .intg--bleed` rule, which is
     the same 0-2-0 specificity and lands later in the sheet.  Its `width: auto`
     cannot work here: .mid is a COLUMN flex container with align-items:flex-start,
     so auto is shrink-to-fit, and the section collapses to its max-content
     (655.9px at a 768 viewport) instead of spanning it.  An explicit width is the
     only thing that fills the cross axis; the margins agree with that rule. */
  .mid > .intg.intg--bleed { width: calc(100% + 2 * var(--gutter)); max-width: none;
                             margin-left: calc(-1 * var(--gutter));
                             margin-right: calc(-1 * var(--gutter)); }
  /* The ::before layer only needs 100vw at >=1600, where the section is a
     1600px box inside a possibly wider viewport.  Below that the section *is*
     the viewport width, so the layer just follows the box and 100vw — with its
     scrollbar problem — never enters the cascade at all. */
  .intg::before { left: 0; right: 0; width: auto; }

  .intg { height: auto; align-items: center;
          padding: 96px var(--gutter); }
  .intg__col { width: 100%; max-width: 779px; height: auto; }
  .intg__stage { width: 100%; max-width: 779px; }

  /* Rows and badge are pinned in px from the stage's left edge.  Re-anchoring
     them to its centre keeps each row's designed stagger *relative to the
     badge* as the stage narrows, so the cluster stays centred and the clip eats
     the outermost tiles first.  At width 779 these calc()s reduce to exactly
     the pinned values above. */
  .intg__row--1 { left: calc(-24px - (779px - 100%) / 2); }
  .intg__row--2 { left: calc( 26px - (779px - 100%) / 2); }
  .intg__row--3 { left: calc(-48px - (779px - 100%) / 2); }
  .intg__badge  { left: calc(330px - (779px - 100%) / 2); }

  .intg__copy, .intg__head { width: 100%; height: auto; }
  .intg__head h2 { width: 100%; height: auto; }
  .intg__head p { width: 100%; max-width: 579px; height: auto; }
}

@media (max-width: 1024px) {
  .intg { padding-block: 80px; }
}

@media (max-width: 767px) {
  .intg { padding-block: 64px;
          /* The vignette is a 250px blur with an 80px spread from every edge,
             which on a 343px stage is the entire stage.  Re-cut to the same
             proportion of the stage width as the >=1600 value (clear centre
             ≈47%), so the cropped tiles still feather out instead of either
             being erased or ending on a hard vertical edge. */
          --u-intg-vignette: inset 0 2px 130px 24px var(--u-intg-bg); }
  /* Three rows at the 136px desktop pitch, top inset 24 instead of 58: 476px of
     decoration is half a phone screen.  The stage also breaks out of the
     section's gutter so the rows are cropped by the screen edge rather than
     ending 16px short of it — the same "there is more of this off-frame" read
     the 779px stage gives at 1600. */
  .intg__stage { height: 388px; max-width: none;
                 width: calc(100% + 2 * var(--gutter));
                 margin-inline: calc(-1 * var(--gutter)); }
  .intg__row--1 { top: 24px; }
  .intg__row--2 { top: 160px; }
  .intg__row--3 { top: 296px; }
  .intg__badge { top: 134px; }   /* (388 - 120) / 2, as 178 is (476 - 120) / 2 */

  /* mobile type ramp (Figma 731:86719): heading 32px, body 14px.  The <br> is a
     desktop wrap point pinned at 779px; at 343 it has to go. */
  .intg__head h2 { font-size: 32px; line-height: 1.2; }
  .intg__head h2 br { display: none; }
  .intg__head p { font-size: var(--typography-size-text-paragraph-medium); }
}
"""


def _ico(box, inner):
    return '<span class="intg__ico" style="%s">%s</span>' % (box, inner)


def _tile(inner=""):
    return '        <span class="intg__tile">%s</span>' % inner


def _asset(fn, alt):
    """`Integration Asset` instance — 56×56 r4 → 42×42 → 35×35 object-cover raster."""
    return ('<span class="intg__asset"><span>%s</span></span>'
            % img(fn, "", "", alt))


def _glyph():
    parts = ['<span class="intg__glyph" role="img" aria-label="xCloud">']
    for fn, inset in GLYPH_VECTORS:
        parts.append('<span style="inset:%s">%s</span>' % (inset, svg(fn)))
    parts.append('</span>')
    return "".join(parts)


def html():
    P = []
    add = P.append
    add('<section class="intg intg--bleed" data-node="1466:164041">')
    add('  <div class="intg__col" data-node="1466:164042">')

    # ── Logo stage (1466:164043) ─────────────────────────────────────────────
    add('    <div class="intg__stage" data-node="1466:164043">')

    # Row 1 — 1466:164044.  BUG: declared w=728, content 768 → 40px overflow, unclipped.
    add('      <div class="intg__row intg__row--1" data-node="1466:164044">')
    add(_tile(_ico("width:48px;height:47.724px",
                   svg("73c3dc4e6c29118f8c5e8b17defd3f3a882cca10.svg"))))          # object-cache-pro
    add(_tile(_ico("width:40.032px;height:48px",
                   svg("329fa51e9c6639cf6d951e5adcb2a61d42d460d6.svg"))))          # linode
    # BUG: this Hetzner raster is painted a second time in row 3 (as an `Integration
    # Asset` instance) — the same logo appears twice in the grid.  Reproduced.
    # BUG: Figma also draws the white bar vector twice (1466:164063 nested inside the
    # `hetzner 1` group and 1466:164064 as its sibling), same asset, same inset.
    # A harmless double-paint — rendered once.
    add(_tile(_ico("width:48px;height:48px",
                   img("f1208886893c705f39438d32df6c757bc63413d2.png", "", "", "Hetzner")
                   + '<span style="inset:45.96% 17.02% 45.95% 17.02%">'
                   + svg("9428e07ed5387192f6ffd97a83a83551b2d2e470.svg") + '</span>')))
    add(_tile(_ico("width:48px;height:48px",
                   svg("644b8ba9c1a72909e54a10352ea47a6d8188199a.svg"))))          # whatsapp
    add(_tile(_ico("width:48px;height:48px",
                   '<span class="intg__mask" style="inset:0;--m:url(%s)">%s</span>'
                   % (data_uri("c1a5e73af39d5b1bb2d5d681ebd34019209f643a.svg"),
                      svg("456bf23a367dec6b9aaa3114058597b33c2a21f5.svg")))))      # git
    # BUG: Google Drive appears twice — this hash and row 2 #1 are two separate exports
    # of the same logo.  Both kept (assets are content-addressed).
    add(_tile(_ico("width:48px;height:48px",
                   svg("89a79526b6ed3b6b932e8d9904e93ff4bc4062aa.svg"))))          # google-drive
    add('      </div>')

    # Row 2 — 1466:164087 (w=632 exact, no overflow).
    add('      <div class="intg__row intg__row--2" data-node="1466:164087">')
    add(_tile(_ico("width:48px;height:48px",
                   svg("f24b4a79c81b7b850856af5903fa1510eb5fc5e6.svg"))))          # google-drive (2)
    add(_tile(_asset("39a46a4a08bba9426ef593633d8afbaf7a142a55.png", "DigitalOcean")))
    # BUG: DigitalOcean appears twice in this row — the raster above and this vector.
    # The vector tile sits at stage x=298..386 and the badge (painted after row 2) covers
    # x=330..450, so all but a ~32px sliver of it is hidden.  Reproduced as-is.
    add(_tile(_ico("width:48px;height:48px",
                   svg("4786d137776d84944dbe750f76ffb237c40aa1df.svg"))))          # digital-ocean
    add(_tile(_ico("width:48px;height:48px",
                   svg("06b0998b6dd1506eec6b9169a4112ceb4f620db2.svg"))))          # google-cloud
    add(_tile(_ico("width:48px;height:47.724px",
                   svg("09f67431be44f4b802490abaff0136f7e41dd3a4.svg"))))          # wasabi
    add('      </div>')

    # Badge — 1466:164117.  Sits after row 2 in the layer order, so it paints over it.
    add('      <div class="intg__badge" data-node="1466:164117">%s</div>' % _glyph())

    # Row 3 — 1466:164119.  Same declared-728 / content-768 overflow as row 1.
    add('      <div class="intg__row intg__row--3" data-node="1466:164119">')
    # BUG: 1466:164120 is a bare 88px tile shell with no child at all.  It sits at
    # stage x=-48 so most of it is clipped by the stage, which is likely why it survived.
    add(_tile())
    # BUG: second painting of the Hetzner raster (see row 1 #3).
    add(_tile(_asset("f1208886893c705f39438d32df6c757bc63413d2.png", "Hetzner")))
    add(_tile(_ico("width:48px;height:47.724px",
                   '<span class="intg__mask" style="inset:21.25% 6.22% 21.72% 5.17%;--m:url('
                   + data_uri("e1c3b26dc225a4229e744c119734cf81d4042d90.svg") + ')">'
                   + svg("295e9c79ccfe847af097844d7ffea20caf467a24.svg") + '</span>')))  # pcloud
    add(_tile(_ico("width:48px;height:48px",
                   svg("8703db522798782a9193bc5ce5fec7cca4e48b97.svg"))))          # telegram
    add(_tile(_ico("width:40.55px;height:48px",
                   svg("39f4583fcc7155c41a7094434e8c29f9d4b4b521.svg"))))          # hostinger
    add(_tile(_ico("width:48px;height:48px",
                   svg("b91dc6dbdaf3c04bc31a658e49553ae0dcd5111e.svg"))))          # sendgrid
    add('      </div>')

    add('      <span class="intg__vignette" aria-hidden="true"></span>')
    add('    </div>')

    # ── Heading block (1466:164147 / 1466:164148) ────────────────────────────
    # 1466:164151 (Button, 155×48) is hidden="true" in Figma → not rendered, which is
    # why 1466:164147 hugs to 152px, the same box as its only visible child.
    add('    <div class="intg__copy" data-node="1466:164147">')
    add('      <header class="intg__head" data-node="1466:164148">')
    # The layer name ("Ship more, break less") is stale — this is the rendered string.
    # Figma soft-wraps it after "Maximize" at 779px; pinned with <br> so the 2×44px
    # line box is deterministic regardless of webfont metrics.
    # The trailing space before the <br> is load-bearing: at >=1600 it is a
    # collapsible space at the end of a line, so it is removed and the box is
    # unchanged, but it is the only word separator once the <br> is display:none
    # at mobile — without it the heading reads "MaximizePerformance".
    add('        <h2 data-node="1466:164149">%s<br>%s</h2>'
        % (E("Built-in Integrations to Maximize "), E("Performance")))
    add('        <p class="text-paragraph-large" data-node="1466:164150">%s</p>'
        % E("Connect your email, DNS, and storage providers in just a few clicks, "
            "with powerful built-in integrations you manage all from one place."))
    add('      </header>')
    add('    </div>')

    add('  </div>')
    add('</section>')
    return P
