Universal Robots
================

Official Universal Robots configurations live in the
``embodichain.extensions.robots.universal_robots`` manufacturer namespace. The six
supported UR models share one family page and configuration class.

.. list-table::
   :class: robot-catalog
   :header-rows: 1
   :widths: 30 32 38

   * - Model
     - Catalog ID
     - Configuration class
   * - :doc:`UR3, UR5, UR10 and e variants <ur_robot>`
     - ``URRobot``
     - ``URRobotCfg``

UR3, UR3e, UR5, UR5e, UR10 and UR10e share the analytic IK solver.

.. toctree::
   :maxdepth: 1
   :hidden:

   ur_robot
