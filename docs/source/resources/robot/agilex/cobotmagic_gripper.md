# CobotMagic V70 and V100 grippers

## V70

`CobotMagicV70` (`CobotMagicV70Cfg`) exposes the
`eef` group with `open` and `grasp` joint commands. Contact geometry and
opening width require [separate calibration](../parallel_jaw_grippers.md#joint-space-presets).

```bash
embodichain preview-robot --robot CobotMagicV70 --viser
```

## V100

`CobotMagicV100GripperCfg` is a `ParallelJawGripperCfg` registered as `CobotMagicV100Gripper`.
It exposes the native finger joints in `eef`, including source mimic followers,
and declares no arm IK solver or serial FK chain. Simulation drive values are
presets rather than manufacturer actuator specifications.

```python
from embodichain.extensions.robots import CobotMagicV100GripperCfg

cfg = CobotMagicV100GripperCfg.from_dict({})
```

The same model-owned pure data supplies mounted or existing embodiment bindings.
See [parallel-jaw binding and TCP resolution](../parallel_jaw_grippers.md) for
command ownership, static metadata access, source verification and migration.
