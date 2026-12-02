"""Validação comum dos parâmetros."""
from dataclasses import fields
import math
from models.errors import InvalidParameter

def check(p, positive=(), non_negative=()) -> None:
    for field in fields(p):
        value = getattr(p, field.name)
        if not math.isfinite(value):
            raise InvalidParameter(field.name, "Informe um número finito.")
        if field.name in positive and value <= 0:
            raise InvalidParameter(field.name, "O valor deve ser maior que zero.")
        if field.name in non_negative and value < 0:
            raise InvalidParameter(field.name, "O valor não pode ser negativo.")
