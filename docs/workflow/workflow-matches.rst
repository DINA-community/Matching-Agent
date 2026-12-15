.. _confirmed-matches:

Matches
=======

The table workflow is similar to :ref:`potential matches<potential-matches>`


.. figure:: images_workflow/csaf-match-page.png
   :width: 600px
   :align: center
   :name: fig:csafmatch-match-page
   :alt: CSAF-Matches for a specific CSAF document

   CSAF-Matches for a specific CSAF document

.. todo::

   - Asset and Type in Table should be used as filter order also
   - For Acceptance status the drop down list should be modified only listing "False Positive" and "Reset"
   - The inline Reopen option also use this name instead of "renew"
   - what/how is quick search doing?
   - Fast option "x" is "False Positive" (see :ref:`naming-convention`) not "Delete" 
   - bulk option 
      - Set Accept status according to :ref:`naming-convention` with "False Positive" and "Reset"
      - Set Remidation status
   - Remove tracking id
   - Remove vulnerability CVE numbers
      
The issue with outdated matches are desribed in :ref:`lifecycle-matches`. 


.. _csafmatch-object:

CSAF-Match Object
------------------

.. figure:: images_workflow/csaf-match-object.png
   :width: 600px
   :align: center
   :name: fig:csafmatch-object
   :alt: CSAF-Match object view

   Information about a specific CSAF-Match object

Here, the information about the match should be displayed. The information about the vulnerabilities are distracting and should be removed.

.. warning::

   This view should be replaced by match comparsion view.

.. _match-comparison:

Match comparison
-----------------

.. figure:: images_workflow/match-comparison.png
   :width: 600px
   :align: center
   :name: fig:match-comparison
   :alt: Match comparison view

   Detail information about matching reasion

.. todo::
   - :ref:`fig:csafmatch-object` and :ref:`fig:match-comparison` have to be combined into one view by add missing information about the match to the comparison view. The information about the vulnerabilities are distracting and should be removed.
   This is the option to set the acceptance Status.
   - For NetBox Asset Data and CSAf Product Data: Show only given values
   - In Field Comparison: 
      - Show only transfer options if CSAF Product data is not empty for the given field.
      - version range in CSAF documents should not a legitimate transfer option
      - lists of any kind in CSAF documents should not be a legitimate transfer option
   
.. todo::
   - Future Feature matching description like https://certcc.github.io/SSVC/ssvc-calc/
