from pathlib import Path

import plotly.graph_objects as go
from plotly.subplots import make_subplots

from manufacturing_sim.production_line import simulate

from manufacturing_sim.analytics import (
    calculate_production_kpis,
    calculate_machine_statistics
)

from manufacturing_sim.visualization import STATE_COLORS

def create_dashboard(results):
    kpis = calculate_production_kpis(results)
    statistics = calculate_machine_statistics(results)

    fig = make_subplots(
        rows=4,
        cols=3,

        specs=[
            [
                {"type": "indicator"},
                {"type": "indicator"},
                {"type": "indicator"}
            ],
            [
                {"type": "indicator"},
                {"type": "indicator"},
                {"type": "indicator"}
            ],
            [
                {"colspan": 2},
                None,
                {}
            ],
            [
                {"colspan": 2},
                None,
                {}
            ]
        ],

        subplot_titles=[
            "", "", "",
            "", "", "",
            "Machine State Distribution",
            "Machine Utilization",
            "Cumulative Production",
            "Product Lead Time"
        ],

        vertical_spacing=0.10,
        horizontal_spacing=0.10,
        row_heights=[0.15, 0.15, 0.35, 0.35]
    )
    bottleneck_cycle = max(
        machine.cycle_time
        for machine in results["machines"]
    )

    indicators = [
        ("Finished Products",
         kpis["finished_products"], "", 1, 1),

        ("Throughput",
         kpis["throughput"], " /hr", 1, 2),

        ("Average Lead Time",
         kpis["average_lead_time"], " s", 1, 3),

        ("Final WIP",
         kpis["wip"], "", 2, 1),

        ("Theoretical Capacity",
         kpis["theoretical_capacity"], " /hr", 2, 2),

        (f"Bottleneck: {kpis['bottleneck']}",
         bottleneck_cycle, " s", 2, 3)
    ]

    for title, value, suffix, row, col in indicators:
        fig.add_trace(
            go.Indicator(
                mode="number",
                value=value,
                title={"text": title},
                number={
                    "suffix": suffix,
                    "font": {"size": 32}
                }
            ),
            row=row,
            col=col
        )
    for state in statistics.columns:
        fig.add_trace(
            go.Bar(
                x=statistics[state],
                y=statistics.index,
                orientation="h",
                name=state.capitalize(),
                marker_color=STATE_COLORS[state],
                hovertemplate=(
                    "%{y}<br>"
                    f"{state.capitalize()}: "
                    "%{x:.2f}%"
                    "<extra></extra>"
                )
            ),
            row=3,
            col=1
        )

    fig.add_trace(
        go.Bar(
            x=statistics.index,
            y=statistics["processing"],
            marker_color="#3B82F6",
            name="Utilization",
            showlegend=False,
            hovertemplate="%{x}: %{y:.2f}%<extra></extra>"
        ),
        row=3,
        col=3
    )

    finished_parts = sorted(
        results["finished_parts"],
        key=lambda part: part.completed_at
    )

    completion_times = [
        0,
        *[part.completed_at for part in finished_parts],
        results["duration"]
    ]

    cumulative_counts = [
        *range(len(finished_parts) + 1),
        len(finished_parts)
    ]

    fig.add_trace(
        go.Scatter(
            x=completion_times,
            y=cumulative_counts,
            mode="lines",
            line={
                "shape": "hv",
                "color": "#3B82F6",
                "width": 3
            },
            fill="tozeroy",
            name="Finished Products",
            showlegend=False
        ),
        row=4,
        col=1
    )

    fig.add_trace(
        go.Bar(
            x=[
                f"P{part.part_id}"
                for part in finished_parts
            ],
            y=[
                part.lead_time
                for part in finished_parts
            ],
            marker_color="#06B6D4",
            name="Lead Time",
            showlegend=False,
            hovertemplate=(
                "%{x}<br>"
                "Lead time: %{y:.2f} s"
                "<extra></extra>"
            )
        ),
        row=4,
        col=3
    )

    fig.update_layout(
        title="Intelligent Manufacturing | KPI Dashboard",
        template="plotly_white",
        barmode="stack",
        height=1000,
        margin=dict(l=80, r=60, t=100, b=60),
        legend=dict(
            orientation="h",
            x=0,
            y=-0.08
        )
    )

    fig.update_xaxes(
        title_text="State Distribution (%)",
        range=[0, 100],
        row=3,
        col=1
    )

    fig.update_yaxes(
        autorange="reversed",
        row=3,
        col=1
    )

    fig.update_yaxes(
        title_text="Utilization (%)",
        range=[0, 100],
        row=3,
        col=3
    )

    fig.update_xaxes(
        title_text="Simulation Time (s)",
        row=4,
        col=1
    )

    fig.update_yaxes(
        title_text="Finished Products",
        row=4,
        col=1
    )

    fig.update_yaxes(
        title_text="Lead Time (s)",
        row=4,
        col=3
    )

    return fig

def main():
    duration = 300

    results = simulate(duration)

    dashboard = create_dashboard(results)

    output_dir = Path("outputs")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "kpi_dashboard.html"

    dashboard.write_html(
        str(output_path),
        include_plotlyjs=True
    )

    print(f"\nDashboard exported to: {output_path}")


if __name__ == "__main__":
    main()
