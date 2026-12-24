# The OSINT Vault Content

This repository holds Python utilities, older prototypes, and documentation snapshots. It is not the source repository for the hosted browser tools.

## Python files

- `core_crawler.py` checks a small set of hard-coded username profile URLs. It does not have a 600-platform catalog.
- `omerta.py` is an older prototype. Its email, phone, and domain handlers are placeholders, and its pivot function returns no relationships. The current engine is in the [OMERTA repository](https://github.com/theosintvault/OMERTA).
- `osint-grid.py` is an older OSINT Grid helper. The current catalog and CLI are in the [OSINT Grid repository](https://github.com/theosintvault/osint-grid).
- `investigation-notebook.py`, `report-composer.py`, and `google-dork-generator.py` are older Python utilities or prototypes.

## Hosted tools

The files in `docs/` are documentation snapshots for these browser tools:

- [Investigation Notebook](https://theosintvault.io/investigation-notebook)
- [Report Composer](https://theosintvault.io/report-composer)
- [Multi-Search Launcher](https://theosintvault.io/multi-search-launcher)
- [Google Dork Generator](https://theosintvault.io/google-dork-generator)
- [OSINT Bookmarklet Library](https://theosintvault.io/osint-bookmarklet-library)

The similarly named Python files here are not the frontend code for those sites. Check each tool's dedicated repository for its current Python or JavaScript code.
