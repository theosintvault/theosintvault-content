# Google Dork Generator

> Note: This file describes the hosted Google Dork Generator. Its production frontend source is maintained outside this repository. The live tool runs at https://theosintvault.io/google-dork-generator.

The Google Dork Generator builds Google search queries from a target, operators, file types, and optional terms. It runs in the browser and opens searches only when you choose to run them.

## What it does

- Builds queries with operators such as `site:`, `filetype:`, `intitle:`, `inurl:`, and `intext:`.
- Provides investigation presets and a library of example queries.
- Builds query variations for batch searches.
- Saves query history in browser `localStorage`. Clear it in the tool or through browser storage settings.

## Use

1. Enter a domain, keyword, or identifier.
2. Choose an operator, file type, or preset.
3. Review the generated query.
4. Copy it or open the search in Google.

## Network behavior

Query construction runs in the browser. When you select Run or Batch Run, the browser opens Google search URLs. Google receives the queries you submit and may log them under its own policies.

## Live tool

https://theosintvault.io/google-dork-generator
