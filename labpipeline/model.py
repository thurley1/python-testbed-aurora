"""Simple models."""


class BaseModel:
    def __init__(self):
        self.fitted = False

    def fit(self, x, y):
        self.fitted = True
        return self


class Regressor(BaseModel):
    def predict(self, x):
        if not self.fitted:
            raise RuntimeError("not fitted")
        return [xi * 2 for xi in x]
