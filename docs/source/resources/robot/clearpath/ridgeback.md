# Clearpath Ridgeback

The published Ridgeback URDF contains zero movable joints. The chassis loads and can be moved as a root body. Wheel-joint commands and a drive model are outside this preset. The loader resolves the archive's original chassis meshes without changing the source geometry.

| Model | Catalog ID | Configuration | Independent joints |
| --- | --- | --- | --- |
| Clearpath Ridgeback | `RidgeBack` | `RidgeBackCfg` | 0 |

```bash
embodichain preview-robot --robot RidgeBack --viser
```

```python
from embodichain.robot_registry import resolve_robot_cfg

cfg = resolve_robot_cfg("RidgeBack")
```
