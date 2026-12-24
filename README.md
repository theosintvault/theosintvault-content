# The OSINT Vault Content Repository

This repository contains Python utilities and reference material used by The OSINT Vault. It is a source and documentation repository, not the hosted application itself.

## Python tools

### OMERTA

The current OMERTA implementation is maintained in the dedicated [OMERTA repository](https://github.com/theosintvault/OMERTA). It provides a passive investigation engine for username profile checks, domain and IP metadata, email syntax and domain checks, and phone-number format validation.

The implementation reports observed results and does not claim identity verification or the previously advertised 698-platform, 30-source, or 80+ endpoint coverage. The earlier `omerta.py` file in this repository is a prototype and is not the current implementation.

The hosted product is available at [theosintvault.io/omerta](https://theosintvault.io/omerta).

### OSINT Grid

The OSINT Grid web directory is available at [theosintvault.io/osint-grid](https://theosintvault.io/osint-grid). Its public catalog is maintained in the OSINT Grid application repository. This repository's Python file, if present, is not the hosted directory.

### Core Crawler

The crawler source is in `core_crawler.py`. Its supported platforms and behavior are determined by the code and configuration in this repository. No platform-count claim is made here.

## Web tools

The OSINT Vault's web tools are accessed through [theosintvault.io](https://theosintvault.io). Their live interfaces and current functionality are documented on the site:

- Investigation Notebook
- Report Composer
- Multi-Search Launcher
- Google Dork Generator
- OSINT Bookmarklet Library
- TELLTALE
- CLOCKEDF12

Use the navigation on [the project website](https://theosintvault.io) to open each tool.

## Running the Python tools

Clone the repository, install the dependencies listed in `pyproject.toml`, and check the individual script's help output before running it. The presence of a script or a URL template does not mean that a live provider integration is implemented.

## Verification

Check each tool against its source code and live behavior. Do not treat a listed source, URL template, or planned integration as a verified working lookup.

## Maintenance

Maintained by The OSINT Vault.

[Project website](https://theosintvault.io)
