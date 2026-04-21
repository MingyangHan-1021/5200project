# theme.py — shared across all team members
#
# COLOR PHILOSOPHY:
#   Blue  = default (frequency, trends, counts, geography)
#   Red   = deaths, lethality, escalation, danger
#   Gold  = secondary metrics, annotations, highlights
#   Gray  = unknown, unattributed, inactive, background
#
# Rule: if a chart doesn't involve death or danger, use blue.
# Red should feel like a warning when it appears.

THEME = {
    # ── Core Blues ──
    "primary": "#4A90D9",  # Steel Blue — main chart color
    "primary_light": "#7EB6FF",  # Light Blue — hover states, fills
    "primary_dark": "#2B5C8A",  # Dark Blue — borders, emphasis
    # ── Danger / Emphasis ──
    "danger": "#D72638",  # Crimson — deaths, lethality, escalation
    "danger_light": "#E85D6C",  # Soft Red — fills, areas
    "danger_dark": "#9B1B2A",  # Deep Red — dark accents
    # ── Secondary / Highlights ──
    "secondary": "#F4A236",  # Warm Gold — secondary metrics, wounds
    "secondary_light": "#FFCB6B",  # Light Gold — fills
    "secondary_dark": "#C47F1A",  # Dark Gold — borders
    # ── Success / De-escalation ──
    "success": "#2EA043",  # Green — decline, peace, resolution
    "success_light": "#56D364",  # Light Green
    # ── Neutral / Inactive ──
    "muted": "#7D8590",  # Gray — unknown, unattributed
    "muted_light": "#A0A8B4",  # Light Gray
    "muted_dark": "#484F58",  # Dark Gray
    # ── Backgrounds ──
    "background": "#0D1117",  # Deep Black
    "surface": "#161B22",  # Elevated surface
    "text": "#E6EDF3",  # Soft White
    "text_muted": "#7D8590",  # Muted labels
    "grid": "#21262D",  # Subtle gridlines
    "border": "#30363D",  # Borders
    # ── Typography ──
    "font": "Georgia",
    "font_mono": "JetBrains Mono, Courier New",
    # ── Font Sizes ──
    "font_size": {
        "xs": 11,
        "sm": 13,
        "base": 16,
        "md": 18,
        "lg": 24,
        "xl": 36,
        "xxl": 52,
    },
    # ── Font Weights ──
    "font_weight": {
        "normal": 400,
        "medium": 500,
        "bold": 700,
    },
    # ── Chart Palettes ──
    #
    # Default: blue-dominant for general charts
    "palette": [
        "#4A90D9",  # Steel Blue
        "#7EB6FF",  # Light Blue
        "#2B5C8A",  # Dark Blue
        "#F4A236",  # Gold
        "#7D8590",  # Gray
        "#2EA043",  # Green
    ],
    # Danger: for charts about deaths, lethality, escalation
    "palette_danger": [
        "#D72638",  # Crimson
        "#E85D6C",  # Soft Red
        "#F4A236",  # Gold
        "#9B1B2A",  # Deep Red
        "#7D8590",  # Gray
    ],
    # Categorical: for charts with many categories (treemaps, etc.)
    "palette_categorical": [
        "#4CC9F0",  # Cyan
        "#F72585",  # Hot Pink
        "#7209B7",  # Deep Purple
        "#4ADE80",  # Mint Green
        "#F4A236",  # Warm Gold
        "#4A90D9",  # Steel Blue
        "#FB923C",  # Tangerine
        "#A78BFA",  # Lavender
        "#2DD4BF",  # Teal
        "#F87171",  # Coral
        "#FBBF24",  # Sunflower
        "#818CF8",  # Periwinkle
    ],
    # Diverging: for attributed vs unattributed, known vs unknown
    "palette_diverging": [
        "#4A90D9",  # Blue (known, attributed, positive)
        "#D72638",  # Red (unknown, unattributed, negative)
    ],
    # ── Layout ──
    "chart_height": 500,
    "border_radius": 8,
}


# ── Plotly layout defaults (apply to every figure) ──
PLOTLY_LAYOUT = {
    "paper_bgcolor": THEME["background"],
    "plot_bgcolor": THEME["background"],
    "font": {
        "family": THEME["font"],
        "color": THEME["text"],
        "size": THEME["font_size"]["base"],
    },
    "title_font": {
        "family": THEME["font"],
        "color": THEME["text"],
        "size": THEME["font_size"]["md"],
    },
    "xaxis": {
        "gridcolor": THEME["grid"],
        "tickcolor": THEME["text_muted"],
        "tickfont": {"color": THEME["text_muted"], "size": THEME["font_size"]["sm"]},
        "title_font": {"color": THEME["text"]},
        "linecolor": THEME["border"],
        "zerolinecolor": THEME["grid"],
    },
    "yaxis": {
        "gridcolor": THEME["grid"],
        "tickcolor": THEME["text_muted"],
        "tickfont": {"color": THEME["text_muted"], "size": THEME["font_size"]["sm"]},
        "title_font": {"color": THEME["text"]},
        "linecolor": THEME["border"],
        "zerolinecolor": THEME["grid"],
    },
    "legend": {
        "bgcolor": "rgba(0,0,0,0)",
        "font": {"color": THEME["text"], "size": THEME["font_size"]["sm"]},
    },
    "hoverlabel": {
        "bgcolor": THEME["surface"],
        "font": {"family": THEME["font"], "color": THEME["text"]},
        "bordercolor": THEME["border"],
    },
    "colorway": THEME["palette"],
}


# ── Helpers ──
def apply_theme(fig):
    """Apply the shared theme to a Plotly figure."""
    fig.update_layout(**PLOTLY_LAYOUT)
    return fig


def apply_danger_theme(fig):
    """Apply the danger palette — use for death/lethality charts."""
    fig.update_layout(**PLOTLY_LAYOUT)
    fig.update_layout(colorway=THEME["palette_danger"])
    return fig
