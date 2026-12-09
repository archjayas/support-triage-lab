# 03: Answer from the help center

## Learning objective

Ground a draft reply in Nimbus Notes help articles with the Responses API File Search tool.

## Why this matters

A support assistant should use the product's actual help information. File Search retrieves relevant articles, and citations let the reviewer see which files support a draft.

## Steps

1. Read a few Markdown articles in `data/kb/` to understand what the sample help center does and does not cover.
2. Complete `setup_knowledge_base` in `starter/scripts/setup_kb.py`: reuse the saved vector-store ID if present; otherwise upload each article, wait for indexing, then save the ID.
3. Complete `answer` in `starter/app/answer.py`. Use the saved store with a `file_search` tool, collect citation filenames, and return a `Draft` with the reply, citations, and evidence-based confidence.
4. From the repository root, upload and index the articles using the reference setup command:

   ```bash
   make kb
   ```

5. Try an answerable and an unsupported ticket with the reference CLI:

   ```bash
   python -m app.answer --ticket 3
   python -m app.answer --ticket 20
   ```

## Check your work

```bash
make check-03
```

The default target is `starter`. Use `make check-03 TARGET=app` to check the working reference code.

## Troubleshooting

- **The CLI says to run `make kb`.** Configure the API first, then run `make kb` from the repository root. It saves the vector-store ID for reuse.
- **An answer has no citations.** Check that File Search uses the saved store ID and that citation annotations are read from the response message. Uncovered requests should remain unsupported.
