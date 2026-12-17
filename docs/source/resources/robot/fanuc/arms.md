# FANUC M-20iA and R-2000iC

These are fixed-base bare-arm presets. The `arm` control part follows the published URDF joint order. Numerical FK and IK use the native end frame `ee_link`. Positive authored drive limits are kept; where the archive leaves effort or velocity at zero, a simulation-only cap supplies a usable preview default.

| Model | Catalog ID | Configuration | Independent joints |
| --- | --- | --- | --- |
| FANUC M-20iA | `FanucM20iA` | `FanucM20iACfg` | 6 |
| FANUC R-2000iC/165F | `FanucR2000iC` | `FanucR2000iCCfg` | 6 |

```bash
embodichain preview-robot --robot FanucM20iA --viser
```

```python
from embodichain.robot_registry import resolve_robot_cfg

cfg = resolve_robot_cfg("FanucM20iA")
```
