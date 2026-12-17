# LEAP Hand

The right-hand preset loads only the hand articulation from the original cube task USD. Its 16 native joints use the `eef` group. The cube, task scene and task controller are excluded.

The shared `LeapHandCubeFaceTurn` download contains the original USD task
scene and reset state. The loader prefers `task_assets/LeapHandCubeFaceTurn.zip`
and supports the prior `robot_assets/` location on existing dataset revisions.

| Model | Catalog ID | Configuration | Independent joints |
| --- | --- | --- | --- |
| LEAP Hand | `LeapHand` | `LeapHandCfg` | 16 |

```bash
embodichain preview-robot --robot LeapHand --viser
```

```python
from embodichain.robot_registry import resolve_robot_cfg

cfg = resolve_robot_cfg("LeapHand")
```
