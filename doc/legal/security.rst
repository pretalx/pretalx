.. SPDX-FileCopyrightText: 2026-present Tobias Kunze
.. SPDX-License-Identifier: CC-BY-SA-4.0

.. This is the canonical security policy for pretalx.
.. The following files link here and should be updated together:
.. - .github/SECURITY.md
.. - https://pretalx.com/.well-known/security.txt

Security
========

We publish resolved security issues in the pretalx :doc:`changelog </changelog>`.
If a release contains security fixes, these are prominently shown at the top of the page.

Version support
---------------

We recommend keeping your pretalx installation up to date to ensure you receive security patches.
Security support is provided for the **current stable release** only.
Due to limited development bandwidth, we cannot provide security patches for older releases.
See our :doc:`release-cycle` documentation for more details.

Releases are published on `GitHub <https://github.com/pretalx/pretalx/releases>`_ and `PyPI <https://pypi.org/project/pretalx/>`_,
and pretalx can notify the server administrators via email when a pretalx instance is out of date.

If you require support for previous releases, please contact support@pretalx.com.

Reporting vulnerabilities
-------------------------

If you discover a vulnerability in pretalx, please report it to us so we can address it promptly.
Please report security vulnerabilities to security@pretalx.com.
We will respond in a timely manner and work with you to understand and address the issue.

For encrypted communication, you can reach us at r@rixx.de (`GPG key <https://keys.openpgp.org/search?q=E1F56CE6693F9C45>`_).

In your report, please include:

- A description of the vulnerability
- Steps to reproduce the issue
- Any relevant technical details (versions, configurations, etc.)

If you find and report a vulnerability, please:

- Allow reasonable time for us to address the issue before public disclosure
- Do not access or modify data belonging to others
- Do not degrade the availability of our services

CVEs, attribution and bug bounties
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

With the rise of CVE hunting and AI-driven “security research”, we have settled on the following policy:

**We request a CVE and publish a GitHub advisory for serious vulnerabilities.**

For example, we would publish an advisory with a CVE if a vulnerability includes any of the following:

- Server-side remote code execution, privilege escalation or sandbox escapes
- Unauthenticated access to non-public data, or data from a separate organiser or event
- Cross-site scripting and other exploits leading to a reproducible or plausible account takeover

For issues that are less severe, we usually do not request a CVE.
However, all security issues are published in our :doc:`changelog </changelog>` and clearly marked as such.

As a small open source project, we are unable to offer financial rewards for vulnerability reports.
However, we gratefully acknowledge the reporters of confirmed issues in our blog posts and release notes.
