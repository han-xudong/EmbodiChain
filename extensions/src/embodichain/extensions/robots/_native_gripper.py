# ----------------------------------------------------------------------------
# Copyright (c) 2021-2026 DexForce Technology Co., Ltd.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
# ----------------------------------------------------------------------------

"""Standalone gripper configuration for uncalibrated joint-space presets."""

from __future__ import annotations

from typing import Any

from embodichain.lab.sim.cfg import ParallelJawGripperCfg, RigidBodyPhysicsCfg


class _NativePreviewGripperCfg(ParallelJawGripperCfg):
    def _build_defaults(self, init_dict: dict[str, Any] | None = None) -> None:
        super()._build_defaults(init_dict)
        self.init_qpos_joint_names = list(self.control_parts["eef"])
        self.attrs = RigidBodyPhysicsCfg()
