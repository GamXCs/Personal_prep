"""Small vectorized-arithmetic example separate from Lesson 20's assignment."""

import pandas as pd


observations = pd.DataFrame(
    {"item": ["x", "y"], "actual": [12.0, 19.0], "prediction": [10.0, 22.0]}
)
residual = observations["actual"] - observations["prediction"]
observations["residual"] = residual
observations["squared_error"] = residual * residual

print(observations)
print("index preserved:", observations.index.equals(residual.index))
print("shape:", observations.shape)
