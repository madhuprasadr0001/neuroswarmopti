import numpy as np


def percentile_recommendation(
    values,
    percentile=90,
    safety_margin=0.10,
):
    values = np.asarray(values)

    value = np.percentile(
        values,
        percentile
    )

    return float(
        value * (1 + safety_margin)
    )