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

BAR_H = 40  # portfolio row
NAV_H = 36  # project row
TOP_H = BAR_H + NAV_H

# (url_path, label); the default page has url_path "".
GROUPS = [
    ("Story", [("", "Presentation"), ("writeup", "Write-up")]),
    ("Try it", [("demo", "Demo"), ("video", "Live video")]),
    ("Evidence", [("model_performance", "Model performance"), ("model_compare", "Model comparison"),
                  ("llm_comparison", "LLM comparison"), ("historical", "Historical data")]),
]

_CSS = f"""<style>
@import url("https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&display=swap");
.stAppHeader, header[data-testid="stHeader"], [data-testid="stBottom"] {{ display: none !important; }}
.stAppViewContainer {{ top: 0 !important; }}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] * {{ color: #5A5C57 !important; opacity: 1 !important; }}
html body .stApp .stMainBlockContainer.block-container {{ padding-top: {TOP_H + 16}px !important; }}
#pg-bar, #sv-nav {{
    position: fixed; left: 0; right: 0; display: flex; align-items: center; box-sizing: border-box;
    padding: 0 20px; background: #141414; color: #C9CBC4; white-space: nowrap;
    font: 500 13px/1 "IBM Plex Sans", system-ui, sans-serif; -webkit-font-smoothing: antialiased;
}}
#pg-bar {{ top: 0; height: {BAR_H}px; z-index: 10000; gap: 22px; border-bottom: 1px solid #2B2C29; }}
#sv-nav {{ top: {BAR_H}px; height: {NAV_H}px; z-index: 9999; gap: 26px; overflow-x: auto; scrollbar-width: none;
    background: #1B1B1A; border-bottom: 1px solid #2B2C29; }}
#sv-nav::-webkit-scrollbar {{ display: none; }}
#pg-bar a, #sv-nav a {{ color: inherit; text-decoration: none; padding: 6px 0; border-bottom: 2px solid transparent; }}
#pg-bar a:hover, #sv-nav a:hover {{ color: #fff; }}
#pg-bar a[aria-current], #sv-nav a[aria-current] {{ color: #fff; border-bottom-color: #FFC629; }}
#pg-bar .pg-home {{ color: #fff; font-weight: 600; border-bottom: 0; }}
#pg-bar .pg-home b {{ color: #FFC629; font-weight: 600; }}
#pg-bar .pg-sep {{ width: 1px; height: 16px; background: #3A3A38; }}
#pg-bar .pg-nav {{ display: flex; gap: 22px; align-items: center; }}
#pg-bar .pg-cta {{ margin-left: auto; background: #FFC629; color: #141414 !important; font-weight: 600;
    padding: 9px 14px; border-bottom: 0; }}
#pg-bar .pg-cta:hover {{ background: #fff; }}
#sv-nav .sv-group {{ display: flex; gap: 20px; align-items: center; }}
#sv-nav .sv-group + .sv-group {{ padding-left: 26px; border-left: 1px solid #2B2C29; }}
#sv-nav .sv-label {{ font-size: 10px; font-weight: 600; letter-spacing: 1.4px; text-transform: uppercase; color: #6F716C; }}
@media (max-width: 620px) {{ #pg-bar .pg-nav, #pg-bar .pg-sep {{ display: none; }} #pg-bar, #sv-nav {{ padding: 0 14px; }} }}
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
    out = ['<nav id="sv-nav" aria-label="SuperVisor pages">']
    for label, items in GROUPS:
        out.append('<span class="sv-group">')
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
