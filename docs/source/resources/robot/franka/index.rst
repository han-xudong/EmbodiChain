Franka
======

.. list-table::
   :class: robot-catalog
   :header-rows: 1
   :widths: 30 32 38

   * - Model
     - Catalog ID
     - Configuration class
   * - :doc:`FR3 and Panda <cfg>`
     - ``Franka``
     - ``FrankaCfg``
   * - :doc:`FR3 (legacy selector) <panda>`
     - ``FrankaPanda``
     - ``FrankaPandaCfg``
   * - :doc:`Panda Hand <hand>`
     - ``FrankaPandaHand``
     - ``FrankaPandaHandCfg``

Use ``Franka`` for bare FR3 and Panda arms. The compatibility preset
``FrankaPanda`` selects a bare FR3. The ``franka_panda`` embodiment
mounts the native Panda Hand explicitly.

.. toctree::
   :maxdepth: 1
   :hidden:

   cfg
   panda
   hand
