"""Unlock The Power Of… rewards card grid — Figma 1466:164181 (1200×526)."""
from common import svg, section_head

# ── Copy, verbatim from get_design_context ───────────────────────────────────
PARA = ("Get the best out of WordPress with hassle-free managed hosting, offering "
        "unlimited perks and advanced features at your fingertips while we handle "
        "the technicalities.")

# (figma node, label).  Row 1 then row 2, left to right.
CARDS_ROW1 = [
    ("1466:164263", "Lightning Fast Speed"),
    ("1466:164352", "Ready-To-Go WordPress"),
    ("1466:164361", "Intuitive Control Panel"),
    # BUG(design): Figma authors this label as two paragraphs inside ONE text node
    # (`Constant Server & ` / `Site Monitoring`), so they are consecutive lines of
    # a single 1.6-leading block — NOT two children separated by the 8px gap.
    # Reproduced as one <p> with an explicit <br> (card is white-space:nowrap).
    ("1466:164343", "Constant Server &amp; <br>Site Monitoring"),
]
CARDS_ROW2 = [
    ("1466:164397", "Enterprise Grade Security"),
    ("1466:164370", "Unlimited Free Migration"),
    ("1466:164388", "xCloud Managed Email Service"),
    ("1466:164379", "Pay-As-Go Payment Policy"),
]

CSS = """/* ═══ Rewards card grid (1466:164181) ═══════════════════════════════════ */
:root {
  /* untokenized — no Figma variable exists for any of these */
  --u-gap-48: 48px;      /* section/column gap; Figma Spacing tops out at xxl = 32px */
  --u-env-stroke: 1.5px; /* info-card envelope body stroke width */
  --u-env-radius: 1.5px; /* info-card envelope body corner radius */
}
.rewards { display: flex; flex-direction: column; align-items: flex-start; gap: var(--u-gap-48);
           width: 1200px; height: 526px; flex: none; }

/* Shared section heading — lifted verbatim from build.py's page CSS so this
   module is self-contained.  Sibling section modules that also call
   common.section_head() emit the identical block; duplicate identical rules are
   idempotent in CSS. */
/* .sec-head / .t-plain / .t-serif live in common.CSS_SECTION_HEAD */
/* Figma applies the -3% (−1.08px) tracking of Heading/text-heading-medium to ALL
   three spans; build.py's global .t-serif omits it, so scope the correction here
   rather than editing the shared rule out from under the sibling pages. */
.rewards .t-serif { letter-spacing: -1.08px; }

/* 8-card border-collapse grid (1466:164330) */
.icards { display: flex; flex-direction: column; align-items: flex-start;
          width: 100%; height: 343px; flex: none; }
.icards__row { display: flex; align-items: flex-start; width: 100%; height: 172px; flex: none; }
.icards__row--1 { margin-bottom: -1px; }   /* 172 + 172 − 1 = 343 */
.icard { display: flex; flex-direction: column; align-items: center; justify-content: center;
         gap: var(--spacing-md); width: 300.75px; height: 172px; padding: var(--spacing-xxl);
         margin-right: -1px; overflow: hidden; flex: none;
         background: var(--color-surface-old-surface-dark-primary);
         border: 1px solid var(--color-border-old-border-tertiary); }
.icard:last-child { margin-right: 0; }     /* 4 × 300.75 − 3 = 1200 */
.icard__lbl { display: flex; flex-direction: column; align-items: center;
              gap: var(--spacing-xs); width: 100%; flex: none; }
.icard__lbl p { text-align: center; white-space: nowrap;
                color: var(--color-text-color-text-primary-inverse); }

/* Info-card icon: 40×40 bordered frame → 24×24 art box → envelope body + flap */
.icard__ico { position: relative; width: 40px; height: 40px; overflow: hidden; flex: none;
              border-radius: var(--radius-xs);
              border: 1px solid var(--color-border-old-border-tertiary); }
/* not centred in Figma (6.63,7 rather than 8,8) — reproduced, see BUG note in html() */
.icard__ico > i { position: absolute; left: 6.63px; top: 7px; width: 24px; height: 24px; display: block; }
.env-body { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%);
            width: 18px; height: 14px; border-radius: var(--u-env-radius);
            border: var(--u-env-stroke) solid var(--color-icon-icon-secondary-inverse); }
.env-flap { position: absolute; left: 3.51px; top: 5.47px; width: 16.924px; height: 7.582px; }
.env-flap > span { position: absolute; inset: -9.89% -4.43% -3.37% -4.43%; }
.env-flap svg { width: 100%; height: 100%; }

/* Info Card — hover.  Figma demonstrates the state by painting card 3
   (1466:164361) in the hovered variant at rest; every card is really the same
   component, so the state belongs on :hover and no card ships pre-hovered.
   Card surface -> secondary, icon frame gains the primary surface as a fill,
   envelope goes icon-secondary-inverse -> icon-primary-inverse.  Figma exports
   the hovered envelope separately (fd191216…, identical geometry, stroke
   #F8F9FC); we recolour the base export to the same token instead. */
.icard { transition: background-color 120ms ease; }
.icard:hover { background: var(--color-surface-old-surface-dark-secondary); }
.icard:hover .icard__ico { background: var(--color-surface-old-surface-dark-primary); }
.icard:hover .env-body { border-color: var(--color-icon-primary-inverse); }
.icard:hover .env-flap svg path { stroke: var(--color-icon-primary-inverse); }

/* ── Responsive ─────────────────────────────────────────────────────────────
   Everything below this line is media-query-only; nothing above it is touched,
   so the >=1600 layout is bit-for-bit the Figma frame.

   Card-seam strategy.  At >=1600 the collapsed border is faked with
   margin-right:-1px per card + margin-bottom:-1px on row 1, which only adds up
   because the grid is exactly 4x2.  Once the column count changes that trick
   produces doubled seams and a 1px overhang, so below 1600 the two Figma rows
   become `display:contents` and .icards becomes a real grid: every cell paints
   only its TOP and LEFT border and the container paints the RIGHT and BOTTOM
   edge.  That yields exactly one hairline per seam at any column count, with no
   negative margins at all.  align-items:stretch is required — a grid's default
   from the flex rule above would be `flex-start`, which lets cells in the same
   row differ in height and breaks the seam. */
@media (max-width: 1599px) {
  .rewards { width: 100%; height: auto; }
  /* section_head() writes the Figma box as INLINE styles, so releasing the pins
     from a stylesheet needs !important — there is no lower-specificity route. */
  .rewards .sec-head { height: auto !important; }
  .rewards .sec-head__title { width: 100% !important; height: auto !important; }
  .rewards .sec-head__title > .ttl { white-space: normal; }
  .rewards .sec-head__body { width: 100%; max-width: 548px; }
  .rewards .sec-head__body p { width: 100% !important; }

  .icards { display: grid; grid-template-columns: repeat(4, 1fr); align-items: stretch;
            height: auto;
            border-right: 1px solid var(--color-border-old-border-tertiary);
            border-bottom: 1px solid var(--color-border-old-border-tertiary); }
  .icards__row { display: contents; }
  .icard { width: auto; height: auto; min-height: 172px; margin-right: 0;
           border-width: 1px 0 0 1px; }
  /* nowrap is a >=1600 fidelity device; below it the labels must be free to wrap
     or .icard's own overflow:hidden would clip them */
  .icard__lbl p { white-space: normal; }
}
@media (max-width: 1024px) {
  .icards { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 767px) {
  .rewards { gap: var(--spacing-xxl); }
  /* mobile type ramp (731:86719): text-heading-small 32 / 1.2 / -3% */
  .rewards .t-plain, .rewards .t-serif { font-size: 32px; letter-spacing: -0.96px; }
  .rewards .t-serif { line-height: 1.2; }
  /* The 375 reference keeps this grid 2-up (731:88853 — two 172×132 cards at
     x=0 and x=171, same -1px seam), so it stays two columns at mobile and the
     label is allowed to wrap instead of forcing a single column. */
  .icards { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .icard { min-height: 132px; padding: var(--spacing-md) var(--spacing-xs); }
  .icard__lbl p { white-space: normal; font-size: var(--typography-size-text-paragraph-medium); }
}
"""


def _icon():
    """Info-card icon (I…;1343:72733).  svg() uniquifies ids, so call per card."""
    return ('<span class="icard__ico"><i>'
            '<span class="env-body"></span>'
            '<span class="env-flap"><span>%s</span></span>'
            '</i></span>' % svg("3243875f90e419183aa64343866270de263d89a3.svg"))


def html():
    P = []
    add = P.append
    add('<section class="rewards" data-node="1466:164181">')

    # Heading block (1466:164182) — pinned to 135px even though its content is
    # 138px (80 + 16 + 42); the paragraph's last line deliberately overflows 3px
    # into the 48px gap.  Plain → serif → <br> → plain, no eyebrow.
    head = section_head(None, "Unlock The Power Of ", "Managed WordPress ", PARA, 608,
                        head_w=700, sec_h=135, title_h=80, serif_lh="1.1",
                        tail="<br>Hosting With Unlimited Rewards",
                        extra=' data-node="1466:164182"')
    head = head.replace('<h2 class="sec-head__title"',
                        '<h2 data-node="1466:164184" class="sec-head__title"', 1)
    head = head.replace('<div class="sec-head__body"',
                        '<div data-node="1466:164186" class="sec-head__body"', 1)
    add("  " + head)

    # BUG(design): all eight cards render the SAME envelope icon — every card is an
    # instance of one component with the icon slot left at its master default
    # ("Icon - Manage Your Inbox").  Semantically wrong for "Lightning Fast Speed",
    # "Enterprise Grade Security" etc.  Reproduced as-is.
    # BUG(design): that 24×24 icon sits at left:6.63 top:7 inside its 40×40 frame;
    # centred would be 8,8.  Reproduced exactly — it is what renders.
    add('  <div class="icards" data-node="1466:164330">')
    for i, (rnode, cards) in enumerate((("1466:164280", CARDS_ROW1),
                                        ("1466:164297", CARDS_ROW2)), start=1):
        add('    <div class="icards__row icards__row--%d" data-node="%s">' % (i, rnode))
        for cnode, label in cards:
            add('      <div class="icard" data-node="%s">%s'
                '<div class="icard__lbl"><p class="text-paragraph-large-emp">%s</p></div>'
                '</div>' % (cnode, _icon(), label))
        add('    </div>')
    add('  </div>')

    add('</section>')
    return P
