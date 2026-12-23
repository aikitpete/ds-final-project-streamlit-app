"""Render a Claude Design (.dc.html) document as a Streamlit page.

st.Page only accepts Python scripts, so each .dc.html gets a thin .py wrapper
that calls render() below. The document loads its runtime with a relative
<script src="../assets/support.js">, which cannot resolve inside the sandboxed
component iframe -- so the script is inlined instead.
"""

from pathlib import Path

import streamlit as st

import chrome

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


_FULLSCREEN_CSS = """<style>
.stAppHeader, header[data-testid="stHeader"], [data-testid="stBottom"] { display: none !important; }
.stApp, .stAppViewContainer, .stMain { background: #141414 !important; }
.stAppViewContainer { top: 0 !important; }
html body .stApp .stMainBlockContainer.block-container { padding: 0 !important; gap: 0 !important; max-width: 100% !important; }
.stMainBlockContainer > div, .stVerticalBlock { gap: 0 !important; }
iframe.stIFrame {
    position: fixed; inset: {top}px 0 0 0; border: 0;
    width: 100% !important; height: calc(100% - {top}px) !important;
}
</style>"""

def render(name):
    st.markdown(_FULLSCREEN_CSS.replace("{top}", str(chrome.TOP_H)), unsafe_allow_html=True)
    st.iframe(_document(name), height="stretch")


if __name__ == "__main__":
    doc = _document("HI-VIS Landing v3.dc.html")
    assert _RUNTIME_TAG not in doc, "runtime script tag still relative"
    assert "dc-runtime" in doc, "runtime not inlined"
    print("ok")
