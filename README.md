# The OSINT Vault Content Repository

This repository contains Python utilities and reference material used by The OSINT Vault. It is a source and documentation repository, not the hosted application itself.

## Python tools

### OMERTA prototype

`omerta.py` is an early Python prototype. It checks usernames against a small set of hard-coded profile URL templates. Its email, phone, and domain handlers are placeholders, and its pivot-chain method does not yet generate relationships.

It does not implement the advertised 698-platform, 30-source, or 80+ endpoint coverage. Do not use those figures as descriptions of this code.

The hosted product is available at [theosintvault.io/omerta](https://theosintvault.io/omerta).

### OSINT Grid

The OSINT Grid web directory is available at [theosintvault.io/osint-grid](https://theosintvault.io/osint-grid). Its public catalog is maintained in the OSINT Grid application repository. This repository's Python file, if present, is not the hosted directory.

### Core Crawler

The crawler source is in `core_crawler.py`. Its supported platforms and behavior are determined by the code and configuration in this repository. No platform-count claim is made here.

## Web tools

The OSINT Vault's web tools are accessed through [theosintvault.io](https://theosintvault.io). Their live interfaces and current functionality are documented on the site:

- [Investigation Notebook](https://theosintvault.io/investigation-notebook)
- [Report Composer](https://theosintvault.io/report-composer)
- [Multi-Search Launcher](https://theosintvault.io/multi-search-launcher)
- [Google Dork Generator](https://theosintvault.io/google-dork-generator)
- [OSINT Bookmarklet Library](https://theosintvault.io/bookmarklets)
- [TELLTALE](https://theosintvault.io/telltale)
- [CLOCKEDF12](https://theosintvault.io/clockedf12)

## Running the Python tools

Clone the repository, install the dependencies listed in `pyproject.toml`, and check the individual script's help output before running it. The presence of a script or a URL template does not mean that a live provider integration is implemented.

## Verification

Check each tool against its source code and live behavior. Do not treat a listed source, URL template, or planned integration as a verified working lookup.

## Maintenance

Maintained by The OSINT Vault.

[Project website](https://theosintvault.io)
