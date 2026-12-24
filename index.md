# The OSINT Vault Content

This repository contains older Python utilities, prototypes, and documentation snapshots. It does not contain the frontend source for the hosted browser tools.

## Python files

- `core_crawler.py` checks a small set of hard-coded username profile URLs. It does not contain a 600-platform catalog.
- `omerta.py` is an old prototype. Its email, phone, and domain handlers are placeholders, and its pivot function returns no relationships. The current engine is in https://github.com/theosintvault/OMERTA.
- `osint-grid.py` is an older helper. The current catalog and CLI are in https://github.com/theosintvault/osint-grid.
- `investigation-notebook.py`, `report-composer.py`, and `google-dork-generator.py` are older Python utilities or prototypes.

## Hosted tools

The files in `docs/` describe browser tools hosted at:

- https://theosintvault.io/investigation-notebook
- https://theosintvault.io/report-composer
- https://theosintvault.io/multi-search-launcher
- https://theosintvault.io/google-dork-generator
- https://theosintvault.io/osint-bookmarklet-library

The similarly named Python files in this repository are not the code for those browser applications. Use each tool's dedicated repository for current source and tests.
