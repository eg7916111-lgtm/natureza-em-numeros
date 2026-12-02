class ModelError(ValueError):
    pass

class InvalidParameter(ModelError):
    def __init__(self, field: str, message: str):
        super().__init__(message)
        self.field = field
