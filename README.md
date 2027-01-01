# Claude Marketing OS

Six marketing teams, built on existing open-source skills and agents.

**Status:** initial import plus team routing. Run the importer to obtain complete pinned upstream directories; runtime testing pending.

## Setup

```sh
git clone https://github.com/WilliamsBRAND/claude-marketing-os.git
cd claude-marketing-os
python3 scripts/import-upstream.py
claude --plugin-dir .
```

Review upstream scripts before execution. Do not grant write access to marketing accounts without explicit approval.

## Teams

- [research](teams/research.md): 4 upstream skill directories
- [product-marketing](teams/product-marketing.md): 6 upstream skill directories
- [content](teams/content.md): 14 upstream skill directories
- [demand-generation](teams/demand-generation.md): 9 upstream skill directories
- [growth](teams/growth.md): 15 upstream skill directories
- [marketing-operations](teams/marketing-operations.md): 5 upstream skill directories

See [attributions](ATTRIBUTIONS.md). The team role files are integration wrappers, not claims of upstream authorship.

## Extended skill library

The importer also retrieves Alireza Rezvani's marketing skill directories and LinkedIn/landing-page agents. See [extended coverage](teams/extended-coverage.md). These are supplementary upstream assets; duplicate capabilities are retained under distinct directory names pending review.
