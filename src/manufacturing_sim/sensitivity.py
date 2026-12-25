from pathlib import Path

import pandas as pd
import plotly.graph_objects as go

from plotly.subplots import make_subplots

# optimization algorithm: select the optimal configuration
def select_optimal_configuration(df):
    ranked = df.sort_values(
        by=["throughput", "average_lead_time", "final_wip"],
        ascending=[False, True, True]
    )

    return ranked.iloc[0]   # return first row of the ranked df

# create dashboard
def create_sensitivity_dashboard(df):
    df = df.sort_values("buffer_capacity")

    fig = make_subplots(
        rows=2,
        cols=2,
        subplot_titles=[
            "Throughput vs. Buffer Capacity",
            "Lead Time vs. Buffer Capacity",
            "WIP vs. Buffer Capacity",
            "Machine State vs. Buffer Capacity"
        ],
        vertical_spacing=0.15,
        horizontal_spacing=0.12
    )

    metrics = [
        ("throughput", "Throughput",
         "#3B82F6", 1, 1),

        ("average_lead_time", "Lead Time",
         "#06B6D4", 1, 2),

        ("final_wip", "Final WIP",
         "#F59E0B", 2, 1),

        ("cnc_01_utilization", "CNC-01 Processing",
         "#22C55E", 2, 2),

        ("cnc_01_blocked", "CNC-01 Blocking",
         "#F59E0B", 2, 2),

        ("cnc_02_utilization", "CNC-02 Processing",
         "#8B5CF6", 2, 2)
    ]

    for metric, name, color, row, col in metrics:
        fig.add_trace(
            go.Scatter(
                x=df["buffer_capacity"],
                y=df[metric],
                mode="lines+markers",
                name=name,
                line=dict(color=color, width=2.5),
                marker=dict(size=7)
            ),
            row=row,
            col=col
        )

    fig.update_xaxes(
        title_text="Buffer Capacity (parts)"
    )

    fig.update_yaxes(
        title_text="Throughput (parts/hr)",
        row=1, col=1
    )

    fig.update_yaxes(
        title_text="Lead Time (s)",
        row=1, col=2
    )

    fig.update_yaxes(
        title_text="WIP (parts)",
        row=2, col=1
    )

    fig.update_yaxes(
        title_text="Percentage (%)",
        range=[0, 105],
        row=2, col=2
    )

    fig.update_layout(
        title="Manufacturing Buffer Sensitivity Analysis",
        template="plotly_white",
        height=800,
        legend=dict(
            orientation="h",
            y=-0.15
        )
    )

    return fig

def print_recommendation(df):
    optimal = select_optimal_configuration(df)

    largest = df.loc[
        df["buffer_capacity"].idxmax()
    ]

    lead_time_reduction = (
        1 - optimal["average_lead_time"]
        / largest["average_lead_time"]
    ) * 100

    wip_reduction = (
        1 - optimal["final_wip"]
        / largest["final_wip"]
    ) * 100

    print("\n========== Optimization Results ==========")

    print(
        f"Optimal buffer capacity: "
        f"{optimal['buffer_capacity']:.0f}"
    )

    print(
        f"Throughput: "
        f"{optimal['throughput']:.3f} parts/hr"
    )

    print(
        f"Average lead time: "
        f"{optimal['average_lead_time']:.2f} s"
    )

    print(
        f"Final WIP: "
        f"{optimal['final_wip']:.0f} parts"
    )

    print(
        f"\nLead time reduction: "
        f"{lead_time_reduction:.2f}%"
    )

    print(
        f"WIP reduction: "
        f"{wip_reduction:.2f}%"
    )

def main():
    input_path = Path(
        "outputs/buffer_experiments.csv"
    )

    df = pd.read_csv(input_path)

    print_recommendation(df)

    fig = create_sensitivity_dashboard(df)

    output_path = Path(
        "outputs/buffer_sensitivity.html"
    )

    fig.write_html(
        str(output_path),
        include_plotlyjs=True
    )

    print(f"\nDashboard exported to: {output_path}")


if __name__ == "__main__":
    main()
    