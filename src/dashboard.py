import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

# The dashboard computes nothing itself: it only displays the snapshot
# built once by src/main.py (provider + analytics).
from main import build_market_snapshot

FONT_FAMILY = "Segoe UI, Inter, -apple-system, sans-serif"

THEMES = {
    "dark": {
        "page_bg": "#0b0f19",
        "card_bg": "#1e293b",
        "text_primary": "#f8fafc",
        "text_secondary": "#94a3b8",
        "text_muted": "#64748b",
        "border": "#334155",
        "card_border": "1px solid #334155",
        "card_shadow": "0 10px 25px -5px rgba(0, 0, 0, 0.5)",
        "plot_template": "plotly_dark",
        "chart_bg": "#1e293b",
        "grid": "#334155",
        "btn_bg": "#1e293b",
        "btn_border": "1px solid #475569",
        "btn_color": "#f8fafc",
        "btn_text": "Light Mode",
        "badge_bg": "rgba(245, 158, 11, 0.15)",
        "badge_border": "1px solid rgba(245, 158, 11, 0.4)",
        "badge_color": "#fbbf24",
        "instrument_color": "#38bdf8",
        "benchmark_color": "#f43f5e",
        "reference_color": "#64748b",
    },
    "light": {
        "page_bg": "#f8fafc",
        "card_bg": "#ffffff",
        "text_primary": "#0f172a",
        "text_secondary": "#64748b",
        "text_muted": "#94a3b8",
        "border": "#e2e8f0",
        "card_border": "1px solid #e2e8f0",
        "card_shadow": "0 4px 6px -1px rgba(0, 0, 0, 0.05)",
        "plot_template": "plotly_white",
        "chart_bg": "#ffffff",
        "grid": "#f1f5f9",
        "btn_bg": "#f1f5f9",
        "btn_border": "1px solid #cbd5e1",
        "btn_color": "#0f172a",
        "btn_text": "Dark Mode",
        "badge_bg": "rgba(217, 119, 6, 0.1)",
        "badge_border": "1px solid rgba(217, 119, 6, 0.3)",
        "badge_color": "#b45309",
        "instrument_color": "#2563eb",
        "benchmark_color": "#dc2626",
        "reference_color": "#94a3b8",
    },
}


def get_theme(is_dark):
    return THEMES["dark" if is_dark else "light"]


def get_mode_badge(snapshot):
    """Show the real provider mode: an approved sample is never shown as live."""
    if "APPROVED_SAMPLE" in snapshot["provider"]:
        return "APPROVED_SAMPLE"
    return "LIVE"


def create_base_100_figure(snapshot, is_dark=True):
    """Base 100 comparison chart of the instrument and its benchmark."""
    t = get_theme(is_dark)
    inst_series = snapshot["instrument_base_100"]
    bm_series = snapshot["benchmark_base_100"]
    inst = snapshot["instrument"]
    bm = snapshot["benchmark"]

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=[row["date"] for row in inst_series],
            y=[row["value"] for row in inst_series],
            mode="lines+markers",
            name=f"{inst['ticker']} ({inst['name']})",
            line=dict(color=t["instrument_color"], width=3),
            marker=dict(size=6, color=t["instrument_color"]),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[row["date"] for row in bm_series],
            y=[row["value"] for row in bm_series],
            mode="lines+markers",
            name=f"{bm['ticker']} ({bm['name']})",
            line=dict(color=t["benchmark_color"], width=2, dash="dash"),
            marker=dict(size=5, color=t["benchmark_color"]),
        )
    )
    fig.add_hline(
        y=100.0,
        line_width=1,
        line_dash="dot",
        line_color=t["reference_color"],
        annotation_text="Base 100 (origin)",
        annotation_position="bottom right",
        annotation_font=dict(color=t["reference_color"], size=11),
    )
    fig.update_layout(
        title=dict(
            text="Base 100 comparison",
            font=dict(size=18, color=t["text_primary"], family=FONT_FAMILY),
        ),
        xaxis=dict(title="Trading date", gridcolor=t["grid"], color=t["text_primary"]),
        yaxis=dict(title="Base 100 level", gridcolor=t["grid"], color=t["text_primary"]),
        template=t["plot_template"],
        plot_bgcolor=t["chart_bg"],
        paper_bgcolor=t["chart_bg"],
        font=dict(color=t["text_primary"], family=FONT_FAMILY),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=40, r=40, t=60, b=40),
        hovermode="x unified",
    )
    return fig


def render_header(snapshot, is_dark):
    t = get_theme(is_dark)
    inst = snapshot["instrument"]
    bm = snapshot["benchmark"]
    return html.Div(
        style={
            "display": "flex",
            "justifyContent": "space-between",
            "alignItems": "center",
            "borderBottom": f"2px solid {t['border']}",
            "paddingBottom": "20px",
            "marginBottom": "28px",
            "flexWrap": "wrap",
            "gap": "16px",
        },
        children=[
            html.Div(
                [
                    html.Div(
                        style={
                            "display": "flex",
                            "alignItems": "center",
                            "gap": "12px",
                            "marginBottom": "8px",
                        },
                        children=[
                            html.H1(
                                "MarketPulse Dashboard",
                                style={
                                    "margin": "0",
                                    "color": t["text_primary"],
                                    "fontSize": "28px",
                                    "fontWeight": "800",
                                },
                            ),
                            html.Span(
                                get_mode_badge(snapshot),
                                id="mode-badge",
                                style={
                                    "backgroundColor": t["badge_bg"],
                                    "border": t["badge_border"],
                                    "color": t["badge_color"],
                                    "fontSize": "11px",
                                    "fontWeight": "700",
                                    "padding": "3px 8px",
                                    "borderRadius": "12px",
                                },
                            ),
                        ],
                    ),
                    html.Div(
                        style={
                            "display": "flex",
                            "gap": "20px",
                            "color": t["text_secondary"],
                            "fontSize": "14px",
                            "flexWrap": "wrap",
                        },
                        children=[
                            html.Span(f"Instrument: {inst['ticker']} - {inst['name']}"),
                            html.Span(f"Benchmark: {bm['ticker']} - {bm['name']}"),
                        ],
                    ),
                    html.Div(
                        style={
                            "display": "flex",
                            "gap": "20px",
                            "color": t["text_secondary"],
                            "fontSize": "14px",
                            "flexWrap": "wrap",
                            "marginTop": "4px",
                        },
                        children=[
                            html.Span(f"Provider: {snapshot['provider']}"),
                            html.Span(f"Lookback: {snapshot['lookback']}"),
                            html.Span(f"Interval: {snapshot['interval']}"),
                        ],
                    ),
                ]
            ),
        ],
    )


def button_style(t):
    return {
        "backgroundColor": t["btn_bg"],
        "color": t["btn_color"],
        "border": t["btn_border"],
        "padding": "10px 18px",
        "borderRadius": "8px",
        "cursor": "pointer",
        "fontWeight": "600",
        "fontSize": "14px",
    }


def render_kpi_card(title, subtitle, value, label, color, t):
    return html.Div(
        style={
            "backgroundColor": t["card_bg"],
            "padding": "22px",
            "borderRadius": "10px",
            "boxShadow": t["card_shadow"],
            "border": t["card_border"],
            "borderLeft": f"5px solid {color}",
        },
        children=[
            html.Div(
                title, style={"fontSize": "12px", "color": t["text_secondary"], "fontWeight": "700"}
            ),
            html.H3(
                subtitle,
                style={"margin": "8px 0 14px 0", "color": t["text_primary"], "fontSize": "18px"},
            ),
            html.Div(value, style={"fontSize": "32px", "fontWeight": "800", "color": color}),
            html.Div(
                label, style={"fontSize": "12px", "color": t["text_muted"], "marginTop": "4px"}
            ),
        ],
    )


def render_kpis(snapshot, is_dark):
    t = get_theme(is_dark)
    inst = snapshot["instrument"]
    bm = snapshot["benchmark"]
    rel_perf = snapshot["relative_performance"]
    rel_color = "#16a34a" if rel_perf >= 0 else "#dc2626"

    return html.Div(
        style={
            "display": "grid",
            "gridTemplateColumns": "repeat(auto-fit, minmax(280px, 1fr))",
            "gap": "22px",
            "marginBottom": "32px",
        },
        children=[
            render_kpi_card(
                "INSTRUMENT",
                f"{inst['ticker']} - {inst['name']}",
                f"{snapshot['instrument_return']:+.2f}%",
                "Period return",
                t["instrument_color"],
                t,
            ),
            render_kpi_card(
                "BENCHMARK",
                f"{bm['ticker']} - {bm['name']}",
                f"{snapshot['benchmark_return']:+.2f}%",
                "Period return",
                t["benchmark_color"],
                t,
            ),
            render_kpi_card(
                "RELATIVE PERFORMANCE",
                f"{inst['ticker']} vs {bm['ticker']}",
                f"{rel_perf:+.2f} pts",
                "Difference in percentage points",
                rel_color,
                t,
            ),
        ],
    )


def page_style(t):
    return {
        "fontFamily": FONT_FAMILY,
        "backgroundColor": t["page_bg"],
        "minHeight": "100vh",
        "padding": "36px 20px",
    }


def chart_card_style(t):
    return {
        "backgroundColor": t["card_bg"],
        "padding": "24px",
        "borderRadius": "10px",
        "boxShadow": t["card_shadow"],
        "border": t["card_border"],
    }


def create_app():
    """Build the Dash application from a single market snapshot."""
    snapshot = build_market_snapshot()
    t = get_theme(True)

    app = Dash(__name__, title="MarketPulse Dashboard")
    app.layout = html.Div(
        id="page-wrapper",
        style=page_style(t),
        children=[
            html.Div(
                style={"maxWidth": "1200px", "margin": "0 auto"},
                children=[
                    # The button stays outside the re-rendered header so that
                    # its click counter is never reset.
                    html.Div(
                        style={
                            "display": "flex",
                            "justifyContent": "flex-end",
                            "marginBottom": "12px",
                        },
                        children=html.Button(
                            t["btn_text"],
                            id="theme-toggle-btn",
                            n_clicks=1,
                            style=button_style(t),
                        ),
                    ),
                    html.Div(id="header-container", children=render_header(snapshot, is_dark=True)),
                    html.Div(id="kpis-container", children=render_kpis(snapshot, is_dark=True)),
                    html.Div(
                        id="chart-card",
                        style=chart_card_style(t),
                        children=[
                            dcc.Graph(
                                id="base-100-comparison-chart",
                                figure=create_base_100_figure(snapshot, is_dark=True),
                                config={"displayModeBar": False},
                            ),
                        ],
                    ),
                ],
            ),
        ],
    )

    @app.callback(
        Output("page-wrapper", "style"),
        Output("header-container", "children"),
        Output("kpis-container", "children"),
        Output("chart-card", "style"),
        Output("base-100-comparison-chart", "figure"),
        Output("theme-toggle-btn", "children"),
        Output("theme-toggle-btn", "style"),
        Input("theme-toggle-btn", "n_clicks"),
        prevent_initial_call=True,
    )
    def toggle_theme(n_clicks):
        # n_clicks starts at 1 (dark); each click switches the theme.
        is_dark = n_clicks % 2 == 1
        theme = get_theme(is_dark)
        return (
            page_style(theme),
            render_header(snapshot, is_dark),
            render_kpis(snapshot, is_dark),
            chart_card_style(theme),
            create_base_100_figure(snapshot, is_dark=is_dark),
            theme["btn_text"],
            button_style(theme),
        )

    return app


def main():
    app = create_app()
    print("MarketPulse Dashboard ready on http://127.0.0.1:8050")
    app.run(debug=False, host="127.0.0.1", port=8050)


if __name__ == "__main__":
    main()
