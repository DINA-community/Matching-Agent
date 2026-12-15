.. _naming-convention:

Common views
============

.. list-table:: Acceptance Status of CSAF-Matches
   :header-rows: 1
   :widths: 40 20

   * - Old
     - New
   * - New, Reopend
     - New
   * - Confirmed
     - Confirmed
   * - False Positive
     - False Positive


.. list-table:: Actions for setting Acceptance Status of CSAF-Matches
   :header-rows: 1
   :widths: 20 40 20

   * - Action - mouse over text
     - (intended) icon
     - Description
   * - Accept
     - Green box with right arrow. 
     - Set Acceptance Status to Confirmed
   * - Reject
     - Organge box with "x"
     - False Positive that can be displayed if user wants to see it.
   * - Delete
     - Red box with trash can
     - Not evaluated and should not shown any longer
   * - Reset
     - Yellow box with left arrow
     - Set Acceptance Status to New
   * - Edit
     - Yellow box with pencil icon
     - Modify the details of the CSAF-Match

Note, that the Delete action ensures that the match is no longer be displayed. 
The False Positive action has to be worked out in the future to be off additional value (see :ref:`false-positive`).

.. todo:: 
   - Remove Edit action in potential matches and matches view