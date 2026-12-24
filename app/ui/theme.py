"""Look and feel: one stylesheet, one chart template and small page-building helpers.

The interface stays neutral (green-black ink, hairline rules, one typeface) so
that colour is left to the data: blue is GFC2020, orange is ForTy. Pages draw
their repeated pieces - number strips, tallies, callouts, legends, charts - with
the helpers below and never write CSS themselves.
"""
from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from core.palette import (  # noqa: F401
    CATEGORY_COLORS,
    FORTY_COLOR,
    GFC_COLOR,
    GFC_RAMP,
    INK,
    INK_2,
    METRIC_COLORS,
    NEUTRAL,
    REASON_COLORS,
    REGION_COLORS,
    RULE,
)
from pipeline.earth_engine import FORTY_CLASSES

# ForTy class name -> colour, in class order (used by legends and charts).
FORTY_CLASS_COLORS = {name: color for name, color in FORTY_CLASSES.values()}

# The two datasets as the pages name them.
DATASETS = {
    "gfc": {"label": "JRC GFC2020 v4", "color": GFC_COLOR},
    "forty": {"label": "ForTy 2020 v1.0", "color": FORTY_COLOR},
}

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Public+Sans:wght@400..700&display=swap');
:root { --ink:#17211C; --ink-2:#55635B; --rule:#DCE3DE; --panel:#F1F5F2; --accent:#1D4A38; --accent-soft:#DDE9E2; }
html, body, h1, h2, h3, h4, h5, h6, button, input, textarea, select, label, .stMarkdown, .stText,
[data-testid="stMarkdownContainer"], [data-testid="stSidebarNav"], [data-testid="stNavSectionHeader"],
[data-testid="stCaptionContainer"], [data-baseweb="select"], [data-baseweb="tab"] {
  font-family: 'Public Sans', 'Segoe UI', Arial, sans-serif !important; }
[data-testid="stDecoration"] {display: none;}
.stApp {color: var(--ink);}
::selection {background: var(--accent-soft);}
.block-container {padding-top: 2.2rem; padding-bottom: 4rem; max-width: 1400px;}
header[data-testid="stHeader"] {background: transparent; height: 2.6rem;}
h1, h2, h3, h4, h5 {color: var(--ink); text-wrap: balance;}
.stMarkdown h1, .g-head h1 {font-weight: 680 !important; font-size: 1.75rem !important; letter-spacing: -.02em; line-height: 1.2;}
.stMarkdown h2, [data-testid="stHeading"] h2 {font-weight: 650 !important; font-size: 1.35rem !important; letter-spacing: -.015em; padding-top: 1.6rem;}
.stMarkdown h3, [data-testid="stHeading"] h3 {font-weight: 650 !important; font-size: 1.1rem !important; letter-spacing: -.01em;}
.stMarkdown h5 {font-weight: 650 !important; font-size: 1rem !important; padding-top: 1.2rem;}
.stMarkdown p, .stMarkdown li {line-height: 1.55;}
.stMarkdown p, .stMarkdown ul, .stMarkdown ol {max-width: 78ch;}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {color: var(--ink-2); max-width: 90ch;}
.stMarkdown table {font-variant-numeric: tabular-nums; border-collapse: collapse; font-size: .92rem;}
.stMarkdown th {text-align: left; font-weight: 600; color: var(--ink-2); border: 0 !important; border-bottom: 1px solid var(--ink) !important;}
.stMarkdown td {border: 0 !important; border-bottom: 1px solid var(--rule) !important; vertical-align: top;}

[data-testid="stSidebar"] {background: var(--panel); border-right: 1px solid var(--rule);}
[data-testid="stSidebarNav"]::before {content: "GRAS forest check"; display: block; padding: 4px 24px 14px;
  font-size: 1.05rem; font-weight: 680; letter-spacing: -.01em; color: var(--ink);}
[data-testid="stSidebarNavLink"] {border-radius: 6px; padding: 4px 10px; margin: 1px 14px;}
[data-testid="stSidebarNavLink"]:hover {background: #E5ECE7;}
[data-testid="stSidebarNavLink"][aria-current="page"] {background: var(--accent-soft);}
[data-testid="stSidebarNavLink"][aria-current="page"] span {color: var(--accent); font-weight: 650;}
[data-testid="stSidebarNavSeparator"] {display: none;}

.stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] > button {
  border-radius: 6px; padding: .4rem 1rem; font-weight: 600; border-color: #B9C6BE; transition: background-color .15s, border-color .15s;}
.stButton > button:hover, .stDownloadButton > button:hover {border-color: var(--accent); color: var(--accent);}
.stButton > button[kind="primary"]:hover {background: #143628; border-color: #143628; color: #fff;}
button:focus-visible, a:focus-visible, input:focus-visible {outline: 2px solid var(--accent) !important; outline-offset: 2px;}
[data-testid="stExpander"] details {border-radius: 6px; border-color: var(--rule);}
[data-testid="stVerticalBlockBorderWrapper"] {border-radius: 8px !important;}
div[data-baseweb="select"] > div {border-radius: 6px;}
[data-baseweb="tab"] {font-weight: 600;}

.g-head {margin: 0 0 1.1rem;}
.g-head h1 {margin: 0; padding: 0;}
.g-sub {color: var(--ink-2); max-width: 78ch; margin: .35rem 0 0; line-height: 1.5;}
.g-context {display: flex; flex-wrap: wrap; gap: 2px 18px; color: var(--ink-2); font-size: .9rem; margin-top: .4rem;}
.g-context b {color: var(--ink); font-weight: 600;}
.sw {display: inline-block; width: 11px; height: 11px; border-radius: 2px; margin-right: 7px; vertical-align: -1px;}
.g-facts {color: var(--ink-2); font-size: .9rem; margin: 0 0 .5rem;}
.g-facts span + span::before {content: "/"; color: #B9C6BE; margin: 0 9px;}

.kpi {border-top: 1px solid var(--ink); padding: 10px 0 6px; height: 100%;}
.kpi .lbl {font-size: .86rem; color: var(--ink); font-weight: 600;}
.kpi .val {font-size: 1.75rem; font-weight: 650; letter-spacing: -.02em; line-height: 1.25; font-variant-numeric: tabular-nums;}
.kpi .sub {font-size: .82rem; color: var(--ink-2); line-height: 1.4;}

.tally {margin: .3rem 0 .8rem; font-size: .92rem;}
.tally div {display: flex; align-items: baseline; gap: 10px; padding: 6px 0; border-bottom: 1px solid var(--rule);}
.tally .n {margin-left: auto; font-weight: 650; font-variant-numeric: tabular-nums; white-space: nowrap;}
.tally small {color: var(--ink-2); font-weight: 400;}
.answer {font-size: 1rem; font-weight: 550; line-height: 1.45; margin: 0 0 .5rem; max-width: 70ch;}
.g-title {font-size: 1.1rem; font-weight: 650; letter-spacing: -.01em; line-height: 1.3; margin-bottom: 4px;}
.g-note {color: var(--ink-2); font-size: .9rem; line-height: 1.45; margin-bottom: 10px; max-width: 70ch;}
.g-label {font-size: .86rem; font-weight: 600; color: var(--ink); margin: 10px 0 2px;}

.callout {border-radius: 6px; padding: 11px 14px; margin: 8px 0 14px; background: #FBF1DC; color: #4A3406; line-height: 1.5; max-width: 95ch;}
.callout.info {background: #EAF0EC; color: #22332A;}
.callout.ok {background: #DDEFE3; color: #0F3D24;}
.callout.err {background: #FBE6E3; color: #6A1A12;}
.legend-row {display: flex; flex-wrap: wrap; gap: 4px 16px; font-size: .86rem; margin: 4px 0 8px; color: var(--ink);}
@media (prefers-reduced-motion: reduce) {* {transition: none !important;}}
</style>
"""

# One Plotly look for every chart. Streamlit would otherwise put its own theme on top.
TEMPLATE = go.layout.Template(layout=dict(
    font=dict(family="Public Sans, Segoe UI, Arial, sans-serif", size=13, color=INK),
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", bargap=0.32, bargroupgap=0.08,
    xaxis=dict(gridcolor=RULE, zerolinecolor=RULE, linecolor=RULE, tickfont=dict(color=INK_2), automargin=True,
               ticks="outside", ticklen=6, tickcolor="rgba(0,0,0,0)",
               title=dict(standoff=14, font=dict(size=12, color=INK_2))),
    yaxis=dict(gridcolor=RULE, zerolinecolor=RULE, linecolor=RULE, tickfont=dict(color=INK_2), automargin=True,
               ticks="outside", ticklen=6, tickcolor="rgba(0,0,0,0)",
               title=dict(standoff=14, font=dict(size=12, color=INK_2))),
    hoverlabel=dict(bgcolor="white", bordercolor="#B9C6BE", font=dict(color=INK, family="Public Sans, Segoe UI, Arial")),
))


def inject_css() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


def card(title: str | None = None):
    """A bordered container, optionally with a title."""
    c = st.container(border=True)
    if title:
        c.markdown(f'<div class="g-title">{title}</div>', unsafe_allow_html=True)
    return c


def kpi(col, label: str, value: str, sub: str = "", color: str | None = None) -> None:
    """One number in a strip. color: the dataset's colour, when the number belongs to one."""
    sw = f'<span class="sw" style="background:{color}"></span>' if color else ""
    col.markdown(f'<div class="kpi"><div class="lbl">{sw}{label}</div><div class="val">{value}</div>'
                 f'<div class="sub">{sub}</div></div>', unsafe_allow_html=True)


def tally(container, rows: list[tuple[str, str, str, str]]) -> None:
    """A short list of (colour, label, value, small note), values lined up on the right."""
    html = "".join(f'<div><span><span class="sw" style="background:{c}"></span>{label}</span>'
                   f'<span class="n">{value}{f" <small>{note}</small>" if note else ""}</span></div>'
                   for c, label, value, note in rows)
    container.markdown(f'<div class="tally">{html}</div>', unsafe_allow_html=True)


def chart(fig, container=st, key: str | None = None) -> None:
    """Draw a figure in the shared look, with its legend above the plot."""
    facets = bool(fig.layout.annotations) and any(a.yref == "paper" for a in fig.layout.annotations)
    top = 10
    if fig.layout.showlegend is not False and sum(tr.showlegend is not False for tr in fig.data) > 1:
        top = 66 if facets else 40
        px_up = 30 if facets else 8
        plot_h = max(80, (fig.layout.height or 320) - top - 40)
        fig.update_layout(legend=dict(orientation="h", x=0, xanchor="left", y=1 + px_up / plot_h, yanchor="bottom",
                                      title=None, traceorder="normal"))
    elif facets:
        top = 30
    # Streamlit writes its own background colours into the figure unless they are set on it directly.
    fig.update_layout(template=TEMPLATE, plot_bgcolor="white", paper_bgcolor="white", font=TEMPLATE.layout.font, margin=dict(l=0, r=8, t=top, b=0))
    if fig.layout.barmode in ("stack", "relative"):
        fig.update_traces(marker_line=dict(color="white", width=1.5), selector=dict(type="bar"))
    container.plotly_chart(fig, use_container_width=True, theme=None, key=key, config={"displayModeBar": False})


def callout(text: str, kind: str = "") -> None:
    """A tinted note. kind: '' (amber), 'info' (neutral), 'ok' (green) or 'err' (red)."""
    st.markdown(f'<div class="callout {kind}">{text}</div>', unsafe_allow_html=True)


def legend(items: dict[str, str]) -> None:
    html = "".join(f'<span><span class="sw" style="background:{c}"></span>{n}</span>' for n, c in items.items())
    st.markdown(f'<div class="legend-row">{html}</div>', unsafe_allow_html=True)


def pct(x, digits: int = 0) -> str:
    return "–" if x is None or pd.isna(x) else f"{x * 100:.{digits}f}%"
