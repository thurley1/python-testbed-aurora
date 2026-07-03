"""Pipeline orchestration — couples ingest, transform, and model."""
from labpipeline.ingest import CsvLoader, detect_format
from labpipeline.transform import Normalizer
from labpipeline.model import Regressor


class Pipeline:
    def __init__(self, path: str):
        self.path = path
        self.normalizer = Normalizer()
        self.model = Regressor()

    async def run(self):
        fmt = detect_format(self.path)
        rows = CsvLoader(self.path).load()
        clean = self.normalizer.normalize(rows)
        return self.model.fit(clean, clean).predict(clean)
