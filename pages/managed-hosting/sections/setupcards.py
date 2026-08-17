"""SETUP PROCESS feature strip — Figma 1457:113065 (1200×365)."""
from common import svg, img, data_uri, E, btn_primary, section_head

CSS = """/* ═══ SETUP PROCESS cards (1457:113065) ═════════════════════════════════ */

/* untokenized ─ values with no Figma variable (see build report) */
:root {
  --u-setupcard-media-bg: #151825;      /* media-box fill — note: NOT #151724 */
  --u-setupcard-title-leading: 27px;    /* card title line-height (18px type) */
  --u-setupcard-body-leading: 21px;     /* card body line-height (14px type) */
  --u-setupcard-clamp-h: 67px;          /* BUG-1: pinned body height on cards 3 & 4 */
  --u-illus-tick: #353950;              /* card-1 slider ticks */
  --u-illus-tick-active: #2d5cf6;       /* card-1 active tick + knob dot */
  --u-illus-row-bg: #171928;            /* card-4 list-row fill */
  --u-illus-avatar-bg: #1d2031;         /* card-4 avatar square */
  --u-illus-bar-60: rgba(51,54,77,0.6); /* card-4 skeleton bar (row 1) */
  --u-illus-bar-80: rgba(51,54,77,0.8); /* card-4 skeleton bar (row 2) */
  --u-illus-bar-20: rgba(51,54,77,0.2); /* card-4 skeleton bars (row 3) */
  --u-illus-radius-knob: 10.909px;      /* card-1 slider knob dot */
  --u-illus-radius-row: 6.03px;         /* card-4 list-row corner */
  --u-illus-radius-avatar: 3.948px;     /* card-4 avatar square corner */
  --u-illus-radius-bar: 376.875px;      /* card-4 skeleton bar corner (pill) */
}

/* Frame carries padding:0 24px but the grid sits at x=0, i.e. it ignores the
   padding — same counter-offset trick build.py uses for .setup__grid. */
.setupcards { position: relative; width: 1200px; height: 365px; flex: none;
              display: flex; flex-direction: column; align-items: flex-start;
              padding: 0 var(--spacing-padding-lg); }
.setupcards__list { position: relative; width: 100%; height: 357.258px; flex: none; }
.setupcards__grid { position: absolute; left: -24px; top: 0; height: 357.258px;
                    display: grid; grid-template-columns: repeat(4, 299.75px);
                    grid-template-rows: 356.26px;
                    border-left: 1px solid var(--color-border-old-border-tertiary);
                    border-top: 1px solid var(--color-border-old-border-tertiary); }
/* align-self:start — Tailwind `self-start`; items do NOT stretch to the 356.26px row,
   so they keep their content heights (360 / 360 / 364 / 364) and spill 3.74/7.74px. */
.setupcards__item { position: relative; align-self: start;
                    display: flex; flex-direction: column; align-items: center; text-align: center;
                    gap: var(--spacing-lg); padding: var(--spacing-lg);
                    box-shadow: inset -1px 0 0 0 var(--color-border-old-border-tertiary),
                                inset 0 -1px 0 0 var(--color-border-old-border-tertiary); }
.setupcards__tm { display: flex; flex-direction: column; align-items: flex-start;
                  width: 252px; height: 186px; flex: none; }
.setupcards__media { position: relative; width: 252px; height: 186px; flex: none; overflow: hidden;
                     background: var(--u-setupcard-media-bg); border-radius: var(--radius-xs); }
.setupcards__txt { display: flex; flex-direction: column; align-items: center; gap: var(--spacing-sm);
                   width: 252px; flex: none; word-break: break-word; }
.setupcards__t { font-weight: var(--typography-weight-medium);
                 font-size: var(--typography-size-text-heading-small);
                 line-height: var(--u-setupcard-title-leading); letter-spacing: 0;
                 color: var(--color-text-color-text-primary-inverse); white-space: nowrap; }
.setupcards__d { width: 252px; font-weight: var(--typography-weight-regular);
                 font-size: var(--typography-size-text-paragraph-small);
                 line-height: var(--u-setupcard-body-leading); letter-spacing: 0; text-align: center;
                 color: var(--color-text-color-text-secondary-inverse); }
/* BUG-1: Figma pins cards 3 & 4 to 67px with overflow:hidden + text-overflow:ellipsis,
   so only 3 of the 4 lines render and the sentence ends in an ellipsis. Full string
   stays in the DOM; the clamp reproduces the visual truncation. */
.setupcards__d--clamp { height: var(--u-setupcard-clamp-h); overflow: hidden; text-overflow: ellipsis;
                        display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; }

/* Illustration primitives — every piece is absolutely placed at its Figma offset. */
.sc-i { position: absolute; }
.sc-i > svg { width: 100%; height: 100%; display: block; }
.sc-clip { overflow: hidden; }

/* ── Responsive ─────────────────────────────────────────────────────────────
   Every rule below is inside a max-width media query, so the ≥1600 geometry the
   numeric harness measures is untouched.

   Border-collapse note: the hairline grid is NOT drawn with margin-right:-1px —
   the container paints left+top and each cell paints its own right+bottom with
   inset box-shadows, which take no layout space.  That survives wrapping for
   free (cell N's right hairline IS the seam with cell N+1, cell N's bottom
   hairline IS the seam with the row below) on one condition: cells in a row
   must be the same height, or the bottom hairlines step.  Hence align-self is
   flipped from `start` to `stretch` below — at ≥1600 `start` is load-bearing,
   because Figma lets cards 3 & 4 spill 7.74px past the 356.26px row. */
@media (max-width: 1599px) {
  /* .mid supplies the gutters now, so the section drops its own 24px padding
     and the grid drops the -24px counter-offset that cancelled it. */
  .setupcards { width: 100%; height: auto; padding: 0; }
  .setupcards__list { height: auto; }
  .setupcards__grid { position: static; width: 100%; height: auto;
                      grid-template-columns: repeat(4, minmax(0, 1fr));
                      grid-template-rows: auto; }
  .setupcards__item { align-self: stretch; }
  /* the 252px illustration stage stays 252 while it fits, then caps out */
  .setupcards__tm { height: auto; max-width: 100%; }
  .setupcards__media { width: 100%; }
  .setupcards__txt, .setupcards__d { width: 100%; max-width: 100%; }
  /* BUG-1's 3-line clamp reproduces a ≥1600 Figma truncation; once the column
     is a different width there is nothing to reproduce, so show the sentence. */
  .setupcards__d--clamp { height: auto; overflow: visible; display: block;
                          -webkit-line-clamp: none; }
  .setupcards__br { display: none; }
}

/* 4-up needs 252px of card + 48px of padding per column = 1200px of content;
   below ~1280 that no longer fits, so the row halves before it can crush the
   illustration stage. */
@media (max-width: 1279px) {
  .setupcards__grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}

/* Mobile — single column, and body copy to the reference's 12px/1.6. */
@media (max-width: 767px) {
  .setupcards__grid { grid-template-columns: minmax(0, 1fr); }
  .setupcards__item { padding: var(--spacing-lg) var(--spacing-md); }
  .setupcards__t { white-space: normal; }
  .setupcards__d { font-size: var(--typography-size-text-paragraph-xsmall); line-height: 1.6; }
}
"""

# ── asset manifest (all true vectors → inlined via svg(), which uniquifies ids) ──
A_DASH1 = "2ad916a28f40c34b9b27ef29a385856b8f886386.svg"   # card 1 dashboard chrome
A_DOTL = "45606c7dedabaf7b19281fc9af283dd274b08f77.svg"    # traffic dots (left)  — cards 1 & 4
A_DOTR = "a2203ed0b77548ecb24a01d12e8a5683c2cdeb51.svg"    # traffic dots (right) — cards 1 & 4
A_RACK1 = "8e14090e5f4be56761df24be014514f80a04322b.svg"   # card 1 server-rack glyph
A_RAIL = "7b8cd2daa6f961b6d88f74ff1941ede5ef13e2cd.svg"    # card 1 slider rail
A_CURSOR = "23e75df5e28ff028e545cd33b376e320df500794.svg"  # card 1 cursor
A_MAP = "6a85ce59206d693837d6fa6b99809e662da141de.svg"     # card 2 world map
A_C3_BL = "85118c16dc78666b37ce3762fc28f09e554767ff.svg"
A_C3_BR = "f9d7d91ee8ad51f92e7ee9340841158711e652b7.svg"
A_C3_BD = "b5752939bf4cdce98e2abf151ea9652623212ccd.svg"
A_C3_ML = "75553a8c46a1c7613e089e9b873c4b426cccc752.svg"
A_C3_MR = "c4021c81659bd6ff0e4ab8f9dacb7d048b1fa6d5.svg"
A_C3_MD = "3612382edebcec0f88712f6a3c1b0827da338d22.svg"
A_C3_TL = "815bb98d16fa5af6be2f65b4293b34e42f34cac7.svg"
A_C3_TR = "c2a3ae7f4ae0857b37b2483c13b36ddba16d1ae5.svg"
A_C3_LED_LONG = "a0dc670b453a411d2f699952cb76d18d98859476.svg"
A_C3_TD = "251a403dfff375cca1e4fa9b7d113e539d4ad024.svg"
A_C3_LED_SHORT = "eea2cafe4f7cdecbd6d555ca64050f2f8733341f.svg"
A_C3_PLATE = "dfd1649c043733db164939db33f7250d6541dc89.svg"   # used TWICE — svg() uniquifies ids
A_C3_BADGE = "606f8792fc154f7524deba112d95e1aad1db33ee.svg"   # restore badge, overhangs 30px
A_DASH4 = "fc33cec67bb2760efccf6412021d74e396b0f453.svg"      # card 4 dashboard chrome
A_AGENT = "ea8a4462f7e1983b99d6ef208b469e4f57799523.svg"      # card 4 support agent
A_GLOW = "f0eac603100fd1f6f26bc6dda010fef245d290e1.svg"       # card 4 clock + blur glow


def _b(l, t, w, h, inner="", extra="", cls="sc-i"):
    """One absolutely-placed illustration box at its literal Figma offset."""
    return ('<span class="%s" style="left:%gpx;top:%gpx;width:%gpx;height:%gpx%s">%s</span>'
            % (cls, l, t, w, h, extra, inner))


def _dots():
    """Traffic-light dot pair — `1466:163543` (card 1) / `1466:163180` (card 4)."""
    return _b(17.521, 22.591, 46.607, 7.524,
              _b(0, 0, 21.668, 5.532, svg(A_DOTL))
              + _b(25.012, 0, 21.668, 5.532, svg(A_DOTR)))


def _c1():
    """Card 1 media (1466:163144) — dashboard w/ server rack + RAM slider."""
    tick = ";background:var(--u-illus-tick)"
    on = ";background:var(--u-illus-tick-active)"
    stage = (
        _b(0, 2.727, 200, 168.268, svg(A_DASH1))          # 1466:163538 — cut by the media box
        + _dots()                                          # 1466:163543
        + _b(53.722, 33.636, 92.727, 85.455,               # 1466:163549 — declared overflow:clip
             _b(0, 4.641, 92.727, 78.818, svg(A_RACK1)), cls="sc-i sc-clip")
        + _b(23.722, 131.818, 150.909, 5.455,              # 1466:163574
             _b(0, 0.022, 150.909, 5.395, svg(A_RAIL)))
        + _b(25.540, 142.727, 0.909, 5.455, extra=tick)    # 1466:163575
        + _b(61.903, 142.727, 0.909, 5.455, extra=tick)    # 1466:163576
        + _b(98.267, 142.727, 0.909, 9.091, extra=on)      # 1466:163577
        + _b(134.631, 142.727, 0.909, 5.455, extra=tick)   # 1466:163578
        + _b(170.994, 142.727, 0.909, 5.455, extra=tick)   # 1466:163579
        + _b(94.631, 129.090, 9.091, 9.091,                # 1466:163580
             extra=on + ";border-radius:var(--u-illus-radius-knob)")
        + _b(41.903, 128.181, 25.455, 25.455,              # 1466:163581 — declared overflow:clip
             _b(4.114, 0, 17.227, 25.455, svg(A_CURSOR)), cls="sc-i sc-clip"))
    return _b(26.13, 25, 200, 160.714, stage)              # 1466:163537 — no clip


def _c2():
    """Card 2 media (1466:163146) — world map `1466:163271`, centred in the 252×186 box."""
    return _b(20.38, 38, 211.241, 110, svg(A_MAP))


def _c3():
    """Card 3 media (1466:163148) — server stack + restore badge.

    Paint order matters: bottom rack unit first, each higher unit painted over it.
    """
    # CLIP TEST (empirical, get_screenshot): 1466:163210 exported at ~141x102 against a
    # declared 111x102 with the badge fully drawn, while the control 1466:163144 — which
    # DOES declare overflow:clip — exported pinned at exactly 252x186 with its artwork cut.
    # Conclusion: "server" does NOT clip. The badge stays visible.
    server = (
        _b(0.961, 76.197, 82.194, 25.185, svg(A_C3_BL))     # 1466:163212
        + _b(28.430, 76.197, 82.194, 25.185, svg(A_C3_BR))  # 1466:163213
        + _b(1.078, 76.364, 109.394, 24.884, svg(A_C3_BD))  # 1466:163214
        + _b(0.961, 51.196, 82.194, 25.185, svg(A_C3_ML))   # 1466:163222
        + _b(28.430, 51.196, 82.194, 25.185, svg(A_C3_MR))  # 1466:163223
        + _b(1.078, 51.370, 109.394, 24.884, svg(A_C3_MD))  # 1466:163224
        + _b(0.961, 26.195, 82.194, 25.185, svg(A_C3_TL))   # 1466:163233
        + _b(28.430, 26.195, 82.194, 25.185, svg(A_C3_TR))  # 1466:163234
        # 32x32 viewBox drawn at 42.504x4.231 — the export already carries
        # preserveAspectRatio="none", so the non-uniform scale is exact.
        + _b(37.313, 37.303, 42.504, 4.231, svg(A_C3_LED_LONG))    # 1466:163235
        + _b(1.078, 26.369, 109.394, 24.974, svg(A_C3_TD))         # 1466:163236
        + _b(37.313, 37.303, 21.252, 4.231, svg(A_C3_LED_SHORT))   # 1466:163245
        + _b(0.961, 0.993, 109.662, 25.185, svg(A_C3_PLATE))       # 1466:163246
        + _b(66, 26, 75, 75, svg(A_C3_BADGE)))                     # 1466:163257 — +30px overhang
    stage = (_b(0.961, 0, 109.662, 25.185, svg(A_C3_PLATE))        # 1466:163259
             + _b(0, 24, 111, 102, server))                        # 1466:163210 — no clip
    return _b(70.625, 30, 111, 126, stage)                         # 1466:163209


def _c4_row(top):
    """Card 4 list row `1466:163158` / `1466:163169` — 167.355×47.486, pinned (content-derived).

    Figma lays this out with padding 7.538 + gaps 8.291 / 5.276 / 4.146; the offsets
    below are those gaps resolved, so nothing depends on flex rounding.
    """
    bar20 = ";background:var(--u-illus-bar-20);border-radius:var(--u-illus-radius-bar)"
    inner = (
        _b(7.538, 7.538, 32.572, 32.572,                   # 1466:163161 avatar
           extra=";background:var(--u-illus-avatar-bg);border-radius:var(--u-illus-radius-avatar)")
        + _b(48.401, 11.633, 75.609, 4.61,                 # 1466:163163
             extra=";background:var(--u-illus-bar-60);opacity:.8;"
                   "border-radius:var(--u-illus-radius-bar)")
        + _b(48.401, 21.519, 56.707, 4.61,                 # 1466:163164
             extra=";background:var(--u-illus-bar-80);opacity:.4;"
                   "border-radius:var(--u-illus-radius-bar)")
        + _b(48.401, 31.405, 29.396, 4.61, extra=bar20)    # 1466:163165 ─┐
        + _b(81.943, 31.405, 36.180, 4.61, extra=bar20)    #              ├ three bars
        + _b(122.269, 31.405, 29.045, 4.61, extra=bar20))  #             ─┘
    return _b(16.136, top, 167.355, 47.486, inner,
              extra=";background:var(--u-illus-row-bg);border-radius:var(--u-illus-radius-row)")


def _c4():
    """Card 4 media (1466:163150) — support agent + two list rows."""
    stage = (
        _b(0, 0, 200, 168.268, svg(A_DASH4))               # 1466:163153 — cut by the media box
        + _c4_row(40.570)                                  # 1466:163158
        + _c4_row(97.278)                                  # 1466:163169
        + _dots()                                          # 1466:163180
        + _b(41.903, 37.358, 110.909, 110.909,             # 1466:163186 — declared overflow:clip
             _b(9.537, 4.137, 92.327, 102.627, svg(A_AGENT))          # 1466:163187
             + _b(42.783, 65.510, 26.30, 26.35,                       # 1466:163191 glow box
                  _b(-64.96, -62.71, 156.278, 156.222, svg(A_GLOW))), # blur bleed, clipped
             cls="sc-i sc-clip"))
    return _b(25.88, 25, 200, 160.714, stage)              # 1466:163152 — no clip


# node ids, media node, title node/text, body node/text, clamped?, illustration
# BUG-5 (companion typo): card 1 says "CPUv" where it plainly means "vCPU" — left verbatim.
CARDS = [
    ("1457:113074", "1457:113075", "1466:163144", "1466:163781",
     "Easy Server Scaling",
     "Scale up RAM, CPUv &amp; Storage with <br class=\"setupcards__br\">one click, without altering"
     " existing <br class=\"setupcards__br\">configurations.",
     False, _c1),
    ("1457:113079", "1457:113080", "1466:163146", "1466:163780",
     "30+ Data Centers",
     "Deploy servers from anywhere to <br class=\"setupcards__br\">keep your applications fast &amp;"
     " <br class=\"setupcards__br\">accessible worldwide.",
     False, _c2),
    ("1457:113084", "1457:113085", "1466:163148", "1466:163778",
     "Full Server Backup",
     "Automatically schedule &amp; manage backup of entire server and ensure data recovery "
     "for any possible disaster.",
     True, _c3),
    ("1457:113089", "1457:113090", "1466:163150", "1466:163588",
     "Live Chat Support",
     "Our expert customer support is available to assist you with any queries &amp; issues "
     "through live chat or support ticket.",
     True, _c4),
]


def html():
    P = []
    add = P.append
    # BUG-3 has no bearing here; AMBIGUITY-4: node 1457:113065 carries no section heading
    # despite the "SETUP PROCESS" layer name, so section_head() is deliberately not called.
    add('<section class="setupcards" data-node="1457:113065">')
    add('  <div class="setupcards__list">')
    add('    <ol class="setupcards__grid" data-node="1457:113073">')
    for item_n, tm_n, media_n, txt_n, title, body, clamp, illus in CARDS:
        add('      <li class="setupcards__item" data-node="%s">' % item_n)
        add('        <span class="setupcards__tm" data-node="%s">' % tm_n)
        add('          <span class="setupcards__media" data-node="%s">%s</span>' % (media_n, illus()))
        add('        </span>')
        # BUG-1: cards 3 & 4 carry --clamp; the full sentence is still in the DOM.
        add('        <span class="setupcards__txt" data-node="%s">' % txt_n)
        add('          <h3 class="setupcards__t">%s</h3>' % title)
        add('          <p class="setupcards__d%s">%s</p>'
            % (" setupcards__d--clamp" if clamp else "", body))
        add('        </span>')
        add('      </li>')
    add('    </ol>')
    add('  </div>')
    add('</section>')
    return P
