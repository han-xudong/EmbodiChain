RoboParty
=========

RoboParty configurations and asset definitions live in
``embodichain.extensions.robots.roboparty``. The robot catalog lists three
presets covering seven model configurations.

.. list-table::
   :class: robot-catalog
   :header-rows: 1
   :widths: 30 32 38

   * - Model
     - Catalog ID
     - Configuration class
   * - :doc:`Roboto Origin <rpo>`
     - ``RoboPartyRPO``
     - ``RoboPartyRPOCfg``
   * - :doc:`RP1 <rp1>`
     - ``RoboPartyRP1``
     - ``RoboPartyRP1Cfg``
   * - :doc:`RP Hand <rp_hand>`
     - ``RoboPartyRPHand``
     - ``RoboPartyRPHandCfg``

Roboto Origin has 23 controlled joints. RP1 supports ``28dof``, ``24dof``,
``hand`` and ``hand_fixed``. RP Hand supports the ``left`` and ``right``
variants.

.. toctree::
   :maxdepth: 1
   :hidden:

   rpo
   rp1
   rp_hand
