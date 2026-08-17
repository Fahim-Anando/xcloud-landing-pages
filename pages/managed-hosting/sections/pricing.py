"""Pricing container — Figma 1457:113242 (1200×2312)."""
from common import svg, img, data_uri, E, btn_primary, section_head

CSS = """/* ═══ Pricing (1457:113242) ═════════════════════════════════════════════ */

/* untokenized ─ values with no Figma variable (see build report) */
:root {
  --u-toggle-pill-radius: 6px;                            /* toggle pill corner (no radius token) */
  --u-toggle-shadow: 0 1px 2px rgba(167,174,181,0.32);    /* BUG-4: ghost pill drop-shadow */
}

/* ── shared section heading, lifted verbatim from build.py §8 ───────────────
   section_head() lives in common.py but its CSS does not, so every module that
   calls it carries this block.  The rules are byte-identical wherever they are
   repeated, so duplicate copies on the page are inert. */
/* .sec-head / .t-plain / .t-serif live in common.CSS_SECTION_HEAD */

/* ── frame ─────────────────────────────────────────────────────────────────
   BUG-2: 1466:163808 is 1169 wide at x=24 inside a 1200 container, so every
   centred child (eyebrow / heading / paragraph / toggle / slider) centres on
   x=608.5 while the plan grid centres on x=600 — the head and slider sit 8.5px
   right of the cards.  Kept literal; do not "fix" the offset. */
.pricing { position: relative; width: 1200px; height: 2312px; flex: none; }
.pricing__wrap { position: absolute; left: 24px; top: 0; width: 1169px; height: 2270px; }
.pricing__head { position: absolute; left: 0; top: 0; width: 1169px; height: 181px; }
.pricing__body { position: absolute; left: 0; top: 229px; width: 1169px; height: 2041px; }

/* ── toggle + slider group (1466:163829) ─────────────────────────────────── */
.slider-group { position: absolute; left: 8.5px; top: 0; width: 1152px; height: 160px;
                display: flex; flex-direction: column; align-items: center; gap: var(--spacing-xxl); }

/* ── Managed / Self-Managed toggle (1466:163823) ─────────────────────────── */
.toggle { display: flex; align-items: center; gap: var(--spacing-xxs); width: 361px; height: 40px;
          padding: var(--spacing-padding-xxs); border-radius: var(--radius-xs); overflow: hidden; flex: none;
          background: var(--color-surface-old-surface-dark-secondary); }
/* Figma strokes do not grow a frame: the pill is 32px tall INCLUDING its 1px border. */
.toggle__pill { display: flex; flex-direction: column; align-items: center; justify-content: center;
                height: 32px; padding: var(--spacing-padding-xs) var(--spacing-sm);
                border-radius: var(--u-toggle-pill-radius); overflow: hidden; flex: none;
                box-sizing: border-box;
                font-weight: var(--pr-typo-font-weight-font-weight-regular);
                font-size: var(--typography-size-text-paragraph-medium); line-height: 1.5;
                white-space: nowrap; }
/* BUG-4: the ghost pill carries a drop-shadow but NO background, so the shadow
   renders against nothing — a "selected" state that lost its fill. */
.toggle__pill--ghost { width: 184px; color: var(--color-text-color-text-tertiary-inverse);
                       filter: drop-shadow(var(--u-toggle-shadow)); }
.toggle__pill--on { width: 165px; color: var(--color-text-color-text-primary-inverse);
                    background: var(--color-surface-old-surface-dark-primary);
                    border: 1px solid var(--color-border-old-border-tertiary); }

/* ── RAM slider (1466:163809) — lifted from build.py §9d ──────────────────
   The track has no filled/progress portion: a flat 8px bar with a floating knob. */
.slider { position: relative; width: 1152px; height: 88px; flex: none; }
.slider__track { position: absolute; left: 0; top: 6px; width: 1152px; display: flex; flex-direction: column; gap: 26px; }
.slider__bar { width: 100%; height: 8px; border-radius: var(--radius-xs);
               background: var(--color-surface-old-surface-dark-teriary); flex: none; }
.slider__ticks { display: flex; align-items: center; justify-content: space-between; width: 100%;
                 padding: 0 var(--spacing-lg); }
.slider__ticks span { font-size: var(--typography-size-text-paragraph-medium); line-height: 1.5; white-space: nowrap;
                      font-weight: var(--pr-typo-font-weight-font-weight-regular); color: var(--color-text-color-text-tertiary); }
.slider__ticks .on { font-weight: var(--pr-typo-font-weight-font-weight-medium); color: var(--color-text-color-text-brand); }
.slider__knob { position: absolute; left: 547px; top: 0; width: 20px; height: 20px; }
.slider__knob svg { position: absolute; inset: -25%; width: 30px; height: 30px; }

/* ── plan cards (1457:113263 / 1457:113264) — lifted from build.py §9d ──── */
.plans-wrap { position: absolute; left: 0; top: 184px; width: 1169px; height: 1857px; }
.plans { position: absolute; left: -24px; top: 0; width: 1200px; height: 1857px; }
.plan { position: absolute; width: 399.336px; height: 371px; display: flex; flex-direction: column;
        align-items: flex-start; background: var(--color-surface-old-surface-dark-primary);
        border-right: 1px solid var(--color-border-old-border-tertiary);
        border-top: 1px solid var(--color-border-old-border-tertiary); }
.plan--first { width: 399.328px; border-left: 1px solid var(--color-border-old-border-tertiary); }
.plan__head { display: flex; align-items: center; justify-content: space-between; width: 100%; height: 48px;
              min-height: 24px; padding: var(--spacing-padding-md) 20px var(--spacing-padding-xs); flex: none; }
.plan__name { font-weight: var(--typography-weight-medium); font-size: var(--typography-size-text-paragraph-xsmall);
              line-height: 12px; color: var(--color-text-color-text-secondary-inverse); white-space: nowrap; }
.plan__badge { padding: 2px var(--spacing-xs); border-radius: 999px; background: var(--color-text-color-text-brand);
               font-weight: var(--pr-typo-font-weight-font-weight-regular); font-size: var(--typography-size-text-paragraph-xsmall); line-height: 1.6;
               color: var(--chrome-color-9); white-space: nowrap; flex: none; }
.plan__price { display: flex; align-items: flex-start; gap: 8.07px; width: 100%; height: 57px; flex: none;
               padding-left: 20.05px; border-bottom: 1px solid var(--color-border-old-border-tertiary); }
.plan__amount { font-weight: var(--typography-weight-regular); font-size: var(--u-price-size);
                line-height: 39.68px; letter-spacing: -3px; flex: none;
                color: var(--color-text-color-text-primary-inverse); white-space: nowrap; }
.plan__per { margin-top: 16.16px; font-weight: var(--typography-weight-regular);
             font-size: var(--typography-size-text-paragraph-small); line-height: 21px; flex: none;
             color: var(--color-text-color-text-tertiary-inverse); white-space: nowrap; }
.plan__feats { display: flex; flex-direction: column; gap: var(--spacing-xs); align-items: flex-start;
               flex: 177 0 0; min-height: 0; width: 100%; padding: 20px; }
.plan__feats li { display: flex; gap: var(--spacing-xs); align-items: flex-start; width: 100%; flex: none; }
.plan__feats .ic { display: flex; align-items: flex-start; padding-top: 2px; flex: none; }
.plan__feats .ic svg { width: 18px; height: 18px; }
.plan__feats span { font-weight: var(--typography-weight-regular); font-size: var(--typography-size-text-paragraph-small);
                    line-height: 21px; color: var(--color-text-color-text-secondary-inverse); white-space: nowrap; }
.plan__foot { display: flex; flex-direction: column; align-items: flex-start; width: 100%; padding: 20px; flex: none;
              border-top: 1px solid var(--color-border-old-border-tertiary); }
.plan__cta { display: flex; align-items: center; justify-content: center; gap: var(--spacing-xs);
             width: 359px; height: 48px; border-radius: var(--radius-xs); box-sizing: border-box;
             background: var(--color-surface-old-surface-dark-secondary);
             border: 1px solid var(--color-border-old-border-tertiary); flex: none; }
.plan__cta span { font-weight: var(--typography-weight-medium); font-size: var(--typography-size-text-paragraph-small);
                  line-height: 16.8px; color: var(--color-surface-surface-white); white-space: nowrap; }
.plan__cta svg { width: 16px; height: 16px; }
.plan__cta:hover { background: var(--color-surface-old-surface-dark-teriary); }
.pricing__note { position: absolute; left: 273.215px; top: 2270px; width: 653.57px; height: 42px;
                 display: flex; flex-direction: column; align-items: center; }
.pricing__note p { width: 654px; text-align: center; color: var(--color-text-color-text-tertiary-inverse); }

/* ═══ Responsive ══════════════════════════════════════════════════════════
   Everything below this line lives inside a media query, so the >=1600px
   render is bit-for-bit the Figma frame above.  Three jobs, in order:
     1. release the absolute scaffolding (the frame is pinned to Figma's
        1200x2312 box and every child is placed by hand inside it),
     2. turn the 15 hand-placed cards into a real grid that re-columns,
     3. keep the 9-step RAM slider usable once it no longer fits.            */

/* ── fluid desktop: unpin the frame, keep the 3-up grid ─────────────────── */
@media (max-width: 1599px) {
  .pricing { width: 100%; height: auto; }
  /* Every one of these is position:absolute with a pinned px width/height in
     the block above; static + 100% + auto is what "release the pin" means. */
  .pricing__wrap, .pricing__head, .pricing__body,
  .slider-group, .plans-wrap, .plans, .pricing__note {
    position: static; width: 100%; height: auto; }
  /* gaps the absolute tops used to encode: 229-181, 184-160, note at 2270 */
  .pricing__body { margin-top: 48px; }
  .plans-wrap    { margin-top: 32px; }
  .pricing__note { margin-top: 40px; }
  .pricing__note p { width: 100%; }

  /* section_head() writes Figma's measured box as an inline style, so the
     override has to out-rank it.  The authored <br> wrap points stay, they
     just stop being the only permitted breaks. */
  .pricing .sec-head          { height: auto !important; }
  .pricing .sec-head__title   { width: 100% !important; height: auto !important; }
  .pricing .sec-head__title > .ttl { white-space: normal; }
  .pricing .sec-head__body    { width: 100%; }
  .pricing .sec-head__body p  { width: 100% !important; }

  /* Slider: the knob is pinned at 547px on a 1152px track — re-express that
     as the same fraction so it keeps pointing at "16 GB" at any width. */
  .slider        { width: 100%; }
  .slider__track { width: 100%; }
  .slider__knob  { left: 47.4826%; }

  /* Plan grid.  The 15 <article>s carry inline left/top; position:static
     makes those inert, no !important needed.  Borders are collapsed by
     giving every card a top+right border and the leading column a left one. */
  .plans { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .plan, .plan--first { position: static; width: auto; height: auto; }
  .plan { border-left: 0; }
  .plan:nth-child(3n+1) { border-left: 1px solid var(--color-border-old-border-tertiary); }
  /* flex:177 0 0 sizes the feature list off a 371px card; with an auto-height
     card that basis of 0 collapses it, so grow from content instead. */
  .plan__feats { flex: 1 0 auto; }
  .plan__cta   { width: 100%; }
}

/* ── tablet: 2-up cards ─────────────────────────────────────────────────── */
@media (max-width: 1024px) {
  .plans { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .plan:nth-child(3n+1) { border-left: 0; }
  .plan:nth-child(2n+1) { border-left: 1px solid var(--color-border-old-border-tertiary); }
  .plan__feats span { white-space: normal; }
  /* 4x300.75 tabs-style rows are gone here; the toggle still fits at 1024. */
}

/* ── mobile (375 reference): 1-up cards, scrollable slider ──────────────── */
@media (max-width: 767px) {
  .plans { grid-template-columns: minmax(0, 1fr); }
  /* :nth-child(n) matches everything at the same specificity as the 2-up and
     3-up column rules above, so it reliably re-adds the left border. */
  .plan:nth-child(n)          { border-left: 1px solid var(--color-border-old-border-tertiary); }
  .plan:last-child            { border-bottom: 1px solid var(--color-border-old-border-tertiary); }

  /* Toggle: 361px fixed is 18px wider than the 343 content column.  Both
     labels are nowrap and "xCloud Managed Server" needs 154px, so the chrome
     around them has to give up 8px for the pair to fit two-up at 375. */
  .toggle { width: 100%; max-width: 361px; padding: 2px; gap: 2px; }
  .toggle__pill--ghost, .toggle__pill--on { width: auto; flex: 1 1 0; min-width: 0;
                                            padding-inline: var(--spacing-xxs); }

  /* The 9-step slider cannot fit 375: nine nowrap labels need ~560px.  The
     mobile reference drops the slider entirely rather than solving it, so
     this is a judgement call — keep all nine steps and scroll them inside
     .slider rather than letting them push the page sideways.  .slider__scroll
     exists only to be the scroll canvas: it is unpositioned and empty of
     in-flow content at >=1600, so it is inert there. */
  .slider { height: 93px; overflow-x: auto; overflow-y: hidden;
            overscroll-behavior-x: contain; -webkit-overflow-scrolling: touch; }
  .slider__scroll { position: relative; min-width: 560px; height: 93px; }
  /* +5px on both so the knob's -25% glow ring is not clipped by overflow. */
  .slider__track { top: 11px; }
  .slider__knob  { top: 5px; }

  /* mobile type ramp (731:86719): text-heading-small 32 / 1.2 / -3%.
     Colours are untouched — the reference is a light-theme page. */
  .pricing .t-plain, .pricing .t-serif { font-size: 32px; letter-spacing: -0.03em; }
  .pricing .t-serif { line-height: 1.2 !important; }
}
"""

RAM_STEPS = ["1 GB", "2 GB", "4 GB", "8 GB", "16 GB", "32 GB", "48 GB", "58 GB", "64 GB"]

# BUG-5 — copy bugs carried over verbatim from the sibling WordPress page; do NOT fix:
#   Lite price "$7.5" (no cents) · Business feature 1 is bare "16" and feature 3 "6vCPU"
#   · Business Plus "Bandwidth: 6 TB" (inverted) · "NvMe" on Elite/Titanium/Ultimate/
#   Ultimate PLUS/Quantum (vs "NVMe" on Lite/Personal/Growing).
PRICING = [
    ("1457:113265", "Newcomer", False, "$5.00",
     ["1 GB Ram", "25 GB SSD", "1 vCPU", "1 TB Bandwidth", "Unlimited Sites"]),
    ("1457:113310", "Lite", True, "$7.5",
     ["1 GB Ram", "32 GB NVMe SSD", "1 vCPU", "1 TB Bandwidth", "Unlimited Sites"]),
    ("1457:113356", "Basic", False, "$12.00",
     ["2 GB Ram", "55 GB SSD", "1 vCPU", "2 TB Bandwidth", "Unlimited Sites"]),
    ("1457:113400", "Personal", True, "$20.00",
     ["2 GB Ram", "80 GB NVMe SSD", "2 vCPU", "3 TB Bandwidth", "Unlimited Sites"]),
    ("1457:113446", "Standard", False, "$24.00",
     ["4 GB Ram", "80 GB SSD", "2 vCPU", "3 TB Bandwidth", "Unlimited Sites"]),
    ("1457:113490", "Growing", True, "$30.00",
     ["4 GB Ram", "128 GB NVMe SSD", "2 vCPU", "3 TB Bandwidth", "Unlimited Sites"]),
    ("1457:113536", "Professional", False, "$45.00",
     ["8 GB Ram", "160 GB SSD", "4 vCPU", "4 TB Bandwidth", "Unlimited Sites"]),
    ("1457:113581", "Elite", True, "$50.00",
     ["8 GB Ram", "256 GB NvMe SSD", "3 vCPU", "4 TB Bandwidth", "Unlimited Sites"]),
    ("1457:113626", "Business", False, "$88.00",
     ["16", "320 GB SSD", "6vCPU", "5 TB Bandwidth", "Unlimited Sites"]),
    ("1457:113671", "Titanium", True, "$100.00",
     ["16 GB Ram", "384 GB NvMe SSD", "4 vCPU", "5 TB Bandwidth", "Unlimited Sites"]),
    ("1457:113716", "Business Plus", False, "$196.00",
     ["32 GB Ram", "640 GB SSD", "8 vCPU", "Bandwidth: 6 TB", "Unlimited Sites"]),
    ("1457:113760", "Ultimate", True, "$200.00",
     ["32 GB Ram", "512 GB NvMe SSD", "8 vCPU", "7 TB Bandwidth", "Unlimited Sites"]),
    ("1457:113806", "Ultimate PLUS", True, "$310.00",
     ["48 GB Ram", "768 GB NvMe SSD", "12 vCPU", "8 TB Bandwidth", "Unlimited Sites"]),
    ("1457:113852", "Quantum", True, "$395.00",
     ["58 GB Ram", "1024 GB NvMe SSD", "16 vCPU", "9 TB Bandwidth", "Unlimited Sites"]),
    ("1457:113898", "Business Max", False, "$399.00",
     ["64 GB Ram", "1280 GB SSD", "16 vCPU", "10 TB Bandwidth", "Unlimited Sites"]),
]

A_KNOB = "27f954997207d634bf54d0318b96e98c4e962bd1.svg"   # slider knob w/ glow ring, 30×30
A_CHECK = "fc7710fa1d65fb1ace22181c9a92a19002d54594.svg"  # feature checkmark, 18×18
A_ARROW = "34af376647211e8270c9150f61ee4b149966e916.svg"  # "Get started" chevron, 16×16


def html():
    P = []
    add = P.append
    add('<section class="pricing" data-node="1457:113242">')
    # BUG-3: 1457:113249 "Frame 2147258704" (x=24 y=229 1152×88) is a completely empty
    # ghost sitting where the pre-toggle slider used to be — deliberately not rendered.
    add('  <div class="pricing__wrap" data-node="1466:163808">')

    # ── section head (1457:113243) ──────────────────────────────────────────
    add('    <div class="pricing__head">%s</div>' % section_head(
        "PRICING", "Better Performance at Affordable Pricing<br>Plans ", "for WordPress Websites",
        "Blog, website, or online store, we&rsquo;ve got a plan that fits perfectly. Flexible, simplified "
        "solutions for your web presence and commerce needs",
        494, head_w=676, sec_h=181, title_h=86, extra=' data-node="1457:113243"'))

    add('    <div class="pricing__body" data-node="1466:163830">')

    # ── toggle + slider (1466:163829) ───────────────────────────────────────
    add('      <div class="slider-group" data-node="1466:163829">')
    # BUG-4: on a page titled "Managed Hosting" the SELECTED pill is "Self-Managed
    # Server" (dark fill + border + #f8f9fc label) while "xCloud Managed Server" is
    # the dim ghost. Reproduced exactly as Figma has it.
    add('        <div class="toggle" data-node="1466:163823">')
    add('          <button class="toggle__pill toggle__pill--ghost" type="button" data-node="1466:163824">'
        'xCloud Managed Server</button>')
    add('          <button class="toggle__pill toggle__pill--on" type="button" data-node="1466:163826">'
        'Self-Managed Server</button>')
    add('        </div>')
    add('        <div class="slider" data-node="1466:163809">')
    # .slider__scroll carries no styling above 767px — it is an unpositioned,
    # in-flow-empty block, so track and knob still resolve against .slider and
    # the Figma geometry is untouched.  Below 767 it becomes the scroll canvas
    # that the nine RAM steps ride on.
    add('          <div class="slider__scroll">')
    add('            <div class="slider__track">')
    add('              <div class="slider__bar" data-node="1466:163811"></div>')
    add('              <div class="slider__ticks" data-node="1466:163812">')
    for s in RAM_STEPS:
        add('                <span class="%s">%s</span>' % ("on" if s == "16 GB" else "", s))
    add('              </div>')
    add('            </div>')
    add('            <div class="slider__knob" data-node="1466:163822">%s</div>' % svg(A_KNOB))
    add('          </div>')
    add('        </div>')
    add('      </div>')

    # ── 15 plan cards (1457:113264) ─────────────────────────────────────────
    add('      <div class="plans-wrap" data-node="1457:113263">')
    add('        <div class="plans" data-node="1457:113264">')
    for i, (node, name, badge, price, feats) in enumerate(PRICING):
        col, row = i % 3, i // 3
        x = [0, 400.328, 800.664][col]
        y = row * 371.68
        add('          <article class="plan%s" style="left:%.3fpx;top:%.2fpx" data-node="%s">'
            % (" plan--first" if col == 0 else "", x, y, node))
        add('            <header class="plan__head"><h3 class="plan__name">%s</h3>%s</header>'
            % (name, '<span class="plan__badge">Premium</span>' if badge else ""))
        add('            <div class="plan__price"><p class="plan__amount">%s</p>'
            '<p class="plan__per">per month</p></div>' % price)
        add('            <ul class="plan__feats">')
        for f in feats:
            add('              <li><span class="ic">%s</span><span>%s</span></li>' % (svg(A_CHECK), f))
        add('            </ul>')
        add('            <div class="plan__foot"><a class="plan__cta" href="#">'
            '<span>Get started</span>%s</a></div>' % svg(A_ARROW))
        add('          </article>')
    add('        </div>')
    add('      </div>')

    add('    </div>')
    add('  </div>')

    # ── footnote (1457:113942) — sibling of the 1169 wrapper, so it keeps the
    #    container's own coordinates. ────────────────────────────────────────
    add('  <div class="pricing__note" data-node="1457:113942">'
        '<p class="text-paragraph-medium">Premium servers are powered by High-Frequency '
        '3GHz+ Intel Xeon CPUs, lightning-fast memory, and NVMe storage, delivering unmatched speed and '
        'performance.</p></div>')
    add('</section>')
    return P
