# The OSINT Vault Content Repository

This repository contains Python utilities and documentation snapshots used by The OSINT Vault. It is not the source repository for the hosted browser applications.

## Python code in this repository

### Core Crawler

A Python prototype that checks configured username profile URL patterns with asynchronous HTTP requests. The current source defines a limited set of URL templates. It does not contain a verified 600-platform catalog or the CLI commands described in older documentation.

Source: `core_crawler.py`

### Legacy OMERTA prototype

`omerta.py` is an older prototype. Its username checks use a small hard-coded set of URL templates. Email, phone, and domain handlers are placeholders, and its pivot-chain method returns an empty result. It is not the current OMERTA engine.

Current implementation: https://github.com/theosintvault/OMERTA

Live tool: https://theosintvault.io/omerta

### OSINT Grid helper

The current catalog and Python search utility are maintained in the dedicated repository:

https://github.com/theosintvault/osint-grid

The committed catalog contains 3,694 entries, counted from the federal and state arrays.

## Hosted browser tools

The following documentation files describe live applications whose production frontend source is maintained outside this repository:

- Investigation Notebook: https://theosintvault.io/investigation-notebook
- Report Composer: https://theosintvault.io/report-composer
- Multi-Search Launcher: available through the website tool directory at https://theosintvault.io
- Google Dork Generator: https://theosintvault.io/google-dork-generator
- OSINT Bookmarklet Library: https://theosintvault.io/osint-bookmarklet-library

The Python files with similar names in this repository are separate prototypes or utilities. They are not the source code for those hosted applications.

## Repository contents

- `core_crawler.py`: asynchronous username URL checks.
- `omerta.py`: legacy OMERTA prototype, not the current engine.
- `investigation-notebook.py`: older Python text-processing prototype.
- `report-composer.py`: older Python report-model prototype.
- `google-dork-generator.py`: older Python query-generation utility.
- `docs/`: documentation snapshots for the hosted tools and local prototypes.
- `index.md`: this repository index.

Check the dedicated repositories for current source code, tests, and release instructions.
