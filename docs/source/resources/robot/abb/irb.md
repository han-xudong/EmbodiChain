# ABB IRB 1200 and IRB 2600

These are fixed-base bare-arm presets. The `arm` control part follows the published URDF joint order. Numerical FK and IK use the native end frame `ee_link`. Positive authored drive limits are kept; where the archive leaves effort or velocity at zero, a simulation-only cap supplies a usable preview default.

| Model | Catalog ID | Configuration | Independent joints |
| --- | --- | --- | --- |
| ABB IRB 1200-5/0.9 | `ABBIRB1200` | `ABBIRB1200Cfg` | 6 |
| ABB IRB 2600-12/1.65 | `ABBIRB2600` | `ABBIRB2600Cfg` | 6 |

```bash
embodichain preview-robot --robot ABBIRB1200 --viser
```

```python
from embodichain.robot_registry import resolve_robot_cfg

cfg = resolve_robot_cfg("ABBIRB1200")
```
