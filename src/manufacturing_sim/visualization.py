from pathlib import Path

import pandas as pd
import plotly.graph_objects as go

STATE_COLORS = {
    "processing": "#22C55E",
    "blocked": "#F59E0B",
    "starved": "#8B5CF6",
    "idle": "#94A3B8"
}

MACHINE_ORDER = [
    "CNC-01",
    "CNC-02",
    "WASH-01",
    "QC-01"
]

def create_state_gantt(csv_path):
    df = pd.read_csv(csv_path)

    fig = go.Figure()

    for state, color in STATE_COLORS.items():
        state_df = df[df["state"] == state]

        if state_df.empty:
            continue

        fig.add_trace(
            go.Bar(
                y=state_df["machine_id"],
                x=state_df["duration"],
                base=state_df["start_time"],
                orientation="h",
                name=state.capitalize(),
                marker_color=color,
                width=0.6,
                customdata=state_df[
                    ["start_time", "end_time"]
                ].to_numpy(),

                hovertemplate=(
                    "<b>%{y}</b><br>"
                    f"State: {state}<br>"
                    "Start: %{customdata[0]} s<br>"
                    "End: %{customdata[1]} s<br>"
                    "Duration: %{x} s"
                    "<extra></extra>"
                )
            )
        )

    fig.update_layout(
        title="Manufacturing Machine State Timeline",
        xaxis_title="Simulation Time (s)",
        yaxis_title="Machine",
        barmode="overlay",
        template="plotly_dark",
        height=450,
        hovermode="closest",
        legend_title="Machine State"
    )

    fig.update_yaxes(
        categoryorder="array",
        categoryarray=MACHINE_ORDER,
        autorange="reversed"
    )

    fig.update_xaxes(
        rangemode="tozero"
    )

    return fig
