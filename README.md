# The OSINT Vault Content Repository

This repository contains Python utilities, legacy prototypes, and documentation snapshots used by The OSINT Vault. It is not the source repository for the hosted browser applications.

## Python code

### OMERTA

The current OMERTA implementation is maintained in the dedicated [OMERTA repository](https://github.com/theosintvault/OMERTA). It provides passive checks for username profile URLs, domain and IP metadata, email syntax and domain data, and phone-number format validation.

The older `omerta.py` file here is an unfinished prototype. Its email, phone, and domain handlers are placeholders, and its pivot method returns no relationships. Do not use it as the current engine.

Live tool: https://theosintvault.io/omerta

### OSINT Grid

The current catalog and Python search utility are maintained in [the OSINT Grid repository](https://github.com/theosintvault/osint-grid). Its committed catalog contains 3,694 entries, counted from the federal and state arrays.

The `osint-grid.py` file here is an older prototype, not the current catalog or CLI.

Live directory: https://theosintvault.io/osint-grid

### Core Crawler

`core_crawler.py` is a Python prototype that checks a limited set of hard-coded username profile URL templates. It does not contain a 600+ platform catalog or a supported CLI.

## Hosted browser tools

The documentation snapshots in `docs/` describe live applications whose production frontend source is maintained outside this repository:

- [Investigation Notebook](https://theosintvault.io/investigation-notebook)
- [Report Composer](https://theosintvault.io/report-composer)
- [Multi-Search Launcher](https://theosintvault.io/multi-search-launcher)
- [Google Dork Generator](https://theosintvault.io/google-dork-generator)
- [OSINT Bookmarklet Library](https://theosintvault.io/osint-bookmarklet-library)

The similarly named Python files here are separate prototypes or utilities. They are not the frontend source for those hosted applications.

## Repository contents

- `core_crawler.py`: asynchronous username URL checks.
- `omerta.py`: legacy OMERTA prototype.
- `osint-grid.py`: legacy OSINT Grid prototype.
- `investigation-notebook.py`: older Python text-processing prototype.
- `report-composer.py`: older Python report-model prototype.
- `google-dork-generator.py`: older Python query-generation utility.
- `docs/`: documentation snapshots for hosted tools and local prototypes.
- `index.md`: repository index.
- `pyproject.toml`: Python project metadata.

Review each source file before running it. Some prototypes do not expose a command-line interface.
