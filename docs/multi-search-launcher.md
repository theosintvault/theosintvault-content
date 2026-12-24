# Multi-Search Launcher

> Note: This file describes the hosted Multi-Search Launcher. Its production frontend source is maintained outside this repository. The live tool runs at https://theosintvault.io/multi-search-launcher.

The Multi-Search Launcher builds search URLs for a query and opens the selected services in browser tabs. It does not scrape those services or collect their result pages into one combined results view.

## What it does

- Accepts usernames, email addresses, domains, IP addresses, phone numbers, and keywords.
- Applies query transformations for common identifier formats.
- Lets you select which search platforms to open.
- Supports saved presets and batch tab opening.
- Includes controls for tab batches, launch delay, and referrer handling.

## Use

1. Enter an identifier or keyword.
2. Select the search platforms.
3. Review the query preview and launch settings.
4. Open the selected searches in browser tabs.

## Network behavior

The page builds search URLs in the browser. When you launch a search, your browser connects to the selected third-party sites. Those sites receive the query and the request metadata available to them.

## Live tool

https://theosintvault.io/multi-search-launcher
