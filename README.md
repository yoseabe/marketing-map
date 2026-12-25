# The Map of Marketing

[Explore the live map](https://yoseabe.github.io/marketing-map/) · [Reading list](https://yoseabe.github.io/marketing-map/#read) · [Visual examples](https://yoseabe.github.io/marketing-map/examples.html) · [Contribute](CONTRIBUTING.md)

A zoomable tree connecting **10 branches, 66 topics and 265 practices**. Each of the 342 articles explains a decision, illustrates it with a real example and links to supporting evidence. The visual index covers 182 articles.

[![Full marketing map showing all ten branches, topics and practices](docs/map.png)](https://yoseabe.github.io/marketing-map/)

## Find something useful

Search for SEO, CAC or a company like Duolingo. Drag to pan, pinch or scroll to zoom, or use the arrow keys, plus, minus and zero. Click the minimap to reposition. Use **Locate on map** from an article to share a focused view.

On a phone, try **Reading list**. Filter by branch, suggested level, format or reading status. Stars and visit history stay in local browser storage where available. A visit records opening a page, not mastery.

![Searching for SEO and opening an article](docs/search-demo.gif)

## Visual examples

[![Visual examples gallery with LEGO Replay, Volkswagen ads, FC Barcelona shirts and market research videos](docs/visual-examples.png)](https://yoseabe.github.io/marketing-map/examples.html)

## Help improve the guide

Open **Improve this page** on any article. Suggestions go to GitHub for review. No coding is required. See the [contribution guide](CONTRIBUTING.md), [community expectations](CODE_OF_CONDUCT.md) and [open issues](https://github.com/yoseabe/marketing-map/issues).

This AI-assisted guide is a work in progress. Read the [source review](docs/review.md). Published company results are specific to their circumstances. Practice calculations are illustrative unless attributed.

## Run locally

Download the repository and open index.html. The articles work offline. Media and external references require internet access. To rebuild with Python 3.10 or later, from the project directory run

```sh
python3 build.py
python3 check.py
```

No dependencies are required. The optional `python3 check.py --external` probes external URLs. Some sites reject automated requests. GitHub Actions checks contributions and runs an external check weekly.

## Roadmap

- [x] Individual Markdown articles, search, reading filters and contribution tools
- [ ] Independent reviews of each branch and improved accessible media descriptions
- [ ] Guided paths for launching a product and winning first customers
- [ ] Translations and reviewer credits

## Contributors and reuse

Created by [yoseabe](https://github.com/yoseabe) with [community contributors](https://github.com/yoseabe/marketing-map/graphs/contributors). Software is [MIT](LICENSE). Original educational text is [CC BY 4.0](CONTENT-LICENSE.md). [Third-party media](docs/media.md) is excluded.
