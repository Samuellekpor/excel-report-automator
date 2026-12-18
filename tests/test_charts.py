import plotly.graph_objects as go

import charts


def test_style_accepts_a_title_without_losing_the_theme_font():
    fig = go.Figure()
    charts._style(fig, title="Correlation between number columns")
    assert fig.layout.title.text == "Correlation between number columns"
    assert fig.layout.title.font.size == charts.CHART_LAYOUT["title"]["font"]["size"]
