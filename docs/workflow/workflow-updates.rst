.. _lifecycle-matches:

Lifecylce
=========

Cases

- Update of CSAF document
- Update Asset
- Outdated matches (Asset changes by remediation measures)
- Outdated run results


Outdated matches
----------------

- If all vulnerabilities of an asset are completed, the match get the status "solved"
- If by processing the vulnerabilities the matching reason might get outdated
  - check in comparison if the asset has changed since the matching time by using the changelog information
  - put an icon to this attribute value and the link to the changelog

