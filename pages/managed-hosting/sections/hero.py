"""Hero — Figma 1457:111982 (1600 × 699).

Full-bleed band: the shared navbar instance (1457:112039) sits on top as page
chrome, a 616×339 text column at (199,180), and the isometric illustration
(1466:162597) free-floating at the right edge.

Hero content bottom is 180 + 339 = 519, leaving 180px of empty frame below it —
so the section height is pinned rather than content-derived.
"""
from common import svg, img, btn_primary

# Figma variables that only this page references (get_variable_defs @ 1457:111977).
TOKENS = [
    ("Color / Text (Managed Hosting)", [
        # Distinct from --color-text-secondary (Color/Text/text-secondary, #cbcfd5).
        ("--color-text-color-text-secondary", "#6a707e"),
    ]),
    ("Typography (Managed Hosting)", [
        ("--typography-size-text-heading-xlarge", "48px"),
    ]),
]

UNTOKENIZED = [
    ("--u-h1-xlarge-tracking", "-1.92px",
     "hero H1 letter-spacing — Figma text style letterSpacing -4 (i.e. -4%)"),
    ("--u-hero-eyebrow-leading", "9px",
     "breadcrumb chip line-height — Figma text-box-trim:trim-both caps the 12px text box at 9px"),
]

CSS = """/* ═══ 7. Hero (1457:111982 — 1600 × 699) ═══════════════════════════════ */
.mh-hero { position: relative; width: 1600px; height: 699px; flex: none; }

/* 1466:162597 plus its unclipped blur bleed; the export bakes in the #0f111e
   hero fill, so it is placed on the frame box, not the layer box. */
.mh-hero__illu { position: absolute; left: 675px; top: 0; width: 925px; height: 699px; }

.mh-hero__content { position: absolute; left: 199px; top: 180px; width: 616px; height: 339px;
                    padding-left: var(--spacing-lg);
                    display: flex; flex-direction: column; align-items: flex-start;
                    gap: var(--spacing-xs); }

/* Figma trims the text box to cap height, so the chip is 21px, not 26.4px. */
.mh-hero__eyebrow { display: flex; align-items: center; justify-content: center;
                    padding: 6px var(--spacing-xs); border-radius: var(--radius-xs);
                    background: var(--color-surface-old-surface-dark-teriary); flex: none; }
.mh-hero__eyebrow span { font-weight: var(--typography-weight-medium);
                         font-size: var(--typography-size-text-paragraph-xsmall);
                         line-height: var(--u-hero-eyebrow-leading);
                         color: var(--color-text-color-text-secondary-inverse); white-space: nowrap; }

.mh-hero__body  { display: flex; flex-direction: column; align-items: flex-start;
                  gap: var(--spacing-lg); width: 592px; }
.mh-hero__stack { display: flex; flex-direction: column; align-items: flex-start;
                  gap: var(--spacing-md); width: 592px; }

.mh-hero__h1 { width: 592px; height: 106px; font-weight: var(--typography-weight-regular);
               font-size: var(--typography-size-text-heading-xlarge); line-height: 1.1;
               letter-spacing: var(--u-h1-xlarge-tracking);
               color: var(--color-text-color-text-primary-inverse); white-space: nowrap; }
.mh-hero__h1 .t-serif { font-family: "Hedvig Letters Serif", Georgia, "Times New Roman", serif;
                        font-size: inherit; line-height: 1.1;
                        color: var(--color-text-color-text-brand); }

.mh-hero__sub { width: 481px; height: 42px; color: var(--color-text-color-text-secondary); }

.mh-hero__list { display: flex; flex-direction: column; align-items: flex-start;
                 gap: var(--spacing-md); }
.mh-hero__list li { display: flex; align-items: center; gap: var(--spacing-xs); height: 21px; }
.mh-hero__list .ico { position: relative; flex: none; width: 20px; height: 20px; }
.mh-hero__list .ico > svg { width: 100%; height: 100%; }
.mh-hero__list span { color: var(--color-text-color-text-tertiary-inverse); white-space: nowrap; }

.mh-hero__cta { display: flex; align-items: flex-start; justify-content: center; flex: none; }
/* Figma measures the button at 194px; Google Fonts Inter renders the same 19
   characters ~3px wider, so the box is pinned and the label centres inside it. */
.mh-hero__cta .btn { width: 194px; }

/* ── Responsive ─────────────────────────────────────────────────────────────
   Nothing above this line is touched: every rule below lives in a media query
   with a max-width < 1600, so the ≥1600 Figma geometry the numeric harness
   measures is bit-identical.  Gutters are literal (40/24/16) to match the
   central --gutter contract without depending on the token existing yet. */

/* Fluid desktop.  The Figma layout pins the hero to 699px and the headline to
   106px because at exactly 1600 the copy is known never to wrap.  Both pins go,
   so the section height is content-derived from here down.  The illustration
   stays right-pinned but is now sized off the space LEFT OVER after the 616px
   text column, which is what stops it sliding across the copy. */
@media (max-width: 1599px) {
  .mh-hero { width: 100%; height: auto; padding: 180px 40px; }
  /* object-fit:contain never crops; the export bakes in the #0f111e hero fill,
     so the letterbox bands are the same colour as the band behind them. */
  .mh-hero__illu { left: auto; right: 0; top: 0;
                   width: calc(100% - 700px); max-width: 925px; height: 100%;
                   object-fit: contain; object-position: right center; }
  .mh-hero__content { position: static; width: 100%; max-width: 616px; height: auto;
                      padding-left: 0; }
  .mh-hero__body, .mh-hero__stack { width: 100%; }
  /* height:106px and white-space:nowrap are ≥1600-only fidelity pins — release
     both or the headline is clipped the moment it needs a second line. */
  .mh-hero__h1 { width: 100%; height: auto; white-space: normal;
                 font-size: clamp(32px, 3.4vw, 48px); letter-spacing: -0.04em; }
  .mh-hero__h1 .t-serif { line-height: inherit; }
  .mh-hero__sub { width: 100%; max-width: 481px; height: auto; }
  .mh-hero__list li { height: auto; }
}

/* Tablet — no room left for a side-by-side illustration, so it drops below the
   copy (the 375 reference does the same: text block, then the visual). */
@media (max-width: 1024px) {
  .mh-hero { padding: 132px 24px 96px;
             display: flex; flex-direction: column; align-items: flex-start; gap: 40px; }
  .mh-hero__content { order: 1; }
  .mh-hero__illu { position: static; order: 2; align-self: center;
                   width: 100%; max-width: 560px; height: auto; }
}

/* Mobile (375 reference).  H1 48 → 32 / 1.2 / -3%, authored <br>s neutralised
   so the headline and sub-head wrap to the 343px content column. */
@media (max-width: 767px) {
  .mh-hero { padding: 108px 16px 72px; gap: var(--spacing-xxl); }
  .mh-hero__br { display: none; }
  .mh-hero__h1 { font-size: 32px; line-height: 1.2; letter-spacing: -0.03em; }
  .mh-hero__sub { max-width: none; }
  .mh-hero__illu { max-width: 100%; }
  .mh-hero__list li { align-items: flex-start; }
  .mh-hero__list .ico { margin-top: 1px; }
  .mh-hero__list span { white-space: normal; }
  /* the 194px pin exists to reproduce Figma's measurement; at 375 let the real
     label decide, otherwise .btn's overflow:hidden eats the last glyph. */
  .mh-hero__cta .btn { width: auto; }
}
"""

CHECK = "16e2873c8ca86fb168e4d2809c61134c62ba770e.svg"


def html():
    P = []
    add = P.append
    add('<section class="mh-hero" data-node="1457:111982">')
    add('  <img class="mh-hero__illu" src="%s" alt="" width="925" height="699">'
        % img("managed-hero-illustration@2x.jpg").split('src="')[1].split('"')[0])
    add('  <div class="mh-hero__content" data-node="1457:162423">')
    add('    <div class="mh-hero__eyebrow" data-node="1457:162572">'
        '<span>xCloud MANAGED SERVER</span></div>')
    add('    <div class="mh-hero__body" data-node="1457:162429">')
    add('      <div class="mh-hero__stack" data-node="1457:162430">')
    # Figma breaks after "Managed", not after the serif run.
    # .mh-hero__br is the neutralisation hook — the breaks are Figma's, and below
    # 768 the copy has to be free to wrap on its own.  The space before each <br>
    # is deliberate: white-space:normal strips a run of spaces at the end of a
    # line, so it changes nothing while the break is live, but it is the word gap
    # once the break is display:none.
    add('        <h1 class="mh-hero__h1" data-node="1457:162431">'
        '<span class="t-serif">High Performance </span>Managed '
        '<br class="mh-hero__br">Hosting For WordPress</h1>')
    add('        <p class="mh-hero__sub text-paragraph-medium" data-node="1457:162432">'
        'Experience ultra speed, top notch security and stable hosting service '
        '<br class="mh-hero__br">with xCloud Managed Server.</p>')
    add('        <ul class="mh-hero__list text-paragraph-medium">')
    for node, label in (("1457:162590", "No Restrictions On Traffic &amp; Sites."),
                        ("1457:162591", "Full Root Access On Your Servers")):
        add('          <li data-node="%s"><span class="ico">%s</span><span>%s</span></li>'
            % (node, svg(CHECK), label))
    add('        </ul>')
    add('      </div>')
    # The label's trailing space is real in Figma — without it the button is 190px, not 194px.
    add('      <div class="mh-hero__cta" data-node="1457:162433">%s</div>'
        % btn_primary("Starts at $5/Month&nbsp;"))
    add('    </div>')
    add('  </div>')
    add('</section>')
    return P
