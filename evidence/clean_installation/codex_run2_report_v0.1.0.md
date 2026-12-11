# PHANTOM-Agent recording analysis

Input: amplitude; usable samples: 401; complete windows: 4.
Rejected raw rows: 0; gaps over limit: 0.

Model: bundle. Window predictions: 2 empty, 2 walking.

Window macro F1: 1.000.
Confusion matrix (true rows, predicted columns; empty, walking): [[2, 0], [0, 2]].

| Feature | Min | Median | Max |
| --- | ---: | ---: | ---: |
| lltf_mean | 20 | 20 | 20 |
| lltf_std | 0.14142 | 1.3965 | 3.182 |
| lltf_mean_absolute_change | 0.063371 | 0.62579 | 1.4258 |
| htltf_mean | 20 | 20 | 20 |
| htltf_std | 0.14142 | 1.3965 | 3.182 |
| htltf_mean_absolute_change | 0.06427 | 0.63467 | 1.4461 |

Limitations:
- The declared layout must match the original recording; column count alone cannot verify carrier identity.
- Gap-aware linear interpolation does not apply an anti-alias filter.
- Predictions are model outputs, not verified occupancy or evidence of transfer to another room.
- Window metrics are descriptive; overlapping windows are not independent samples.
- Only the empty/walking task is supported. Stationary people and furniture movement are outside its scope.
- Forest probabilities are uncalibrated scores, not validated confidence.
