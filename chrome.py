"""The one navigation for the whole app.

Two fixed rows on every page:
  1. portfolio row (links to the author's site and sister projects, plus a call to action),
  2. project row (every page of this app, grouped, current page highlighted).
Streamlit's own top navigation and the old hover menu are removed, so there is
exactly one place to navigate.

Row 1 is a static copy of the shared script https://petegerhat.com/redirect-bar.js,
which cannot run inside Streamlit. Keep its links and look in sync with it.
"""

import streamlit as st

BAR_H = 38  # portfolio row
NAV_H = 34  # project row
TOP_H = BAR_H + NAV_H

# (url_path, label); the default page has url_path "".
GROUPS = [
    ("Story", [("", "Presentation"), ("writeup", "Write-up")]),
    ("Try it", [("demo", "Demo"), ("video", "Live video")]),
    ("Evidence", [("model_performance", "Model performance"), ("model_compare", "Model comparison"),
                  ("llm_comparison", "LLM comparison"), ("historical", "Historical data")]),
]

_CSS = f"""<style>
.stAppHeader, header[data-testid="stHeader"], [data-testid="stBottom"] {{ display: none !important; }}
.stApp, .stAppViewContainer, .stMain {{ background: #141414; }}
.stAppViewContainer {{ top: 0 !important; }}
.stMainBlockContainer {{ padding-top: {TOP_H + 16}px !important; }}
#pg-bar {{
    position: fixed; top: 0; left: 0; right: 0; height: {BAR_H}px; z-index: 10000;
    display: flex; align-items: center; gap: 20px; padding: 0 16px;
    background: #161616; border-bottom: 2px solid #FFC629; color: #DED9CE;
    font: 500 12px/1 "Space Mono", ui-monospace, Menlo, monospace; letter-spacing: .3px;
}}
#pg-bar a {{ color: inherit; text-decoration: none; white-space: nowrap; }}
#pg-bar a:hover {{ color: #fff; }}
#pg-bar .pg-home {{ color: #fff; font-weight: 700; }}
#pg-bar .pg-home b {{ color: #FFC629; }}
#pg-bar .pg-sep {{ width: 1px; height: 16px; background: #3A3A38; }}
#pg-bar .pg-nav {{ display: flex; gap: 16px; align-items: center; }}
#pg-bar .pg-nav a[aria-current] {{ color: #FFC629; text-decoration: underline; text-underline-offset: 4px; }}
#pg-bar .pg-cta {{ margin-left: auto; background: #FFC629; color: #161616 !important; font-weight: 700; padding: 7px 12px; }}
#pg-bar .pg-cta:hover {{ background: #fff; }}
@media (max-width: 620px) {{ #pg-bar .pg-nav, #pg-bar .pg-sep {{ display: none; }} }}
#sv-nav {{
    position: fixed; top: {BAR_H}px; left: 0; right: 0; height: {NAV_H}px; z-index: 9999;
    display: flex; align-items: center; gap: 22px; padding: 0 16px; overflow-x: auto; white-space: nowrap;
    background: #E4E5E2; border-bottom: 1px solid #C9CBC4; color: #141414;
    font: 600 13px/1 "IBM Plex Sans", system-ui, sans-serif; scrollbar-width: none;
}}
#sv-nav::-webkit-scrollbar {{ display: none; }}
#sv-nav .sv-tag {{ font: 800 15px/1 "Barlow Condensed", "IBM Plex Sans", sans-serif; letter-spacing: 1px;
    background: #EFE600; padding: 3px 8px; }}
#sv-nav .sv-group {{ display: flex; gap: 14px; align-items: center; }}
#sv-nav .sv-label {{ font: 500 10px/1 "Space Mono", monospace; letter-spacing: 1.5px; color: #8D8F8A; text-transform: uppercase; }}
#sv-nav a {{ color: #141414; text-decoration: none; padding: 4px 0; border-bottom: 2px solid transparent; }}
#sv-nav a:hover {{ border-bottom-color: #141414; }}
#sv-nav a[aria-current] {{ border-bottom-color: #141414; }}
</style>"""

_BAR = (
    '<div id="pg-bar" role="navigation" aria-label="Portfolio">'
    '<a class="pg-home" href="https://petegerhat.com/" target="_blank" rel="noopener"><b>&larr;</b> Peter Gerhat</a>'
    '<span class="pg-sep"></span>'
    '<span class="pg-nav">'
    '<a href="https://supervisor.petegerhat.com/" target="_blank" rel="noopener" aria-current="page">SuperVisor</a>'
    '<a href="https://anjeontok.petegerhat.com/" target="_blank" rel="noopener">AnjeonTok</a>'
    '</span>'
    '<a class="pg-cta" href="https://petegerhat.com/#contact" target="_blank" rel="noopener">Book a free call &rarr;</a>'
    '</div>'
)


def _nav(current):
    out = ['<nav id="sv-nav" aria-label="SuperVisor pages"><span class="sv-tag">SUPERVISOR</span>']
    for label, items in GROUPS:
        out.append(f'<span class="sv-group"><span class="sv-label">{label}</span>')
        for path, text in items:
            here = ' aria-current="page"' if path == current else ""
            href = "/" if path == "" else f"/{path}"
            out.append(f'<a href="{href}" target="_self"{here}>{text}</a>')
        out.append("</span>")
    out.append("</nav>")
    return "".join(out)


def render(current_url_path):
    """Draw both rows. `current_url_path` is st.navigation's page.url_path."""
    st.markdown(_CSS + _BAR + _nav(current_url_path or ""), unsafe_allow_html=True)


if __name__ == "__main__":
    html = _nav("writeup")
    assert html.count('aria-current') == 1 and 'href="/"' in html
    print("ok")
