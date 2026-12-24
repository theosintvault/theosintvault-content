# Core Crawler

> Note: This repository contains a Python prototype for Core Crawler. It does not contain the production frontend for any hosted OSINT Vault tool.

Core Crawler is a Python class that checks a configured set of username profile URL patterns using asynchronous HTTP requests. The current file contains a limited hard-coded list. Older claims of 600+ platforms and command-line sweep commands are not supported by the code.

## Source

- `core_crawler.py`: asynchronous profile URL checks and result collection.
- `docs/core-crawler.md`: this description.

## Current limits

- The platform list is a hard-coded set of URL templates.
- The source does not implement a 600+ platform catalog.
- The documented `sweep`, `sweep-category`, `list-categories`, and `platform-count` commands are not implemented.
- The current source does not provide the documented JSON export workflow.
- A successful HTTP response is a profile URL lead, not identity verification.

Read the source before running it. Do not use the older usage examples as supported CLI instructions.
