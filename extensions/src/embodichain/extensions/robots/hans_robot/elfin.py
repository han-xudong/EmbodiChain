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

"""Native Han's arm presets."""

from __future__ import annotations

from typing import Any, ClassVar
from xml.etree import ElementTree

from embodichain.data.urdf import materialize_urdf_subtree
from embodichain.utils import configclass

from .._native_urdf import _NativeSingleArmCfg

__all__ = ["HansE05Cfg", "HansE10Cfg"]


@configclass
class HansE05Cfg(_NativeSingleArmCfg):
    """Configure the Han's Elfin E05 native arm and its end-link kinematics."""

    _catalog_id = "HansE05"
    _asset_path = "Hans/E05/E05.urdf"
    _chains = {"arm": ("base_link", "ee_link")}

    def _resolve_asset(self, options: dict[str, Any]) -> str:
        source = super()._resolve_asset(options)
        if options.get("fpath"):
            return source
        derivative = materialize_urdf_subtree(source, "base_link", edit=_fix_e05_origin)
        return self._assemble_derivative(str(derivative))


@configclass
class HansE10Cfg(_NativeSingleArmCfg):
    """Configure the Han's Elfin E10 native arm and its end-link kinematics."""

    _catalog_id = "HansE10"
    _asset_path = "Hans/E10/E10.urdf"
    _chains = {"arm": ("base_link", "ee_link")}


def _fix_e05_origin(document: ElementTree.Element) -> None:
    origin = document.find("./joint[@name='Joint6']/origin")
    if origin is not None and origin.get("xyz") == "0.0 0.0 0.156.5":
        # The Elfin E05 dimension drawing gives the wrist offset as 156.5 mm.
        origin.set("xyz", "0.0 0.0 0.1565")
