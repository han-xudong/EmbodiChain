# KUKA KR 6 R700 and R900

These are fixed-base bare-arm presets. The `arm` control part follows the published URDF joint order. Numerical FK and IK use the native end frame `ee_link`. Positive authored drive limits are kept; where the archive leaves effort or velocity at zero, a simulation-only cap supplies a usable preview default.

| Model | Catalog ID | Configuration | Independent joints |
| --- | --- | --- | --- |
| KUKA KR 6 R700 sixx | `KukaKR6R700` | `KukaKR6R700Cfg` | 6 |
| KUKA KR 6 R900 sixx | `KukaKR6R900` | `KukaKR6R900Cfg` | 6 |

For the R900, a cached derivative translates the source quaternion origins
to equivalent URDF roll, pitch and yaw rotations. Both simulation and the arm
solver use that derivative with the original meshes and joint limits.

```bash
embodichain preview-robot --robot KukaKR6R700 --viser
```

```python
from embodichain.robot_registry import resolve_robot_cfg

cfg = resolve_robot_cfg("KukaKR6R700")
```
