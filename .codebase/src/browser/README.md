# Browser chess interface

[Src guide](../README.md) · [Code guide](../../README.md)

The live page is served by [`scripts/browser/play-server.mjs`](../../scripts/browser/play-server.mjs), which is the target of the root `play` package command. Keep the page, module, stylesheet and assets together: the server serves them by URL and `play.js` selects board and piece images dynamically.

- [play.css](play.css)
- [play.html](play.html)
- [play.js](play.js)
- [assets/](assets/)
- [REUSE.md](REUSE.md) and [UPSTREAM-LICENSE.txt](UPSTREAM-LICENSE.txt)
