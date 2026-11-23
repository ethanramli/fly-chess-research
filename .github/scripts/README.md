# Check README navigation

Run this command from the repository root after staging any new files or directories:

```sh
python .github/scripts/check-readme-navigation.py
```

The [GitHub check](../workflows/readme-navigation.yml) runs the same command on pull requests and every push. It checks paths against Git's index, so ignored local outputs cannot make a link pass. The check can read linked Markdown files from Git when it needs a heading.

The [root README](../../README.md) and maintained section indexes mark their folder maps with `<!-- directory-map -->` and `<!-- /directory-map -->`. Add a clickable entry with a plain description for each immediate tracked folder. You can link to the folder, its README, or the report inside it. The reports map also covers Markdown reports stored directly in the reports folder. Each design topic index links to its immediate Markdown pages.

The checker handles single-line Markdown links and reference definitions, percent-encoded paths, Markdown heading fragments, and explicit HTML anchors. It skips external URLs and fenced code. Archived records, vendor files, dated evidence, and superseded outlines stay outside the maintained README check. Their destinations can still be linked from active indexes. Review link labels and reader routes by hand for scientific meaning and clarity.

[Navigation maintenance rule](../../AGENTS.md#keep-readme-navigation-current)

## Documentation, input encoders and software tests

The repository workflow also checks changed Markdown, new report logs, current status length and freshness, and imports of retired encoders. To repeat these checks locally, pass the previous accepted commit or the pull request base.

~~~sh
python -B .github/scripts/check-docs.py --base main
python -B .github/scripts/check-retired-encoder-imports.py --base main
npm test
~~~

The retirement list starts empty. Add an exact tracked encoder path only after researcher approval. The import check covers literal module specifiers in new JavaScript source and runner files. Existing references are preserved.

The two disposable check exercises report a rejection for their planted bad cases. They use temporary Git repositories.

~~~sh
python -B .github/scripts/test-worker-gate.py
python -B .github/scripts/test-overnight-checks.py
~~~