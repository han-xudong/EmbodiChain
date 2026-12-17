# Han's Robot Elfin E05 and E10

These are fixed-base bare-arm presets. The `arm` control part follows the published URDF joint order. Numerical FK and IK use the native end frame `ee_link`. Positive authored drive limits are kept; where the archive leaves effort or velocity at zero, a simulation-only cap supplies a usable preview default.

| Model | Catalog ID | Configuration | Independent joints |
| --- | --- | --- | --- |
| Han's Elfin E05 | `HansE05` | `HansE05Cfg` | 6 |
| Han's Elfin E10 | `HansE10` | `HansE10Cfg` | 6 |

The E05 preset creates a cached derivative for its malformed Joint6 offset.
The 156.5 mm dimension is taken from the E05 side view in the
[Elfin technical specifications](https://aniro.home.pl/files/23%20ROBOTY/Karta%20katalogowa%20roboty%20Elfin%20HANs.pdf#page=2).
Both simulation and the arm solver read the corrected derivative.

```bash
embodichain preview-robot --robot HansE05 --viser
```

```python
from embodichain.robot_registry import resolve_robot_cfg

cfg = resolve_robot_cfg("HansE05")
```
