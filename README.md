# Matching-Agent

Matching-Agent is a framework for matching assets against security advisories published in the Common Security Advisory Framework (CSAF) format.

The repository provides shared infrastructure for synchronizer daemons that fetch, transform, and store data in a PostgreSQL database. It includes two synchronizer implementations:

- **Asset Synchronizer (`assetsync`):** Fetches, processes, and stores asset data.
- **CSAF Synchronizer (`csafsync`):** Fetches, processes, and stores CSAF security advisories.

The matching daemon (`matcher`) uses the synchronized data to identify assets potentially affected by vulnerabilities described in CSAF advisories.

A REST API for retrieving matching results and a webhook notification system for reporting new matches are under development.

## Development Roadmap

| Feature | Milestone | Description |
| --- | --- | --- |
| Matching Algorithm | `algorithm` | Develop a reliable matching algorithm that assigns meaningful confidence scores to matches. |
| REST API | `backlog` | Finalize the API specification and extend the existing implementation. |
| Webhook Notifications | `backlog` | Implement webhook notifications for newly identified matches. |
| Vulnerability Handling | `workflow` | Improve the correctness, consistency, and usability of the vulnerability management workflow. |
| Production Deployment | `production` | Prepare and deploy Matching-Agent in a production environment. |

## Project Structure

- `src/dina/synchronizer/`: Shared infrastructure for synchronizer daemons.
- `src/dina/assetsync/`: Asset Synchronizer implementation.
- `src/dina/csafsync/`: CSAF Synchronizer implementation.
- `src/dina/matcher/`: CSAF-to-asset matching implementation.
- `plugins/`: Plugin implementations for extending the functionality of Matching-Agent.

For further information about the shared synchronizer infrastructure, see the Synchronizer Infrastructure section of the documentation.

## Documentation

The project documentation is available [online](https://dina-community.github.io/Matching-Agent/).

Alternatively, build the documentation locally:

```bash
make docs
```

Open `docs/_build/html/index.html` in your browser to view the generated documentation.

## Getting Started

The [Getting Started Guide](https://dina-community.github.io/Matching-Agent/getting-started.html) describes how to set up a development environment on Ubuntu.

When using other Linux distributions or operating systems, the installation and configuration instructions may need to be adapted accordingly.

## Contributing

Contributions to Matching-Agent are welcome.

Before contributing, please read the [Contributing Guide](CONTRIBUTING.md) for information about the contribution process and development guidelines.