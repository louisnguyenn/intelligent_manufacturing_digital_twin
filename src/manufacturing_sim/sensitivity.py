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
