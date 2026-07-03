"""Data ingestion for the Aurora Labs pipeline."""
import csv
import json


class Loader:
    """Base loader — subclasses implement load()."""

    def __init__(self, path: str):
        self.path = path

    def load(self):
        raise NotImplementedError


class CsvLoader(Loader):
    def load(self) -> list:
        with open(self.path) as f:
            return list(csv.reader(f))


class JsonLoader(Loader):
    def load(self) -> dict:
        with open(self.path) as f:
            return json.load(f)


def detect_format(path: str) -> str:
    if path.endswith(".csv"):
        return "csv"
    elif path.endswith(".json"):
        return "json"
    else:
        return "unknown"
