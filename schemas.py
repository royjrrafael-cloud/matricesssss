from pydantic import BaseModel, Field, field_validator, model_validator

MAX_DIM = 50


class LoginIn(BaseModel):
    username: str = Field(min_length=1, max_length=50)
    password: str = Field(min_length=1, max_length=100)


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UsuarioOut(BaseModel):
    id: int
    username: str

    model_config = {"from_attributes": True}


def _validar_matriz(m: list[list[float]], nombre: str) -> list[list[float]]:
    if not m or not m[0]:
        raise ValueError(f"La matriz {nombre} no puede estar vacía")
    if len(m) > MAX_DIM or len(m[0]) > MAX_DIM:
        raise ValueError(f"La matriz {nombre} supera el máximo de {MAX_DIM}x{MAX_DIM}")
    columnas = len(m[0])
    for i, fila in enumerate(m, start=1):
        if len(fila) != columnas:
            raise ValueError(
                f"La matriz {nombre} es irregular: la fila {i} tiene {len(fila)} "
                f"elementos y se esperaban {columnas}"
            )
    return m


class MatricesIn(BaseModel):
    matriz_a: list[list[float]]
    matriz_b: list[list[float]]

    @field_validator("matriz_a")
    @classmethod
    def revisar_a(cls, v):
        return _validar_matriz(v, "A")

    @field_validator("matriz_b")
    @classmethod
    def revisar_b(cls, v):
        return _validar_matriz(v, "B")

    @model_validator(mode="after")
    def revisar_compatibilidad(self):
        cols_a = len(self.matriz_a[0])
        filas_b = len(self.matriz_b)
        if cols_a != filas_b:
            raise ValueError(
                f"No se pueden multiplicar: A tiene {cols_a} columnas y B tiene {filas_b} filas"
            )
        return self


class ResultadoOut(BaseModel):
    filas: int
    columnas: int
    resultado: list[list[float]]
