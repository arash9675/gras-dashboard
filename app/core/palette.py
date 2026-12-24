"""Colours, defined once for the app pages and the insight charts.

One fixed colour per meaning, on every page: GFC2020 is always blue and ForTy
always orange. The four agreement outcomes follow from that: "GFC only" is the
GFC blue, "ForTy only" the ForTy orange, both together a green of their own and
neither a grey. Blue and orange stay apart for colour-blind readers, which the
usual green/orange pair does not. The ForTy class colours live with the dataset
definition in pipeline/earth_engine.py, because they come from the ForTy catalog.
"""

GFC_COLOR = "#1F6FB2"
FORTY_COLOR = "#D9601A"
NEUTRAL = "#A3ACA7"       # "neither", other land, no result
INK = "#17211C"
INK_2 = "#55635B"
RULE = "#DCE3DE"

CATEGORY_COLORS = {
    "Both forest": "#14785A",
    "ForTy only": FORTY_COLOR,
    "GFC only": GFC_COLOR,
    "Neither": NEUTRAL,
}

# Shades of orange for the three ways we read ForTy, from broadest to narrowest.
FORTY_SHADES = ["#F0A56B", FORTY_COLOR, "#8F3A0A"]
METRIC_COLORS = {
    "GFC2020: forest": GFC_COLOR,
    "ForTy: any tree class (1-5)": FORTY_SHADES[0],
    "ForTy: forest classes (1-4)": FORTY_SHADES[1],
    "ForTy: natural forest (1-2)": FORTY_SHADES[2],
}

# What ForTy sees where GFC2020 says non-forest.
REASON_COLORS = {
    "Natural forest": "#B4322E",
    "Planted / plantation": "#D977A8",
    "Tree crops": "#D99A00",
    "Other land": NEUTRAL,
}

# GFC2020 forest share, light to dark, for the map.
GFC_RAMP = ["#C9D1CC", "#8DBADF", "#5B9BD0", GFC_COLOR, "#124A7C"]

REGION_COLORS = {"Uganda": "#7A4FC9", "Brazil": "#0A8F86", "Other": "#5F6368"}
