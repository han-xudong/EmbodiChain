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

"""Native KUKA arm presets."""

from __future__ import annotations

from typing import Any, ClassVar
from xml.etree import ElementTree

from scipy.spatial.transform import Rotation

from embodichain.data.urdf import materialize_urdf_subtree
from embodichain.utils import configclass

from .._native_urdf import _NativeSingleArmCfg

__all__ = ["KukaKR6R700Cfg", "KukaKR6R900Cfg"]


@configclass
class KukaKR6R700Cfg(_NativeSingleArmCfg):
    """Configure the KUKA KR 6 R700 sixx native arm and its end-link kinematics."""

    _catalog_id = "KukaKR6R700"
    _asset_path = "KUKA/KR6_R700_sixx/KR6_R700_sixx.urdf"
    _chains = {"arm": ("base_link", "ee_link")}


@configclass
class KukaKR6R900Cfg(_NativeSingleArmCfg):
    """Configure the KUKA KR 6 R900 sixx native arm and its end-link kinematics."""

    _catalog_id = "KukaKR6R900"
    _asset_path = "KUKA/KR6_R900_sixx/KR6_R900_sixx.urdf"
    _chains = {"arm": ("base_link", "ee_link")}

    def _resolve_asset(self, options: dict[str, Any]) -> str:
        source = super()._resolve_asset(options)
        if options.get("fpath"):
            return source
        derivative = materialize_urdf_subtree(
            source, "base_link", edit=_convert_origins
        )
        return self._assemble_derivative(str(derivative))


def _convert_origins(document: ElementTree.Element) -> None:
    # The archive uses a package version as URDF metadata and xyzw origins.
    # Both the simulator and differentiable FK can read the equivalent RPY.
    for origin in document.iter("origin"):
        quat = origin.attrib.pop("quat", None)
        if quat is not None:
            rotation = Rotation.from_quat([float(value) for value in quat.split()])
            rpy = rotation.as_euler("xyz")
            origin.set("rpy", " ".join(str(value) for value in rpy))
