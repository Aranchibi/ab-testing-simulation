"""
generate_data.py

Simulates event-level data for an A/B test on a checkout page redesign.

Scenario
--------
An e-commerce site wants to test a redesigned checkout page (variant B)
against the current one (variant A / control). The primary metric is
conversion rate (session -> completed purchase). A secondary metric,
average order value (AOV), is tracked too, which is what motivates the
multiple-comparisons discussion in the analysis notebook.

Ground-truth parameters (only used to GENERATE the synthetic data --
in a real experiment you would not know these):
    p_A = 0.10   control conversion rate
    p_B = 0.12   treatment conversion rate (true +2pp uplift)
    AOV_A ~ Normal(45, 12)
    AOV_B ~ Normal(46, 12)   (small, mostly noise-driven uplift)

Sample size is derived from a power analysis (see notebook) rather than
picked arbitrarily, then used here to generate the dataset.

Output: data/ab_test_data.csv with columns
    user_id, group, converted, order_value
(order_value is null/blank for users who did not convert)
"""

import numpy as np
import pandas as pd

RANDOM_SEED = 42
N_PER_GROUP = 3835  # from the power analysis in the notebook (alpha=0.05, power=0.8)

TRUE_P_A = 0.10
TRUE_P_B = 0.12
TRUE_AOV_MEAN_A = 45.0
TRUE_AOV_MEAN_B = 46.0
AOV_STD = 12.0


def simulate(n_per_group: int = N_PER_GROUP, seed: int = RANDOM_SEED) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    rows = []
    for group, p, aov_mean in [
        ("A", TRUE_P_A, TRUE_AOV_MEAN_A),
        ("B", TRUE_P_B, TRUE_AOV_MEAN_B),
    ]:
        converted = rng.binomial(1, p, size=n_per_group)
        order_value = np.where(
            converted == 1,
            rng.normal(aov_mean, AOV_STD, size=n_per_group).clip(min=5),
            np.nan,
        )
        rows.append(
            pd.DataFrame(
                {
                    "group": group,
                    "converted": converted,
                    "order_value": order_value,
                }
            )
        )

    df = pd.concat(rows, ignore_index=True)
    df.insert(0, "user_id", range(1, len(df) + 1))
    df = df.sample(frac=1, random_state=seed).reset_index(drop=True)  # shuffle
    return df


if __name__ == "__main__":
    df = simulate()
    df.to_csv("data/ab_test_data.csv", index=False)
    print(f"Wrote {len(df)} rows to data/ab_test_data.csv")
    print(df.groupby("group")["converted"].mean())
