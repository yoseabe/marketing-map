# The map of marketing

Open [index.html](index.html) in a browser. Click any node or search by title. Drag to move the tree, scroll or pinch to zoom and use Fit map to reset. The [reading guide](guide/marketing.html) is also accessible without JavaScript.

All 342 articles work offline. Every page includes an explanation, practical guidance and its own real-world example. The first source on each page documents the example. Some organizations appear more than once for different campaigns, products, research findings or workflows. Calculations and suggested applications are illustrative unless attributed. External sources, images and video require internet access.

## Editing the site

The order follows [marketing.txt](marketing.txt). Separate fields with vertical bars and source keys with spaces.

- [Guide](content/guide.txt) has one line per node, starting with the root. Root, branch and topic lines contain the introduction, case and source keys. Practice lines contain an introduction and optional supporting sources.
- [Branch guidance](content/branches.txt) starts with the root, followed by the ten branches. [Topic guidance](content/decisions.txt) and [discussion questions](content/questions.txt) follow the 66 topics. Each topic has one question per practice.
- [Practice files](content/practices/) are numbered by branch. Within each file, separate topics with a blank line. Each practice line contains its exact title, source keys, practical explanation and example.
- [Sources](content/sources.txt) and [additional references](content/references.txt) record the source key, display label and URL without the HTTPS prefix. Research date was 25 December 2026.

Run `python3 build.py` from this folder to regenerate the guide, links and embedded map data. The generator requires Python 3.10 or later and uses only the standard library. It checks practice titles, article counts, source keys, example text and primary URL uniqueness. It does not check live external availability. [Archive](archive/) holds earlier designs.

## Visual examples

[Visual examples](examples.html) links directly to the media on 182 pages. The [media list](content/media.json) uses the primary source key of each example. Each item records its type, URL or YouTube ID, and caption. [Posters](content/posters.json) supply the initial frame for hosted video players. Run the same build command after edits.

The [local screenshots](media/) show public pages from the corresponding primary sources on 25 December 2026. Other images and videos are hosted externally and require internet access. YouTube previews open the video on YouTube. Some supporting tutorials come from independent presenters, identified in their captions.
