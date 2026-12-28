Developer Installation and Getting Started
==========================================

.. include:: _includes/section-toc.rstinc

This guide helps you set up a local development environment for the Matching Agent project and run
its components. It assumes you will use uv for Python dependency management, as used in this repo.

Prerequisites
-------------
- uv 0.9 or newer (https://docs.astral.sh/uv/)
- git
- Docker 28.5 or newer and Docker Compose 2.40 or newer (optional, for local services like
  NetBox/ISDuBA and PostgreSQL)
- Java Runtime Environment (JRE/JDK) required only when building/using the ISDuBA plugin
  (recommended: OpenJDK 17+). Ensure ``java`` is on your ``PATH`` (or set ``JAVA_HOME`` accordingly).

In case of the fully local scripted setup this requirements are installed automatically.

Project Structure
--------------------
This section provides an overview of the project’s directory and package structure to help new users quickly find the right entry points.

- ``assets/``: Configuration files for plugins and the matching logic
- ``dev/``: Docker Compose setup for development purposes comprising a Postgres, ISDUBA, and NetBox instance
- ``docker/``: Docker files to build and run the project in containers for production
- ``docs/``: Project documentation (Sphinx sources)

- ``plugins/``: Extensions implemented as plugins

  - ``asset_source/``: Data source plugins (read external data and map it to the internal data model)

    - ``isduba/``: Import from ISDUBA
    - ``netbox/``: Import from NetBox
    - ``sample/``: Example/demo plugin used as a template

  - ``preprocessing/``: Preprocessing (normalization, text cleanup)

    - ``default/``: Default preprocessing implementation
    - ``identity/``: A preprocessing plugin that does nothing to the data. Used as an example.

- ``src/dina/``: Main package (production code)

  - ``assetsync/``: Entry point and logic for the asset synchronizer
  - ``cachedb/``: Database access and data model (schema, repositories/queries)
  - ``cli/``: CLI for user management (Cache DB) and for controlling the matcher/synchronizer APIs
  - ``common/``: Shared utilities (e.g., logging, configuration, auth helpers)
  - ``csafsync/``: Entry point and logic for the CSAF synchronizer
  - ``matcher/``: Matching run and matching logic

    - ``main.py``: The core components of the matcher
    - ``matching.py``: Implements the matching logic
    - ``calculate_score.py``: Calculates scores and evaluates results

  - ``synchronizer/``: Plugin interfaces for fetching, preprocessing, relationship mapping, and cleanup, as well as reporting newly found matches back to the data source

- ``tests/``: Tests (pytest), fixtures, and test data


.. _quick-start:

Quick start
-----------

Scripted
^^^^^^^^

If you want to get started as quickly as possible, run the install script. It will install requirements,
set up the tutorial data for assets and csaf documents.
Be aware that this give the user root access and therefore should only use in a dedicated environment:

.. code-block:: bash

   bash dev/start-local-env.sh

To configure the environment variables, modify the values as needed in the ``.env.example`` file.

Manually
^^^^^^^^

If you want to get familiar with the project, follow these steps to set up a local development environment:

1) Clone the repository:

.. code-block:: bash

      git clone --recurse-submodules https://github.com/DINA-community/Matching-Agent.git

      cd Matching-Agent

   .. note::
      If you already have an existing clone, fetch newly added submodules (e.g. the
      NetBox plugin sources under ``dev/plugins/``) with:

.. code-block:: bash

         git submodule update --init --recursive

2) Create the Python environment and install dependencies
    - Base package only:

  .. code-block:: bash

      uv sync

  - With all plugin extras in ``plugins/``:

  .. code-block:: bash

      uv sync --all-extras

  - With selected extras (repeat --extra for multiple):

  .. code-block:: bash

      uv sync --extra netbox_fetcher --extra isduba_fetcher --extra preprocessor-identity

  .. note::
      The ISDuBA CSAF source (``isduba_fetcher``) requires a Java runtime at build time. Ensure ``java`` is available on
      your system ``PATH`` (or set ``JAVA_HOME``) before running the above command. Without Java, installation of the
      ISDuBA plugin will fail.

.. _configure_plugins:

3) Configure plugins

   Copy and adapt sample configuration files from ``assets/plugin_configs`` to enable data sources:

   .. note::
      Datasource plugins are expected to fetch valid source data. For CSAF sources, this means the
      fetched CSAF documents must already be valid at the upstream source system.

   .. note::
      The configuration file can be named any way you like, but it must be a TOML file.

   - NetBox fetcher (asset source):

   - Copy: ``assets/plugin_configs/data_source/asset/sample/netbox.toml``
     to a new file in ``assets/plugin_configs/data_source/asset/`` (e.g. ``netbox-local.toml``)
   - Set ``url`` (e.g. http://netbox.localhost/) and ``api_token`` (see token from setup logs)

   - ISDuBA fetcher (CSAF source):

   - Copy: ``assets/plugin_configs/data_source/csaf/sample/isduba.toml``
     to a new file in ``assets/plugin_configs/data_source/csaf/`` (e.g. ``isduba-local.toml``)
   - Set ``url`` (e.g. http://isduba.localhost/), ``username``/``password`` (default user/user), and
     ``keycloak_url`` (e.g. http://keycloak.localhost/)

4) Start local supporting services and set source data

    run docker compose

    .. code-block:: bash

        # Use externally installed NetBox/ISDuBA and only start a local database
        docker compose -f dev/docker-compose-silab.yml up -d

        # Or run a fully local stack (NetBox, ISDuBA, DB)
        docker compose -f dev/docker-compose.yml up -d

    When using the fully local development environment, the URLs and default credentials are as follows:

    - NetBox UI: http://netbox.localhost/ (default: admin/admin)
    - NetBox Keycloak instance: http://keycloak.localhost/
    - ISDuBA UI: http://isduba.localhost/ (default: user/user)
    - The NetBox API token is printed by the ``netbox-setup`` container logs. It can retrieve manually:
      .. code-block:: bash

        docker compose -f dev/docker-compose.yml logs netbox-setup
      
      Set the retrieved value in ``assets/plugin_configs/data_source/asset/netbox-local.toml`` for the
      parameter ``api_token``.

    Before starting the synchronizers, make sure to create some assets and CSAF documents in the NetBox and ISDuBA instances.
    Here, the project includes a small set of sample data for testing and development purposes. You can load it into the local database with:

    .. code-block:: bash

        # Install CSAF documents from ./dev/test-cases/csaf_files
        uv run python3 ./dev/isduba-set-sources.py 
        uv run python3 ./dev/test-cases/load-test-data.py

    Alternatively, some CSAF providers can be automatically configured:

      .. code-block:: bash

        uv run python3 ./dev/isduba-set-sources.py  --configure-sources

      The default providers are small vendor providers to keep the data modest in size.

      The sources are defined in ``dev/configuration/isduba-sources.json``, which is created from the
      template ``dev/configuration/isduba-sources.example.json`` on first run.

5) Set the default password for the matcher API user (admin/admin) in the local environment for API access:

   .. code-block:: bash

      uv run csaf_matcher_cli user create -u admin

   .. note::
      For interactive use, do not pass passwords via ``-p/--password``. The CLI will securely prompt
      for the password. Reserve ``-p`` only for non-interactive environments (e.g., CI) and source
      secrets from a secure provider.

6) Changing submodules (optional)

    The NetBox plugins ``csaf`` and ``d3c`` are included as git submodules at ``dev/plugins/csaf`` and ``dev/plugins/d3c``.
    The directories are bind-mounted into the containers ``netbox`` and ``netbox-worker`` and installed in editable mode.
    After making changes to the backend code of netbox modules, either restart the affected containers:

    .. code-block:: bash

        docker compose -f dev/docker-compose.yml restart netbox netbox-worker

    Or, for faster feedback, you can reload only the NetBox application:

    .. code-block:: bash

        ./dev/netbox-reload-plugins.sh

    However, this only covers the ``netbox`` service itself, not ``netbox-worker``.

    Changes to frontend code (HTML, JS, CSSS) don't need a restart and only a reload in the browser.

NetBox CSAF Plugin configuration
--------------------------------

The NetBox CSAF plugin needs to authenticate with the Matcher API.
Follow the instructions in the
`Netbox CSAF Plugin README <https://github.com/DINA-community/CSAF-Netbox-Plugin>`_.

When using the local setup, the plugin config is located at ``dev/configuration/plugins.py``.

.. _running-services:

Running the services
--------------------
This project provides three long-running components. Each reads its TOML config from ``assets/config.toml`` and
serves a small HTTP API for status and interaction.

- Asset Synchronizer (assetsync)
  - Default API: http://localhost:8992

- CSAF Synchronizer (csafsync)
  - Default API: http://localhost:8991

- Matcher
  - Default API: http://localhost:8998

Run them with uv (using console scripts defined in pyproject):

.. code-block:: bash

   # Asset sync
   uv run assetsync

   # CSAF sync
   uv run csafsync

   # Matcher
   uv run csaf_matcher

Visit the OpenAPI docs at ``http://<host>:<port>/docs`` for each service.

Developer workflow
------------------
- Linting

  .. code-block:: bash

     uv run ruff check

- Static type checks

  .. code-block:: bash

     uv run mypy src

- Pre-commit hooks

  .. code-block:: bash

     uv run pre-commit install
     uv run pre-commit run --all-files

Configuration references
------------------------
The detailed configuration for each component has moved to a dedicated section:

- :ref:`Asset Synchronizer configuration <config-assetsync>`
- :ref:`CSAF Synchronizer configuration <config-csafsync>`
- :ref:`Matcher configuration <config-matcher>`

See that page for example TOML files and parameter descriptions.

Running Tests
-------------

The Matching Agent project contains tests in several locations:

- ``tests/`` — core unit and integration tests
- ``plugins/asset_source/<plugin>/tests/`` — tests for asset-source plugins
- ``plugins/preprocessing/<plugin>/tests/`` — tests for preprocessing plugins

Running all tests
^^^^^^^^^^^^^^^^^

To run the full test suite:

.. code-block:: bash

    uv run pytest -v -s


Running a single test or file
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

You can execute an individual test file by passing its path:

.. code-block:: bash

    uv run pytest -v -s <path-to-test>

Example:

.. code-block:: bash

    uv run pytest -v -s tests/matcher/test_matching.py


Plugin-specific tests
^^^^^^^^^^^^^^^^^^^^^

Plugin tests are included automatically when the corresponding plugin is installed
(e.g. via ``uv sync --extra <plugin>``).
If a plugin is not installed, its tests will be skipped.

Integration tests
^^^^^^^^^^^^^^^^^

ISDuBA
~~~~~~

The integration tests require services to be running in the background and are not executed by default.
They are marked with ``integration``. To run them:

.. code-block:: bash

    ./dev/start-local-env.sh
    uv run python3 ./dev/isduba-set-sources.py
    uv run pytest -m integration

They have these requirements and fail if these are not met:

These tests are included in the CI workflow ``.github/workflows/integration.yml``.

NetBox
~~~~~~

NetBox integration tests (``plugins/asset_source/netbox/tests/``) start their own NetBox with Docker Compose.

Testing with Coverage
^^^^^^^^^^^^^^^^^^^^^

To run tests with coverage reporting using ``pytest-cov``:

.. code-block:: bash

    uv run pytest --cov=dina --cov-report=html --cov-report=term

This generates an HTML coverage report in ``htmlcov/`` and prints a summary to the terminal.

**TL;DR**: Use ``--cov=<package>`` to measure coverage, and ``--cov-report=html`` or ``--cov-report=term`` to generate reports.

For more information:

- pytest documentation: https://docs.pytest.org/
- pytest-cov documentation: https://pytest-cov.readthedocs.io/

Production setup
----------------

For production use, the repository ships a simple production-ready Docker setup that runs the three
services (assetsync, csafsync, matcher) with a shared PostgreSQL database and exposes all APIs over
HTTPS via an NGINX reverse proxy.

For instructions, see the
`production setup guide <https://dina-community.github.io/Matching-Agent/production-setup.html>`_.
For professional deployments, use the SSL/TLS guidance in the production docs (trusted certificates,
reverse proxy hardening, and NGINX example configuration).