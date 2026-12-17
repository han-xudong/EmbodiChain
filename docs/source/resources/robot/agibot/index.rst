AgiBot
======

Official AgiBot robot configurations live in the
``embodichain.extensions.robots.agibot`` manufacturer namespace.

.. list-table::
   :class: robot-catalog
   :header-rows: 1
   :widths: 30 32 38

   * - Model
     - Catalog ID
     - Configuration class
   * - :doc:`G1 <g1>`
     - ``AgibotG1``
     - ``AgibotG1Cfg``
   * - :doc:`G2 <g2>`
     - ``AgibotG2``
     - ``AgibotG2Cfg``

G1 has two seven-axis arms and closed-chain grippers. G2 adds explicit chassis
joint control and uses CRS arms and OmniPicker grippers.

.. toctree::
   :maxdepth: 1
   :hidden:

   g1
   g2
