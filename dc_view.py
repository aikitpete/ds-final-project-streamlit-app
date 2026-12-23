"""Render a Claude Design (.dc.html) document as a Streamlit page.

st.Page only accepts Python scripts, so each .dc.html gets a thin .py wrapper
that calls render() below. The document loads its runtime with a relative
<script src="../assets/support.js">, which cannot resolve inside the sandboxed
component iframe -- so the script is inlined instead.
"""

from pathlib import Path

import streamlit as st

_ROOT = Path(__file__).resolve().parent
_RUNTIME_TAG = '<script src="../assets/support.js"></script>'


@st.cache_data(show_spinner=False)
def _cached_document(name, page_mtime, runtime_mtime):
    """Cached by file modification time, so an edited deck shows up after a
    redeploy without a manual reboot (the cache key changes with the file)."""
    html = (_ROOT / "pages" / name).read_text()
    runtime = (_ROOT / "assets" / "support.js").read_text()
    return html.replace(_RUNTIME_TAG, f"<script>{runtime}</script>")


def _document(name):
    return _cached_document(
        name,
        (_ROOT / "pages" / name).stat().st_mtime_ns,
        (_ROOT / "assets" / "support.js").stat().st_mtime_ns,
    )


_PAGES = [
    ("/", "Presentation"),
    ("writeup", "Write Up"),
    ("demo", "Demo"),
    ("video", "Live Video"),
    ("llm_comparison", "LLM Comparison"),
    ("model_compare", "Model Comparison"),
    ("model_performance", "Model Performance"),
]

_FULLSCREEN_CSS = """<style>
.stAppHeader, header[data-testid="stHeader"], [data-testid="stBottom"] { display: none !important; }
.stApp, .stAppViewContainer, .stMain { background: #141414 !important; }
.stAppViewContainer { top: 0 !important; }
.stMainBlockContainer { padding: 0 !important; gap: 0 !important; max-width: 100% !important; }
.stMainBlockContainer > div, .stVerticalBlock { gap: 0 !important; }
iframe.stIFrame {
    position: fixed; inset: 38px 0 0 0; border: 0;
    width: 100% !important; height: calc(100% - 38px) !important;
}
#dc-nav-zone {
    position: fixed; top: 38px; left: 0; right: 0; height: 14px; z-index: 9999;
}
#pg-bar {
    position: fixed; top: 0; left: 0; right: 0; height: 38px; z-index: 10000;
    display: flex; align-items: center; gap: 20px; padding: 0 16px;
    background: #161616; border-bottom: 2px solid #FFC629; color: #DED9CE;
    font: 500 12px/1 "Space Mono", ui-monospace, Menlo, monospace; letter-spacing: .3px;
}
#pg-bar a { color: inherit; text-decoration: none; white-space: nowrap; }
#pg-bar a:hover { color: #fff; }
#pg-bar .pg-home { color: #fff; font-weight: 700; }
#pg-bar .pg-home b { color: #FFC629; }
#pg-bar .pg-sep { width: 1px; height: 16px; background: #3A3A38; }
#pg-bar .pg-nav { display: flex; gap: 16px; align-items: center; }
#pg-bar .pg-nav a[aria-current] { color: #FFC629; text-decoration: underline; text-underline-offset: 4px; }
#pg-bar .pg-cta { margin-left: auto; background: #FFC629; color: #161616 !important; font-weight: 700; padding: 7px 12px; }
#pg-bar .pg-cta:hover { background: #fff; }
@media (max-width: 620px) { #pg-bar .pg-nav, #pg-bar .pg-sep { display: none; } }
#dc-nav {
    display: flex; gap: 1.25rem; justify-content: center; align-items: center;
    padding: 0.6rem 1rem; background: rgba(20, 20, 20, 0.92);
    font: 500 0.85rem/1 system-ui, sans-serif;
    transform: translateY(-100%); transition: transform 0.2s ease;
}
#dc-nav-zone:hover #dc-nav, #dc-nav:hover { transform: translateY(0); }
#dc-nav a { color: #d8d8d8; text-decoration: none; }
#dc-nav a:hover { color: #fff; }
</style>"""

_NAV = '<div id="dc-nav-zone"><div id="dc-nav">' + "".join(
    f'<a href="{path}" target="_self">{label}</a>' for path, label in _PAGES
) + "</div></div>"


# Static copy of the shared portfolio bar (https://petegerhat.com/redirect-bar.js),
# which cannot run as a script inside Streamlit. Keep links and look in sync with it.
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


def render(name):
    st.markdown(_FULLSCREEN_CSS + _BAR + _NAV, unsafe_allow_html=True)
    st.iframe(_document(name), height="stretch")


if __name__ == "__main__":
    doc = _document("HI-VIS Landing v3.dc.html")
    assert _RUNTIME_TAG not in doc, "runtime script tag still relative"
    assert "dc-runtime" in doc, "runtime not inlined"
    print("ok")
