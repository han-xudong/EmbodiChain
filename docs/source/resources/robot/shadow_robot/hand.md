# Shadow Dexterous Hand

The preset selects the hand and forearm articulation from the original pen task USD. Its native 24 revolute joints use the `eef` group. The pen, task scene and task controller are excluded.

The shared `ShadowHandPen` download contains the original USD task scene and
reset states. The loader prefers `task_assets/ShadowHandPen.zip` and supports
the prior `robot_assets/` location on existing dataset revisions.

| Model | Catalog ID | Configuration | Independent joints |
| --- | --- | --- | --- |
| Shadow Dexterous Hand | `ShadowHand` | `ShadowHandCfg` | 24 |

```bash
embodichain preview-robot --robot ShadowHand --viser
```

```python
from embodichain.robot_registry import resolve_robot_cfg

cfg = resolve_robot_cfg("ShadowHand")
```
