"""Deploy CTA — Figma 1457:115399 (1200×380)."""
from common import svg, btn_primary

CSS = """/* ═══ Deploy CTA (1457:115399) ══════════════════════════════════════════ */
:root {
  /* untokenized — no Figma variable exists for this */
  --u-gap-48: 48px;   /* CTA root flex gap; Figma Spacing tops out at xxl = 32px */
}
/* clips: the mask group overflows 76.5px below and the glow 60px on each side */
.deploy { position: relative; display: flex; align-items: center; justify-content: center;
          gap: var(--u-gap-48); width: 1200px; height: 380px; overflow: hidden; flex: none;
          border-radius: var(--radius-sm);
          background: var(--color-surface-old-surface-dark-teriary); }
.deploy__mask { position: absolute; left: 430px; top: 262px; width: 401px; height: 194.5px; }
.deploy__mask > span { position: absolute; inset: -125.45% -30.67% 0 -46.38%; }
.deploy__mask svg { width: 100%; height: 100%; }
.deploy__c { position: relative; z-index: 2; display: flex; flex-direction: column;
             align-items: center; gap: var(--spacing-xxl);
             width: 726px; height: 160px; flex: none; }   /* 80 + 32 + 48 = 160 */
.deploy__txt { display: flex; flex-direction: column; align-items: center;
               gap: var(--spacing-sm); width: 726px; height: 80px; flex: none; }
/* the line break is authored explicitly at Figma's wrap point, so the box never re-wraps */
.deploy__c h2 { width: 100%; text-align: center; white-space: nowrap;
                font-weight: var(--typography-weight-regular);
                font-size: var(--typography-size-text-heading-medium);
                line-height: 1.1; letter-spacing: -1.08px;
                color: var(--color-text-color-text-primary-inverse); }
.deploy__btn { width: 230px; }
.tile { position: absolute; width: 50px; height: 50px; border-radius: var(--radius-xs); overflow: hidden;
        background: var(--color-surface-old-surface-dark-secondary);
        border: 1px solid var(--u-tile-border); }
.tile svg { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%);
            width: 28px; height: 28px; }
.tile-rot { position: absolute; width: 57.206px; height: 57.206px;
            display: flex; align-items: center; justify-content: center; }
.deploy__glow { position: absolute; left: 50%; transform: translateX(-50%); bottom: 0;
                width: 1320px; height: 221.001px; }
.deploy__glow > span { position: absolute; inset: -45.25% -7.58%; }
.deploy__glow svg { width: 100%; height: 100%; }

/* ── Responsive ─────────────────────────────────────────────────────────────
   Media-query-only; the >=1600 frame above is untouched.  The --l / --r
   modifiers carry no declarations at >=1600, they only give the media queries a
   handle on the four tiles that does not depend on sibling order.

   Floating tiles.  Their Figma x/y are inline styles on the elements, so every
   override needs !important.  Three-stage treatment:
     <=1599  REPOSITION — the left pair keeps its inset from the left edge, the
             right pair is re-anchored to the right edge with the same inset it
             had at 1600 (1200-1073.2-50 = 76.8 / 1200-1017-57.206 = 125.79), so
             the arrangement is identical at any fluid width.
     <=1199  DROP THE INNER PAIR + SCALE — the rotated tiles end at x=189.6, and the
             726px content column's left edge is 48+(W-96-726)/2, so they start
             biting into the text at a section width of ~1105 (viewport ~1185).
             Measured, not guessed: the 1025px probe caught the overlap.  They are
             dropped rather than shuffled somewhere arbitrary; the outer pair
             shrinks 50 -> 40 and moves into the top corners, clear of the content.
             This one extra breakpoint is decoration-only — it does not touch the
             container contract, which stays 1599 / 1024 / 767.
     <=767   HIDE — at 375 the heading needs the whole 343 column and any tile,
             at any size, lands on top of it.  All four go.
   The two glow layers are proportional (110% = 1320/1200) and the mask is
   re-anchored to the bottom centre, both still clipped by .deploy's overflow. */
@media (max-width: 1599px) {
  .deploy { width: 100%; height: auto; padding: 110px 48px; }   /* 380 = 160 + 2x110 */
  .deploy__c { width: 100%; max-width: 726px; height: auto; }
  .deploy__txt { width: 100%; height: auto; }
  .deploy__c h2 { white-space: normal; }
  .tile--r { left: auto !important; right: 76.8px; }
  .tile-rot--r { left: auto !important; right: 125.79px; }
  .deploy__mask { left: 50%; top: auto; bottom: -76.5px; transform: translateX(-50%); }
  .deploy__glow { width: 110%; }
}
@media (max-width: 1199px) {
  .tile-rot { display: none; }
  .tile { width: 40px; height: 40px; top: 24px !important; }
  .tile svg { width: 22px; height: 22px; }
  .tile--l { left: 24px !important; }
  .tile--r { right: 24px; }
}
@media (max-width: 1024px) {
  .deploy { padding: 88px 32px; }
  /* the authored wrap point is meaningless once the heading reflows; the ::before
     puts back the word space the <br> was standing in for */
  .deploy__c h2 br { display: none; }
  .deploy__c h2 .deploy__l2::before { content: " "; }
}
@media (max-width: 767px) {
  .deploy { padding: 48px 24px; }
  .deploy__c { gap: var(--spacing-lg); }
  /* mobile type ramp (731:86719): text-heading-small 32 / 1.2 / -3% */
  .deploy__c h2 { font-size: 32px; line-height: 1.2; letter-spacing: -0.96px; }
  .tile { display: none; }
}
"""


def html():
    P = []
    add = P.append
    add('<section class="deploy" data-node="1457:115399">')
    add('  <span class="deploy__mask" data-node="1457:115400" aria-hidden="true"><span>%s</span></span>'
        % svg("cf7a54ed040508e68b9259092d9a38aaa52275fa.svg"))

    # BUG(design): 1457:115406, the paragraph under this heading, is hidden="true" in
    # Figma (its layer name still carries the sibling page's copy).  build.py renders
    # its equivalent; here it must NOT be rendered.  .deploy__txt's 12px gap is moot.
    add('  <div class="deploy__c" data-node="1457:115403">')
    # The two runs are wrapped in inert <span>s (no styling at >=1600) purely so the
    # responsive rules can drop the authored <br> and re-join the sentence with a
    # real word space — hiding the <br> on its own would render "ManagedHosting".
    add('    <div class="deploy__txt" data-node="1457:115404">'
        '<h2><span>Experience The Fast Secure &amp; Fully Managed</span><br>'
        '<span class="deploy__l2">Hosting For WordPress</span></h2></div>')
    add('    %s' % btn_primary("Begin Your Journey Now", "deploy__btn").replace(
        '<a class="btn', '<a data-node="1457:115407" class="btn', 1))
    add('  </div>')

    # the --l / --r modifiers are inert at >=1600; they exist so the responsive
    # rules can address each tile without depending on sibling order.
    add('  <span class="tile tile--l" data-node="1457:115408" style="left:80.59px;top:64.09px">%s</span>'
        % svg("8f77b45abe87719e315ad5ef5c5d512d96c84a03.svg"))
    add('  <span class="tile tile--r" data-node="1457:115420" style="left:1073.2px;top:68.1px">%s</span>'
        % svg("2ab7d9607e04e7f0a6d6b95ad6cc2660eaaa31f8.svg"))
    # BUG(tooling), do not "fix": for the two ROTATED tiles (1457:115423 / 1457:115427)
    # get_metadata reports the rotated node's own top-left corner (132.398,178.719 /
    # 1024.820,174.908) rather than the axis-aligned bbox that CSS lays out
    # (132.4,170.9 / 1017,174.91) — they differ by exactly 7.822px on one axis
    # (57.206 = 50·(cos9°+sin9°); 28.603 − 20.781 = 7.822).  The get_design_context
    # left/top values below are the correct CSS positions and match build.py exactly.
    # These two carry NO data-node, because a getBoundingClientRect assertion against
    # the metadata corner can never match the bbox.
    add('  <span class="tile-rot tile-rot--l" style="left:132.4px;top:170.9px"><span class="tile" '
        'style="position:relative;left:auto;top:auto;transform:rotate(-9deg)">%s</span></span>'
        # 7f3543ad… is byte-identical to 7438ceae… — Figma re-hashed the same art.
        % svg("7438ceae9775c1813015db08d89d4c411b2ab42b.svg"))
    add('  <span class="tile-rot tile-rot--r" style="left:1017px;top:174.91px"><span class="tile" '
        'style="position:relative;left:auto;top:auto;transform:rotate(9deg)">%s</span></span>'
        % svg("f098bb69ac47f7aaae212e32ee3472904b69030d.svg"))
    add('  <span class="deploy__glow" data-node="1457:115429" aria-hidden="true"><span>%s</span></span>'
        % svg("e7435b95388fe0f726b871d324770da27f831661.svg"))
    add('</section>')
    return P
