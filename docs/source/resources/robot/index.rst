.. _manufacturers:

Robots
======

Choose a model by body type or find its manufacturer in the sidebar.
Use the **catalog ID** exactly as shown to preview a preset. The first
preview downloads the model if needed.

.. code-block:: bash

   embodichain list-robot
   embodichain preview-robot --robot ABBIRB1200 --viser

**Control DOF** counts independent joints in the default control groups.
Mimic followers are excluded. See :doc:`/guides/robot_catalog` for variants
and :ref:`cli-list-robots` for the command reference.

Humanoids
---------

Bipedal humanoids
~~~~~~~~~~~~~~~~~

.. list-table::
   :class: robot-catalog
   :header-rows: 1
   :widths: 24 30 31 15

   * - Vendor or project
     - Model
     - Catalog ID
     - Control DOF
   * - :doc:`DexForce <dexforce/index>`
     - :doc:`H1 <dexforce/h1>`
     - ``DexforceH1``
     - 31
   * - :doc:`RoboParty <roboparty/index>`
     - :doc:`Roboto Origin <roboparty/rpo>`
     - ``RoboPartyRPO``
     - 23
   * - :doc:`RoboParty <roboparty/index>`
     - :doc:`RP1 <roboparty/rp1>`
     - ``RoboPartyRP1``
     - 28
   * - :doc:`Unitree <unitree/index>`
     - :doc:`G1 <unitree/g1>`
     - ``UnitreeG1``
     - 29
   * - :doc:`Unitree <unitree/index>`
     - :doc:`H1 <unitree/h1>`
     - ``UnitreeH1``
     - 19
   * - :doc:`Unitree <unitree/index>`
     - :doc:`H1-2 <unitree/h1_2>`
     - ``UnitreeH1_2``
     - 27
   * - :doc:`X-Humanoid <x_humanoid/index>`
     - :doc:`Tiangong 3.0 V3 <x_humanoid/tiangong3>`
     - ``XHumanoidTiangong3``
     - 31

Wheeled humanoids
~~~~~~~~~~~~~~~~~

The body type describes the hardware. Some presets fix the chassis for
manipulation. Check each model page for the supported control groups.

.. list-table::
   :class: robot-catalog
   :header-rows: 1
   :widths: 24 30 31 15

   * - Vendor or project
     - Model
     - Catalog ID
     - Control DOF
   * - :doc:`AgiBot <agibot/index>`
     - :doc:`G1 <agibot/g1>`
     - ``AgibotG1``
     - 20
   * - :doc:`AgiBot <agibot/index>`
     - :doc:`G2 <agibot/g2>`
     - ``AgibotG2``
     - 32
   * - :doc:`DexForce <dexforce/index>`
     - :doc:`W1 <dexforce/w1>`
     - ``DexforceW1``
     - 32
   * - :doc:`Rainbow Robotics <rainbow_robotics/index>`
     - :doc:`RB-Y1 <rainbow_robotics/y1>`
     - ``RainbowY1``
     - 26
   * - :doc:`X-Humanoid <x_humanoid/index>`
     - :doc:`Tianyi 2.0 Pro <x_humanoid/tianyi2_pro>`
     - ``XHumanoidTianyi2Pro``
     - 21

Manipulators
------------

Single arms
~~~~~~~~~~~

Use ``Franka`` for new FR3 and Panda deployments. ``FrankaPanda`` selects
a bare FR3 for compatibility. The UR family also accepts ``ur3``, ``ur3e``,
``ur5``, ``ur5e``, ``ur10`` and ``ur10e`` directly.

.. list-table::
   :class: robot-catalog
   :header-rows: 1
   :widths: 24 30 31 15

   * - Vendor or project
     - Model
     - Catalog ID
     - Control DOF
   * - :doc:`ABB <abb/index>`
     - :doc:`IRB 1200-5/0.9 <abb/irb>`
     - ``ABBIRB1200``
     - 6
   * - :doc:`ABB <abb/index>`
     - :doc:`IRB 2600-12/1.65 <abb/irb>`
     - ``ABBIRB2600``
     - 6
   * - :doc:`Agile Robots <agile_robots/index>`
     - :doc:`Diana 7 <agile_robots/diana7>`
     - ``Diana7``
     - 7
   * - :doc:`AgileX <agilex/index>`
     - :doc:`Nero <agilex/nero>`
     - ``AgilexNero``
     - 7
   * - :doc:`AgileX <agilex/index>`
     - :doc:`PiPER-X <agilex/piper_x>`
     - ``AgilexPiperX``
     - 6
   * - :doc:`ARX <arx/index>`
     - :doc:`ARX5 X5A <arx/arx5>`
     - ``ARX5``
     - 8
   * - :doc:`AUBO <aubo/index>`
     - :doc:`i5 <aubo/i5>`
     - ``AuboI5``
     - 6
   * - :doc:`FANUC <fanuc/index>`
     - :doc:`M-20iA <fanuc/arms>`
     - ``FanucM20iA``
     - 6
   * - :doc:`FANUC <fanuc/index>`
     - :doc:`R-2000iC/165F <fanuc/arms>`
     - ``FanucR2000iC``
     - 6
   * - :doc:`Flexiv <flexiv/index>`
     - :doc:`Rizon 4S <flexiv/rizon4s>`
     - ``FlexivRizon4S``
     - 7
   * - :doc:`Franka <franka/index>`
     - :doc:`FR3 and Panda <franka/cfg>`
     - ``Franka``
     - 7
   * - :doc:`Franka <franka/index>`
     - :doc:`FR3 (legacy selector) <franka/panda>`
     - ``FrankaPanda``
     - 7
   * - :doc:`Han's Robot <hans_robot/index>`
     - :doc:`Elfin E05 <hans_robot/elfin>`
     - ``HansE05``
     - 6
   * - :doc:`Han's Robot <hans_robot/index>`
     - :doc:`Elfin E10 <hans_robot/elfin>`
     - ``HansE10``
     - 6
   * - :doc:`KUKA <kuka/index>`
     - :doc:`KR 6 R700 sixx <kuka/kr6>`
     - ``KukaKR6R700``
     - 6
   * - :doc:`KUKA <kuka/index>`
     - :doc:`KR 6 R900 sixx <kuka/kr6>`
     - ``KukaKR6R900``
     - 6
   * - :doc:`ROKAE <rokae/index>`
     - :doc:`SR3 <rokae/sr>`
     - ``RokaeSR3``
     - 6
   * - :doc:`ROKAE <rokae/index>`
     - :doc:`SR5 <rokae/sr>`
     - ``RokaeSR5``
     - 6
   * - :doc:`The Robot Studio <the_robot_studio/index>`
     - :doc:`SO101 Follower <the_robot_studio/so101>`
     - ``SO101Follower``
     - 6
   * - :doc:`Universal Robots <universal_robots/index>`
     - :doc:`UR3, UR5, UR10 and e variants <universal_robots/ur_robot>`
     - ``URRobot``
     - 6
   * - :doc:`Yaskawa Motoman <yaskawa_motoman/index>`
     - :doc:`GP7 <yaskawa_motoman/gp>`
     - ``MotomanGP7``
     - 6
   * - :doc:`Yaskawa Motoman <yaskawa_motoman/index>`
     - :doc:`GP12 <yaskawa_motoman/gp>`
     - ``MotomanGP12``
     - 6

.. _community-projects:

.. _robot-composition:

Dual-arm platforms
~~~~~~~~~~~~~~~~~~

These presets include both arms. To build a pair from a compatible
single arm, use :doc:`DualArmRobot <dual_arm>`.

.. list-table::
   :class: robot-catalog
   :header-rows: 1
   :widths: 24 30 31 15

   * - Vendor or project
     - Model
     - Catalog ID
     - Control DOF
   * - :doc:`AgileX <agilex/index>`
     - :doc:`CobotMagic <agilex/cobotmagic>`
     - ``CobotMagic``
     - 14
   * - :doc:`AlohaMini <alohamini/index>`
     - :doc:`Aloha Mini 2 Pro <alohamini/aloha_mini>`
     - ``AlohaMini``
     - 15
   * - :doc:`I2RT Robotics <i2rt/index>`
     - :doc:`YAM <i2rt/yam>`
     - ``YamI2rt``
     - 16
   * - :doc:`Tianji <tianji/index>`
     - :doc:`Marvin <tianji/marvin>`
     - ``TianjiMarvin``
     - 16

.. _locomotion-defaults:

Mobile robots
-------------

See :doc:`locomotion` for shared standing poses and drive settings.
Ridgeback has a movable root and fixed wheel geometry.

.. list-table::
   :class: robot-catalog
   :header-rows: 1
   :widths: 24 30 31 15

   * - Vendor or project
     - Model
     - Catalog ID
     - Control DOF
   * - :doc:`ANYbotics <anybotics/index>`
     - :doc:`ANYmal C <anybotics/anymal_c>`
     - ``ANYmalC``
     - 12
   * - :doc:`Clearpath Robotics <clearpath/index>`
     - :doc:`Ridgeback <clearpath/ridgeback>`
     - ``RidgeBack``
     - 0
   * - :doc:`Pollen Robotics <pollen_robotics/index>`
     - :doc:`MicroDuck <pollen_robotics/microduck>`
     - ``MicroDuck``
     - 14
   * - :doc:`Unitree <unitree/index>`
     - :doc:`Go1 <unitree/go1>`
     - ``UnitreeGo1``
     - 12
   * - :doc:`Unitree <unitree/index>`
     - :doc:`Go2 <unitree/go2>`
     - ``UnitreeGo2``
     - 12

.. _end-effector-assets:

End effectors
-------------

Dexterous hands
~~~~~~~~~~~~~~~

Select a side with ``--variant left`` or ``--variant right`` where available.
The LEAP and Shadow presets load only the hand articulation from the
:doc:`pen and cube tasks </resources/task/manipulation/dexterous>`.

.. list-table::
   :class: robot-catalog
   :header-rows: 1
   :widths: 24 30 31 15

   * - Vendor or project
     - Model
     - Catalog ID
     - Control DOF
   * - :doc:`BrainCo <brainco/index>`
     - :doc:`Revo 1 <brainco/revo1>`
     - ``BrainCoRevo1``
     - 6
   * - :doc:`INSPIRE ROBOTS <inspire/index>`
     - :doc:`INSPIRE Hand <inspire/hand>`
     - ``InspireHand``
     - 12
   * - :doc:`LEAP Hand <leap_hand/index>`
     - :doc:`LEAP Hand <leap_hand/hand>`
     - ``LeapHand``
     - 16
   * - :doc:`RoboParty <roboparty/index>`
     - :doc:`RP Hand <roboparty/rp_hand>`
     - ``RoboPartyRPHand``
     - 6
   * - :doc:`Shadow Robot <shadow_robot/index>`
     - :doc:`Dexterous Hand <shadow_robot/hand>`
     - ``ShadowHand``
     - 24
   * - :doc:`Sharpa Robotics <sharpa/index>`
     - :doc:`Wave 01 <sharpa/wave>`
     - ``SharpaWave``
     - 22
   * - :doc:`Wuji Technology <wuji/index>`
     - :doc:`Wuji Hand <wuji/hand>`
     - ``WujiHand``
     - 20

Parallel-jaw grippers
~~~~~~~~~~~~~~~~~~~~~

Use :doc:`parallel_jaw_grippers` to check which presets have calibrated
contact geometry. The Marvin gripper requires ``--variant left`` or
``--variant right``. See :doc:`end_effectors` for archive IDs, source
models and migration notes.

.. list-table::
   :class: robot-catalog
   :header-rows: 1
   :widths: 24 30 31 15

   * - Vendor or project
     - Model
     - Catalog ID
     - Control DOF
   * - :doc:`AgileX <agilex/index>`
     - :doc:`AGX Gripper <agilex/piper_x>`
     - ``AgxGripper``
     - 1
   * - :doc:`AgileX <agilex/index>`
     - :doc:`CobotMagic V70 <agilex/cobotmagic_gripper>`
     - ``CobotMagicV70``
     - 1
   * - :doc:`AgileX <agilex/index>`
     - :doc:`CobotMagic V100 <agilex/cobotmagic_gripper>`
     - ``CobotMagicV100Gripper``
     - 1
   * - :doc:`AgileX <agilex/index>`
     - :doc:`Pika Gripper <agilex/pika>`
     - ``PikaGripper``
     - 1
   * - :doc:`ChangingTek <changingtek/index>`
     - :doc:`CTM2F110 <changingtek/ctm2f110>`
     - ``ZH_CTM2F110``
     - 2
   * - :doc:`DH-Robotics <dh_robotics/index>`
     - :doc:`AG95 <dh_robotics/ag95>`
     - ``DH_AG95``
     - 1
   * - :doc:`DH-Robotics <dh_robotics/index>`
     - :doc:`PGC-140-50 <dh_robotics/pgc_140_50>`
     - ``DH_PGC_140_50``
     - 1
   * - :doc:`DH-Robotics <dh_robotics/index>`
     - :doc:`PGC-140-50-M <dh_robotics/pgc_140_50>`
     - ``DH_PGC_140_50_M``
     - 1
   * - :doc:`DH-Robotics <dh_robotics/index>`
     - :doc:`PGI-140-80 <dh_robotics/pgi_140_80>`
     - ``DHPGI14080``
     - 1
   * - :doc:`Franka <franka/index>`
     - :doc:`Panda Hand <franka/hand>`
     - ``FrankaPandaHand``
     - 1
   * - :doc:`Robotiq <robotiq/index>`
     - :doc:`ARG2F-85 <robotiq/arg2f85>`
     - ``RobotiqArg2F85``
     - 1
   * - :doc:`Robotiq <robotiq/index>`
     - :doc:`ARG2F-140 <robotiq/arg2f140>`
     - ``RobotiqArg2F140``
     - 1
   * - :doc:`Tianji <tianji/index>`
     - :doc:`Marvin gripper <tianji/marvin_gripper>`
     - ``TianjiMarvinGripper``
     - 1
   * - :doc:`WHEELTEC <wheeltec/index>`
     - :doc:`FA2F <wheeltec/fa2f>`
     - ``WheelTecFA2F``
     - 1

Configuration guides
--------------------

* :doc:`dual_arm` covers compatible base robots and mounting layouts.
* :doc:`locomotion` covers floating-base control and task settings.
* :doc:`parallel_jaw_grippers` covers commands, mounting and TCP calibration.
* :doc:`end_effectors` maps downloadable assets to their owning packages.
* :doc:`/guides/add_robot` explains how to register a new preset.

.. toctree::
   :maxdepth: 1
   :hidden:

   dual_arm
   locomotion
   parallel_jaw_grippers
   end_effectors

.. toctree::
   :maxdepth: 2
   :caption: Manufacturers and projects
   :hidden:

   abb/index
   agibot/index
   agile_robots/index
   agilex/index
   alohamini/index
   anybotics/index
   arx/index
   aubo/index
   brainco/index
   changingtek/index
   clearpath/index
   dexforce/index
   dh_robotics/index
   fanuc/index
   flexiv/index
   franka/index
   hans_robot/index
   i2rt/index
   inspire/index
   kuka/index
   leap_hand/index
   pollen_robotics/index
   rainbow_robotics/index
   roboparty/index
   robotiq/index
   rokae/index
   shadow_robot/index
   sharpa/index
   the_robot_studio/index
   tianji/index
   unitree/index
   universal_robots/index
   wheeltec/index
   wuji/index
   x_humanoid/index
   yaskawa_motoman/index
