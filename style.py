import base64
from pathlib import Path
import streamlit as st

ASSETS = Path(__file__).parent / "assets"

# Background only: a fixed layer behind all content that never catches clicks.
BACKGROUND = """
.stApp { isolation: isolate; }
.stApp::before {
  content: "";
  position: fixed;
  inset: 0;
  z-index: -1;
  pointer-events: none;
  background-image:
    radial-gradient(ellipse at center, transparent 40%, rgba(0, 0, 0, 0.5) 100%),
    repeating-linear-gradient(to right, rgba(230, 230, 230, 0.065) 0 1px, transparent 1px 42px),
    repeating-linear-gradient(to bottom, rgba(230, 230, 230, 0.065) 0 1px, transparent 1px 42px);
}
[data-testid="stHeader"] { background: transparent; }
"""

# Soft colour behind the form, so the glass has something to blur
GLOW = """
.stApp::after {
  content: "";
  position: fixed;
  inset: 0;
  z-index: -1;
  pointer-events: none;
  background:
    radial-gradient(circle at 30% 25%, rgba(0, 226, 140, 0.20), transparent 24%),
    radial-gradient(circle at 70% 62%, rgba(207, 66, 80, 0.22), transparent 26%);
}
"""

# Liquid glass for the form box and the Scan now button
GLASS = """
[data-testid="stForm"] {
  background: linear-gradient(135deg, rgba(255,255,255,.13), rgba(255,255,255,.03) 45%, rgba(255,255,255,.07));
  -webkit-backdrop-filter: blur(7px) saturate(160%);
  backdrop-filter: blur(7px) saturate(160%);
  border: 1px solid rgba(255,255,255,.2);
  border-radius: 28px;
  box-shadow: inset 0 1px 1px rgba(255,255,255,.45), inset 0 -1px 1px rgba(255,255,255,.12),
              inset 0 0 30px rgba(255,255,255,.05), 0 20px 50px rgba(0,0,0,.45);
}
[data-testid="stFormSubmitButton"] button {
  background: linear-gradient(180deg, rgba(255,255,255,.12), rgba(255,255,255,0) 60%),
              rgba(207,66,80,.55) !important;
  -webkit-backdrop-filter: blur(8px);
  backdrop-filter: blur(8px);
  border: 1px solid rgba(255,255,255,.18) !important;
  border-radius: 10px !important;
  box-shadow: inset 0 1px 0 rgba(255,255,255,.2);
}
[data-testid="stFormSubmitButton"] button:hover { filter: brightness(1.15); }
[data-testid="stFormSubmitButton"] button:focus-visible { outline: 2px solid #edebe8; outline-offset: 2px; }
"""

TITLE = """
.argus-title { display: flex; align-items: center; gap: 0.8rem; margin-bottom: 1rem; }
.argus-title img { height: 3.5rem; width: auto; }
.argus-title span { font-family: "Rostex", sans-serif; font-size: 2.75rem; line-height: 1.2; }
"""

def encoded(name):
    return base64.b64encode((ASSETS / name).read_bytes()).decode()

def apply():
    font = ('@font-face { font-family: "Rostex"; src: url(data:font/ttf;base64,'
            + encoded("Rostex-Regular.ttf") + ') format("truetype"); }')
    st.html(f"<style>{font}{BACKGROUND}{GLOW}{GLASS}{TITLE}</style>")
    st.html(f'<div class="argus-title" role="heading" aria-level="1">'
            f'<img src="data:image/png;base64,{encoded("logo.png")}" alt="">'
            f'<span>Argus</span></div>')
