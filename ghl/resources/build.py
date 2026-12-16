"""Build the GHL paste files for resources.thescalableleader.net.

Run:  python3 ghl/resources/build.py
One shared head file for the funnel, one element file per page, plus local previews.
Journals and the RVPT books have their own sites, so this funnel links to them.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

# Set to the GHL form embed address once the form exists. Empty = no sign-up block is pasted.
FORM_URL = ""
# True shows course prices on these pages. The order pages show them either way.
SHOW_PRICES = False

LOGO = "https://the-scalable-leader-linktree.vercel.app/assets/logo.png"
GROW = "https://grow.thescalableleader.net"
UTM = "?utm_source=resources&utm_campaign="
HOME = "https://linktree.thescalableleader.net"
JOURNALS = "https://journals.thescalableleader.net/" + UTM + "nav"
PORTAL = "https://portal.thescalableleader.net"
REAL_ESTATE = "https://sites.leadconnectorhq.com/preview/zDHvksHY8ljitDR7mtf5"


def order(slug):
    return f"{GROW}/{slug}{UTM}{slug}"


FONTS = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">"""

CSS = """
html,body{background-color:#0A1420;overflow-x:hidden}
.c-section:has(#tsl-res),.c-row:has(#tsl-res),.c-column:has(#tsl-res),.c-section:has(#tsl-res)>.inner,.c-row:has(#tsl-res)>.inner,.c-column:has(#tsl-res)>.inner{padding:0!important;margin-top:0!important;margin-bottom:0!important;max-width:100%!important;width:100%!important}
#tsl-res{--ink:#0A1420;--navy:#0D1B2A;--gold:#C79A3B;--gold-soft:#E4C97F;--gold-deep:#A87E2A;--ivory:#F5EFE4;--text:rgba(245,239,228,.92);--muted:rgba(245,239,228,.64);--faint:rgba(245,239,228,.08);--hair:rgba(199,154,59,.28);
  box-sizing:border-box;width:100vw;margin-left:calc(50% - 50vw);min-height:100vh;padding:28px 20px 40px;font-family:"Inter",system-ui,sans-serif;font-size:16px;line-height:1.6;color:var(--text);text-align:left;
  background:radial-gradient(ellipse 80% 45% at 50% -8%,rgba(199,154,59,.22),transparent 70%),linear-gradient(180deg,var(--navy) 0%,var(--ink) 55%);-webkit-font-smoothing:antialiased}
#tsl-res *{margin:0;padding:0;box-sizing:border-box;font-family:inherit;line-height:inherit;letter-spacing:normal;color:inherit;text-decoration:none}
#tsl-res .r-wrap{max-width:920px;margin:0 auto}
#tsl-res .r-wrap.r-wide{max-width:1100px}
#tsl-res .r-nav{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 26px;padding-bottom:20px;border-bottom:1px solid var(--faint)}
#tsl-res .r-nav a{font-size:11px;font-weight:500;letter-spacing:.24em;text-transform:uppercase;color:var(--muted)}
#tsl-res .r-nav a:hover,#tsl-res .r-nav a[aria-current]{color:var(--gold-soft)}
#tsl-res .r-hero{text-align:center;padding:52px 0 44px}
#tsl-res .r-logo{width:84px;height:84px;margin:0 auto 24px;border-radius:50%;padding:3px;background:linear-gradient(145deg,var(--gold-soft),var(--gold-deep));box-shadow:0 0 0 8px rgba(199,154,59,.07)}
#tsl-res .r-logo img{width:100%;height:100%;border-radius:50%;display:block;object-fit:cover}
#tsl-res h1{font-family:"Cormorant Garamond",serif;font-weight:500}
#tsl-res .r-setup{display:block;font-size:clamp(26px,4.4vw,40px);color:var(--ivory);line-height:1.15}
#tsl-res .r-punch{display:block;font-size:clamp(40px,7vw,66px);font-style:italic;color:var(--gold-soft);line-height:1.1;margin-top:4px}
#tsl-res .r-lede{max-width:520px;margin:20px auto 0;color:var(--muted)}
#tsl-res .r-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:16px}
#tsl-res .r-three{grid-template-columns:repeat(3,minmax(0,1fr))}
#tsl-res .r-across ul{flex-direction:row;flex-wrap:wrap;gap:9px 30px}
@media (max-width:980px){#tsl-res .r-three{grid-template-columns:minmax(0,1fr);max-width:560px;margin:0 auto}}
#tsl-res .r-card{display:flex;flex-direction:column;padding:30px 28px;border-radius:18px;border:1px solid var(--faint);background:linear-gradient(180deg,rgba(255,255,255,.05),rgba(255,255,255,.02))}
#tsl-res .r-card.r-lead{border-color:var(--hair)}
#tsl-res .r-kicker{font-size:10.5px;font-weight:600;letter-spacing:.3em;text-transform:uppercase;color:var(--gold);margin-bottom:10px}
#tsl-res h2{font-family:"Cormorant Garamond",serif;font-weight:600;font-size:30px;line-height:1.15;color:var(--ivory)}
#tsl-res .r-card>p:not(.r-kicker){margin-top:10px;color:var(--muted);font-size:15px}
#tsl-res ul{list-style:none;margin:20px 0 26px;display:flex;flex-direction:column;gap:9px}
#tsl-res li{position:relative;padding-left:22px;font-size:14.5px;line-height:1.5}
#tsl-res li::before{content:"";position:absolute;left:2px;top:7px;width:7px;height:7px;transform:rotate(45deg);background:var(--gold)}
#tsl-res .r-foot-row{margin-top:auto}
#tsl-res .r-price{font-family:"Cormorant Garamond",serif;font-size:34px;color:var(--ivory);font-variant-numeric:lining-nums;margin-bottom:12px}
#tsl-res .r-btn{display:block;text-align:center;padding:15px 22px;border-radius:12px;background:linear-gradient(135deg,var(--gold-soft),var(--gold) 55%,var(--gold-deep));color:var(--navy);font-size:12px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;transition:transform .25s,box-shadow .25s}
#tsl-res .r-btn:hover{transform:translateY(-2px);box-shadow:0 16px 40px rgba(199,154,59,.3);color:var(--navy)}
#tsl-res .r-btn.r-ghost{background:rgba(199,154,59,.16);border:2px solid var(--gold);color:#F3DC9C;font-weight:700;font-size:13px;box-shadow:0 8px 28px rgba(199,154,59,.16)}
#tsl-res .r-btn.r-ghost:hover{background:rgba(199,154,59,.3);border-color:var(--gold-soft);color:var(--ivory)}
#tsl-res .r-btn:focus-visible,#tsl-res a:focus-visible{outline:2px solid var(--gold-soft);outline-offset:3px}
#tsl-res .r-title{display:flex;align-items:center;gap:14px;margin:56px 0 22px}
#tsl-res main>.r-title:first-child{margin-top:0}
#tsl-res .r-title span{flex:1;height:1px;background:var(--hair)}
#tsl-res .r-title h3{font-size:10.5px;font-weight:500;letter-spacing:.36em;text-transform:uppercase;color:var(--gold)}
#tsl-res .r-signup{margin-top:56px;text-align:center}
#tsl-res .r-signup iframe{width:100%;max-width:520px;height:420px;border:0;margin-top:18px}
#tsl-res .r-slot{max-width:520px;margin:18px auto 0;padding:36px 20px;border:1px dashed var(--hair);border-radius:14px;color:var(--muted);font-size:14px}
#tsl-res .r-alt{text-align:center;margin-top:30px;font-size:14px;color:var(--muted)}
#tsl-res .r-alt a{color:var(--gold-soft);text-decoration:underline;text-underline-offset:3px}
#tsl-res .r-back{text-align:center;margin-top:34px}
#tsl-res .r-back a{display:inline-block;font-size:11px;font-weight:600;letter-spacing:.22em;text-transform:uppercase;color:var(--gold-soft);border:1px solid var(--hair);border-radius:99px;padding:13px 26px;transition:border-color .3s,background .3s}
#tsl-res .r-back a:hover{border-color:var(--gold);background:rgba(199,154,59,.08)}
/* programs: kicker, title, text, list and button line up across the three cards */
#tsl-res .r-programs{grid-template-rows:auto auto auto 1fr auto;row-gap:0}
#tsl-res .r-programs>.r-card{display:grid;grid-row:span 5;grid-template-rows:subgrid;row-gap:0;padding:30px 22px 24px;text-align:left}
#tsl-res .r-programs .r-foot-row{align-self:end}
#tsl-res .r-programs .r-btn{padding:15px 8px;font-size:11.5px;letter-spacing:.13em}
/* bundles: each program sits under its own column */
#tsl-res .r-bundle{text-align:center;padding:30px 0 26px;margin-bottom:16px;border-radius:18px;border:1px solid var(--faint);background:linear-gradient(180deg,rgba(255,255,255,.05),rgba(255,255,255,.02))}
#tsl-res .r-bundle.r-lead{border-color:var(--gold);background:linear-gradient(180deg,rgba(199,154,59,.12),rgba(199,154,59,.02));box-shadow:0 24px 60px rgba(0,0,0,.35)}
#tsl-res .r-bundle>p:not(.r-kicker){margin:8px auto 0;padding:0 24px;color:var(--muted);font-size:15px}
#tsl-res .r-cells{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:16px;margin:24px -1px 24px}
#tsl-res .r-cell{margin:0 22px;padding:15px 10px;border-radius:12px;border:1px solid var(--hair);background:rgba(199,154,59,.08)}
#tsl-res .r-cell b{display:block;font-family:"Cormorant Garamond",serif;font-weight:600;font-size:20px;line-height:1.2;color:var(--ivory)}
#tsl-res .r-cell small{display:block;margin-top:6px;font-size:10px;font-weight:600;letter-spacing:.24em;text-transform:uppercase;color:var(--gold-soft)}
#tsl-res .r-cell.r-off{background:none;border:1px dashed var(--faint)}
#tsl-res .r-cell.r-off b,#tsl-res .r-cell.r-off small{color:var(--muted);opacity:.6}
#tsl-res .r-bundle .r-btn,#tsl-res .r-center .r-btn{width:calc(100% - 44px);max-width:380px;margin:0 auto}
#tsl-res .r-center{text-align:center}
#tsl-res .r-center ul{justify-content:center}
@media (max-width:980px){#tsl-res .r-programs{grid-template-rows:none;row-gap:16px}#tsl-res .r-programs>.r-card{display:flex;grid-row:auto}#tsl-res .r-bundle{max-width:560px;margin-left:auto;margin-right:auto}#tsl-res .r-cells{grid-template-columns:minmax(0,1fr);row-gap:8px}#tsl-res .r-programs .r-foot-row{align-self:stretch;margin-top:auto}}
@media (max-width:620px){#tsl-res .r-center ul{flex-direction:column;width:fit-content;margin-left:auto;margin-right:auto;text-align:left}}
#tsl-res .r-fine{margin-top:48px;padding-top:22px;border-top:1px solid var(--faint);text-align:center;font-size:12px;color:var(--muted)}
"""


def card(kicker, title, text, points, url, button, price="", lead=False, cls="", ghost=False):
    items = "".join(f"<li>{p}</li>" for p in points)
    tag = f'<p class="r-price">{price}</p>' if price and SHOW_PRICES else ""
    return (f'<article class="r-card{" r-lead" if lead else ""}{" " + cls if cls else ""}">\n'
            f'  <p class="r-kicker">{kicker}</p>\n  <h2>{title}</h2>\n  <p>{text}</p>\n'
            f'  <ul>{items}</ul>\n'
            f'  <div class="r-foot-row">{tag}<a class="r-btn{" r-ghost" if ghost else ""}" href="{url}">{button}</a></div>\n'
            f'</article>\n')


PROGRAMS = ["RVPT", "Copyrighted", "Wealth Matrix"]


def bundle(kicker, title, text, included, url, button, price="", lead=False):
    cells = "".join(
        f'<div class="r-cell"><b>{p}</b><small>Included</small></div>' if p in included else
        f'<div class="r-cell r-off"><b>{p}</b><small>Not included</small></div>' for p in PROGRAMS)
    tag = f'<p class="r-price">{price}</p>' if price and SHOW_PRICES else ""
    return (f'<article class="r-bundle{" r-lead" if lead else ""}">\n'
            f'  <p class="r-kicker">{kicker}</p>\n  <h2>{title}</h2>\n  <p>{text}</p>\n'
            f'  <div class="r-cells">{cells}</div>\n'
            f'  {tag}<a class="r-btn" href="{url}">{button}</a>\n'
            f'</article>\n')


def section(title):
    return f'<div class="r-title"><span></span><h3>{title}</h3><span></span></div>\n'


def signup(preview):
    if FORM_URL:
        body = f'<iframe src="{FORM_URL}" title="Sign up for updates"></iframe>'
    elif preview:
        body = '<div class="r-slot">Sign-up form goes here once it is created in GHL.</div>'
    else:
        return ""
    return f'<section class="r-signup">\n{section("Stay in the loop")}{body}\n</section>\n'


RVPT_POINTS = ["Vision clarity tools", "Brand refinement frameworks", "Operational audit",
               "Delegation system", "Implementation roadmaps", "Scalable systems design"]
CL_POINTS = ["Weekly accountability systems", "High-performance habit reset",
             "Identity re-alignment tools", "Decision-making frameworks",
             "Clarity journal and growth track"]
WM_POINTS = ["Entity structure review and guidance", "Cashflow forecasting tools",
             "Tax-smart wealth blueprint", "Generational legacy framework",
             "Financial systems implementation support"]


def courses():
    html = section("The three programs") + '<div class="r-grid r-three r-programs">\n'
    html += card("Organization", "RVPT Leadership Coaching",
                 "Master your systems, build a high-functioning team, and scale with strategy.",
                 RVPT_POINTS, order("rvpt"), "Enroll in RVPT<br>Leadership Coaching", "$3,997")
    html += card("Personal", "Copyrighted Leadership Coaching",
                 "Align your mindset, strengthen your habits, and unlock your full leadership potential.",
                 CL_POINTS, order("copyrighted"), "Enroll in Copyrighted<br>Leadership Coaching", "$3,997")
    html += card("Wealth", "Wealth Matrix Program",
                 "Learn how to create legacy, protect your assets, and build generational wealth.",
                 WM_POINTS, order("wealth-matrix"), "Enroll in<br>Wealth Matrix", "$4,997")
    html += "</div>\n" + section("Take more than one")
    html += bundle("Two programs", "The Mini-Bundle",
                   "Start with organization and personal leadership. Wealth can come after.",
                   PROGRAMS[:2], order("core-bundle"), "Get the Mini-Bundle", "$4,997")
    html += bundle("All three", "The Complete Package",
                   "All three frameworks and all three sets of coaching. One roadmap.",
                   PROGRAMS, order("complete-package"), "Get the Complete Package", "$9,997", lead=True)
    html += section("For real estate professionals") + '<div class="r-grid">\n'
    html += card("Real estate", "Legacy Real Estate Coaching",
                 "Scale your real estate practice into a business.",
                 ["Clarity and direction", "Time management", "Business automation",
                  "CRM proficiency", "Marketing content"],
                 REAL_ESTATE + UTM + "real-estate-course", "Join Legacy Coaching",
                 cls="r-across r-center", ghost=True)
    return html + "</div>\n"


def wealth_matrix():
    html = '<div class="r-grid">\n'
    html += card("The program", "Wealth Matrix",
                 "A structured program for owners who want what they build to last.",
                 WM_POINTS, order("wealth-matrix"), "Enroll in Wealth Matrix", "$4,997", lead=True)
    html += card("With the full set", "The Complete Package",
                 "Wealth Matrix together with RVPT and Copyrighted Leadership coaching.",
                 ["RVPT Leadership Coaching", "Copyrighted Leadership Coaching", "Wealth Matrix Coaching"],
                 order("complete-package"), "Get the Complete Package", "$9,997")
    return html + "</div>\n"


PAGES = {
    "courses": dict(setup="Lead well. Build what lasts.", punch="Choose your program.",
                    lede="Coaching programs from The Scalable Leader, by J.C. Banks.", body=courses, wide=True),
    "wealth-matrix": dict(setup="Earning it is one skill.", punch="Keeping it is another.",
                          lede="Learn how to create legacy, protect your assets, and build generational wealth.",
                          body=wealth_matrix),
}


def element(slug, page, preview):
    nav = [("Courses", "/courses", "courses"), ("Wealth Matrix", "/wealth-matrix", "wealth-matrix"),
           ("Journals", JOURNALS, ""), ("Main Menu", HOME + UTM + "nav", "")]
    links = ""
    for label, url, key in nav:
        if preview and key:
            url = f"preview-{key}.html"
        current = ' aria-current="page"' if key == slug else ""
        links += f'<a href="{url}"{current}>{label}</a>'
    return f"""<div id="tsl-res">
<div class="r-wrap{" r-wide" if page.get("wide") else ""}">
<nav class="r-nav">{links}</nav>
<header class="r-hero">
  <div class="r-logo"><img src="{LOGO}" alt="The Scalable Leader"></div>
  <h1><span class="r-setup">{page['setup']}</span><span class="r-punch">{page['punch']}</span></h1>
  <p class="r-lede">{page['lede']}</p>
</header>
<main>
{page['body']()}</main>
{signup(preview)}<p class="r-back"><a href="{HOME + UTM + 'back'}">&larr; Back to Main Menu</a></p>
<p class="r-alt">Already a member? <a href="{PORTAL}">Sign in to your courses</a></p>
<footer class="r-fine">Information provided is educational in nature and is not legal or financial advice.<br>&copy; 2026 The Scalable Leader&trade;</footer>
</div>
</div>
"""


def main():
    head = f"<!-- PASTE INTO: funnel Settings, Head tracking code -->\n{FONTS}\n<style>{CSS}</style>\n"
    (OUT / "ghl-paste-1-head.html").write_text(head)
    for slug, page in PAGES.items():
        note = f"<!-- PASTE INTO: Custom HTML/Javascript element on the /{slug} step -->\n"
        (OUT / f"ghl-paste-2-element-{slug}.html").write_text(note + element(slug, page, False))
        (OUT / f"preview-{slug}.html").write_text(
            '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{slug}</title>\n{FONTS}\n<style>body{{margin:0}}{CSS}</style></head><body>\n"
            + element(slug, page, True) + "</body></html>\n")
    print("built", ", ".join(PAGES))


if __name__ == "__main__":
    main()
