from pathlib import Path

import pandas as pd
import plotly.graph_objects as go

# machine state colours
STATE_COLORS = {
    "processing": "#22C55E",
    "blocked": "#F59E0B",
    "starved": "#8B5CF6",
    "idle": "#94A3B8"
}

# machine order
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

def create_operation_gantt(csv_path):
    df = pd.read_csv(csv_path)

    fig = go.Figure()

    part_ids = sorted(df["part_id"].unique())

    # colour palette
    colors = [
        "#3B82F6",
        "#22C55E",
        "#A855F7",
        "#F59E0B",
        "#06B6D4",
        "#EC4899",
        "#6366F1",
        "#64748B",
        "#14B8A6",
        "#EF4444",
        "#EAB308"
    ]

    for index, part_id in enumerate(part_ids):
        part_df = df[df["part_id"] == part_id]

        color = colors[index % len(colors)]

        fig.add_trace(
            go.Bar(
                y=part_df["machine_id"],
                x=part_df["duration"],
                base=part_df["start_time"],
                orientation="h",
                name=f"Part {part_id}",
                marker_color=color,
                width=0.6,
                text=[f"P{part_id}"] * len(part_df),
                textposition="inside",

                customdata=part_df[
                    ["start_time", "end_time"]
                ].to_numpy(),

                hovertemplate=(
                    "<b>%{y}</b><br>"
                    f"Part: {part_id}<br>"
                    "Start: %{customdata[0]} s<br>"
                    "End: %{customdata[1]} s<br>"
                    "Duration: %{x} s"
                    "<extra></extra>"
                )
            )
        )

    fig.update_layout(
        title="Manufacturing Part Operation Timeline",
        xaxis_title="Simulation Time (s)",
        yaxis_title="Machine",
        barmode="overlay",
        template="plotly_dark",
        height=450,
        hovermode="closest",
        legend_title="Part ID"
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

def main():
    output_dir = Path("outputs")

    state_fig = create_state_gantt(
        output_dir / "state_intervals.csv"
    )

    operation_fig = create_operation_gantt(
        output_dir / "line_operations.csv"
    )

    state_path = output_dir / "machine_state_gantt.html"

    operation_path = output_dir / "part_operation_gantt.html"

    state_fig.write_html(
        str(state_path),
        include_plotlyjs=True
    )

    operation_fig.write_html(
        str(operation_path),
        include_plotlyjs=True
    )

    print(f"State Gantt chart: {state_path}")
    print(f"Operation Gantt chart: {operation_path}")

if __name__ == "__main__":
    main()
    