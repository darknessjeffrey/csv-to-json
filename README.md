# csv-to-json

## The problem
You have data in a CSV file, but the tool or API you need to feed it to only accepts JSON.

## What it does
Converts a CSV file into a JSON list of objects, using the header row as the keys. You can print the JSON or write it to a file.

## Requirements
- Python 3.8+
- Standard library only

## Usage
```bash
python3 csv-to-json.py <csv-file> [-o output.json] [--indent N]
```

## Examples
```bash
python3 csv-to-json.py people.csv
python3 csv-to-json.py people.csv -o people.json
```

## Example output
```json
[
  {
    "name": "Sara",
    "age": "30"
  },
  {
    "name": "Omar",
    "age": "25"
  }
]
```

## License
MIT
