# OSINT Bookmarklet Library

JavaScript bookmarklet functions and a Python catalog for extracting selected information from the page you are viewing.

## Included bookmarklets

- Page title, URL, description, canonical URL, and language.
- HTTP and HTTPS links.
- Email address strings and common North American phone number strings in visible page text.
- Page headings.
- Image URLs, alternative text, and dimensions.

The bookmarklets run against the page where you invoke them. Review the code before using a bookmarklet on a page that contains private or sensitive information.

## Install and inspect

1. Clone this repository: `git clone https://github.com/theosintvault/osint-bookmarklet-library.git`.
2. Open `bookmarklets.js` and inspect the function for the item you want to use.
3. Import `createBookmarkletUrl` from the module and pass an ID returned by `listBookmarklets()`.
4. Add the generated URL as a browser bookmark, then run it only on a page you are authorized to inspect.

## Source files

- `bookmarklets.js`: JavaScript bookmarklet definitions and URL builder.
- `osint_bookmarklet_library.py`: Python catalog metadata.
- `package.json`: JavaScript test configuration.
- `tests/bookmarklets.test.js`: bookmarklet tests.

## Tests

Run the JavaScript tests with:

```sh
npm test
```
