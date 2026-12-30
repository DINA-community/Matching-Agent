# Matching-Agent

This repository contains a shared infrastructure for synchronizer daemons that fetch, transform, and store data in a
PostgreSQL database as well as a CSAF-asset matching daemon.
It includes two concrete implementations:

1. **Asset Synchronizer (`assetsync`)**: Fetches and processes asset data.
2. **CSAF Synchronizer (`csafsync`)**: Fetches and processes CSAF (Common Security Advisory Framework) data.

Furthermore, it includes the matcher implementation that uses the data from the synchronizers to match assets.
The matches can be retrieved via a REST API, and alternatively, a hook can be set up to be notified of new matches (WIP).

## Open Feature Matrix

| Feature                | Milestone | Notes                                                                        |
|------------------------|---------- |------------------------------------------------------------------------------|
| Useable Matching       | algorithm | A reliable matching algorithm that properly assigns match probabilities.     |
| REST API               | backlog   | Groundwork has been done. Need to specify API                                |
| Webhook Notifications  | backlog   | Notification system being developed                                          |
| Vulnerability Handling | workflow  | The workflow has to be more intuitive and correct                            |
| Production side        | production| Installation in productive environment                                       |

## Project Structure

- `src/dina/synchronizer/`: Shared infrastructure for synchronizer daemons.
- `src/dina/assetsync/`: Asset Synchronizer implementation.
- `src/dina/csafsync/`: CSAF Synchronizer implementation.
- `src/dina/matcher/`: Main package.
- `plugins/`: Plugin implementations for extending functionality.

For more details about the synchronizer infrastructure, see the Synchronizer Infrastructure in docs.

## Documentation

Read the [documentation](https://dina-community.github.io/Matching-Agent/) online, or build it locally with
`make docs` and open `docs/_build/html/index.html`.

## Getting Started

The [Getting Started guide](https://dina-community.github.io/Matching-Agent/getting-started.html) are intended
for setting up a development environment on Ubuntu.
For other distributions or operating systems, you may need to adjust the instructions accordingly.

## Contributing

If you want to contribute to the project, please read the [Contributing Guide](CONTRIBUTING.md).
