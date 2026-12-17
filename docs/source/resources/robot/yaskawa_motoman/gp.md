# Yaskawa Motoman GP7 and GP12

These are fixed-base bare-arm presets. The `arm` control part follows the published URDF joint order. Numerical FK and IK use the native end frame `ee_link`. Positive authored drive limits are kept; where the archive leaves effort or velocity at zero, a simulation-only cap supplies a usable preview default.

| Model | Catalog ID | Configuration | Independent joints |
| --- | --- | --- | --- |
| Yaskawa Motoman GP7 | `MotomanGP7` | `MotomanGP7Cfg` | 6 |
| Yaskawa Motoman GP12 | `MotomanGP12` | `MotomanGP12Cfg` | 6 |

```bash
embodichain preview-robot --robot MotomanGP7 --viser
```

```python
from embodichain.robot_registry import resolve_robot_cfg

cfg = resolve_robot_cfg("MotomanGP7")
```
