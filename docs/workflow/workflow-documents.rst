.. _csafdocuments:

CSAF Documents
==============

This is the workflow view driven by the CSAF document perspective.


.. figure:: images_workflow/csafdocument-view-0.png
   :width: 600px
   :align: center
   :name: csafdocument-view-0
   :alt: Standard view of CSAF document

   Start Page of menu of CSAF --> Modules --> CSAF Documents

.. todo::
   - docurl not in default view (can be added by configure table tough)
   - total matches should be removed from the table because it is not relevant for the user. The user can filter by potential and confirmed matches anyway.
   - Link displayed numbers of new, confirmed and false positive matches to the corresponding view.


From this view the user can access a specific document by clicking the Title or the ID within NetBox. Although the user can access the document by clicking 
the link symbol to access the CSAF document in ISDuBA.


.. figure:: images_workflow/csafdocument-view-1.png
   :width: 600px
   :align: center
   :name: csafdocument-view-1
   :alt: Standard view of CSAF document

   Standard view of CSAF document

.. todo::
   - remove url link because user uses the api not directly when using the netbox plugin. 
   - add document tracking-ID under the title of the document

In this view, the user can get further information by using the tabs:  

1. ``CSAF Documents``: /plugins/csaf/csafdocument/4/ :ref:`csafdocuments`
2. ``Potential Matches``: /plugins/csaf/csafdocument/4/csafmatchesnew/ :ref:`potential-matches`
3. ``Confirmed Matches``: /plugins/csaf/csafdocument/4/csafmatches/ :ref:`confirmed-matches`
4. ``Vulnerabilities``: /plugins/csaf/csafdocument/4/vulnerabilities/ :ref:`vulnerability`
