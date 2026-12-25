# Contribute to the map

Open a [guide article](https://yoseabe.github.io/marketing-map/guide/marketing.html) and choose **Improve this page**. You can propose corrections, examples, media, missing topics or factual fixes. GitHub requires an account to submit an issue. Include a primary source and the specific change. Suggestions are public and reviewed before publication.

## Make a small edit

1. Choose **Edit Markdown** on the article. GitHub can create a fork for you.
2. Edit the plain text, keep the headings and blank lines, then propose a pull request. For example, [Market sizing](content/market-research-insight/market-sizing.md) is a topic and [Count eligible buyers](content/market-research-insight/market-sizing/count-eligible-buyers.md) is a practice.
3. Describe the evidence and any uncertainty. Separate reported results from your own calculations. Disclose AI assistance and verify claims. Keep examples specific and avoid promotional links.

## Add a practice

Copy a practice file into the appropriate topic directory. Use a unique lowercase filename with hyphens. Change the title, two introductory paragraphs, example, sources and question. List the filename without .md in the parent’s Children section. Use a unique primary source, one source per line in the existing label and HTTPS URL format. Keep titles unique and avoid the tree separators ` | ` and ` / `. Filenames determine published URLs, so keep them stable. This is a limited Markdown format, with plain paragraphs and section lists.

For a new branch or topic, use Children instead of Question. For optional media, read the [media policy](docs/media.md). For new links prefer the source type in content/media.json.

## Review and publish

Run `python3 build.py` and `python3 check.py` from the repository root with Python 3.10 or later. Open index.html and check the article and neighboring links. The maintainer regenerates and commits output before merging browser-only edits. Never hand-edit guide HTML, examples.html, links.js, search.js or marketing.txt. The embedded tree in index.html is generated too. Review the diff before merging to main, which publishes to GitHub Pages.

Code contributions use MIT. Original educational text uses [CC BY 4.0](CONTENT-LICENSE.md). Submit only work you can share under those terms. Follow the [code of conduct](CODE_OF_CONDUCT.md).

## Good first issues

Pick one small task and link the relevant article in your suggestion.

- [Check the assumptions in the market sizing example](https://github.com/yoseabe/marketing-map/issues/new?template=edit.md&title=Review+market+sizing+assumptions&labels=good%20first%20issue)
- [Suggest a verified example from a small business](https://github.com/yoseabe/marketing-map/issues/new?template=example.md&title=Small+business+example&labels=good%20first%20issue)
- [Describe a chart for readers using screen readers](https://github.com/yoseabe/marketing-map/issues/new?template=media.md&title=Improve+chart+description&labels=good%20first%20issue)
