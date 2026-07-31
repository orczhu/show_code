# show_code

A personal coding solutions viewer — browse solutions by company with syntax highlighting.

**Live site:** https://orczhu.github.io/show_code/

## Add a solution

Drop a file under `code/<company>/`:

```
code/
  plaid/
    rate_limiter.py
  google/
    two_sum.py
```

Then build and push:

```bash
python build.py
git add code/ data.js
git commit -m "add solution"
git push
```

GitHub Actions deploys automatically.

## Run locally

```bash
python server.py
# open http://localhost:8000
```

## Supported languages

`.py` `.js` `.ts` `.go` `.java` `.cpp` `.c` `.rs` `.rb` `.sh`
