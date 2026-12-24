# Investigation Notebook

> Note: This file documents the hosted Investigation Notebook. Its production frontend source is maintained outside this repository. The Python file in this repository is a separate prototype and does not implement the hosted browser application.

Live application: https://theosintvault.io/investigation-notebook

The hosted application accepts pasted notes and supported document uploads, extracts structured fields in the browser, and provides export controls. Refer to the live page for current supported formats and privacy behavior.

The separate Python prototype is `investigation-notebook.py`. Its `process_text()` method extracts selected identifiers, date strings, financial markers, and property references from text. Its `process_document()` method currently returns a pending status and does not parse document contents.

Do not use this repository's Python prototype as evidence that the hosted application's features are implemented here.
