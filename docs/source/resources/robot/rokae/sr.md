# ROKAE SR3 and SR5

These are fixed-base bare-arm presets. The `arm` control part follows the published URDF joint order. Numerical FK and IK use the native end frame `ee_link`. Positive authored drive limits are kept; where the archive leaves effort or velocity at zero, a simulation-only cap supplies a usable preview default.

| Model | Catalog ID | Configuration | Independent joints |
| --- | --- | --- | --- |
| ROKAE SR3 | `RokaeSR3` | `RokaeSR3Cfg` | 6 |
| ROKAE SR5 | `RokaeSR5` | `RokaeSR5Cfg` | 6 |

```bash
embodichain preview-robot --robot RokaeSR3 --viser
```

```python
from embodichain.robot_registry import resolve_robot_cfg

cfg = resolve_robot_cfg("RokaeSR3")
```
