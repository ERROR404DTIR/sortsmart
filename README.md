# SortSmart

An offline search tool for a materials-sorting guide that you maintain yourself. Add the categories and notes used by your local collection service, then search materials from the terminal.

![Workflow](assets/flow.svg)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Offline](https://img.shields.io/badge/Works-Offline-brightgreen) ![License](https://img.shields.io/badge/License-MIT-green)

## Important

Collection rules vary by municipality and change over time. SortSmart ships only a tiny example catalogue; it is not an authoritative recycling guide. Replace the sample entries with current instructions from your local waste service.

## Quick start

```bash
python3 main.py init --catalog my-materials.json
python3 main.py search "glass jar" --catalog my-materials.json
python3 main.py list --catalog my-materials.json
```

Edit the JSON file to add local categories, aliases and notes. No account or network access is required.

## Catalogue format

```json
{"materials":[
  {"name":"Glass jar","aliases":["jam jar"],"category":"Check local glass collection","notes":"Remove lid if local guidance asks."}
]}
```

## Features
- Case-insensitive search over names and aliases.
- User-controlled categories and notes.
- Validation for missing names, categories and duplicate entries.
- JSON catalogue stored as a normal portable file.

## Tests

`python3 -m unittest discover -s tests -v`

## Layout

```text
main.py
tests/test_main.py
assets/flow.svg
.github/workflows/test.yml
```

## License

MIT.
