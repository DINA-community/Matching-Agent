.. _potential-matches:

Potential Matches
=================

.. _csafmatch-overview:

CSAF-Match Object
------------------

.. figure:: images_workflow/overview-match-pot.png
   :width: 600px
   :align: center
   :name: fig:overview-match-pot
   :alt: Overview of potential matches

   Overview of potential matches

directly under the tabs (Results, Filters), the user can decide if "False Positive" matches should be displayed.



..todo::
   - Asset in Table should be used as filter order also
   - Remove Tracking-ID from default view
   - Remove Product ID from default view
   - Remove CVE number from default view
   - Add Full Product Name to default view for first assement of the potential match
   - For each given Acceptance status the drop down list should be modified:
     - New:  False Positive and Confirmed
     - False Positive: Reset, Confirmed
   - The acceptance status and actions have to be consitent with :ref:`naming-convention`
   - what/how is quick search doing?
   
..todo:: 
   - add action description and status meaning when the view is adjusted by include  :ref:`naming-convention`

The user should be able to select all potential matches to a corresponding single full product name. This could be done
by aplly a filter with this name when clicking on the name in the table. Then, the checkbox on top of the first column of the table can be used
to select all potential matches to this full product name. The bulk actions below should be Set Acceptance Status or Delete entries.
The user can select all potential matches to a corresponding full product name and
then click on the "Confirm" button to confirm all selected potential matches.
The user can also select all potential matches to a corresponding full product name and then click on the "False Positive"
button to mark all selected potential matches as false positive.


.. _error-search:

.. warning::

   Server Error when using the search option in the filter search. It is not relevant if other fields are used.
   Here the error for two different request which yielded the above error:

.. code-block:: text

    Unsupported lookup 'name__icontains' for ForeignKey or join on the field not permitted.
    GET http://netbox.localhost/plugins/csaf/csafmatch/?q=Modicon&device_id=5&maxscore=0.4
    GET http://netbox.localhost/plugins/csaf/csafmatch/?q=sf


Editing Matching
----------------


http://netbox.localhost/plugins/csaf/csafmatch/1/edit/?return_url=/plugins/csaf/csafmatch/

.. figure:: images_workflow/match-edit.png
   :width: 600px
   :align: center
   :name: fig:match-edit.png
   :alt: Edit a (potential) match

   Edit a (potential) match

This view/option should be removed entirely.