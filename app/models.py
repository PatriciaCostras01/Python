from pydantic import BaseModel, Field
from typing import Dict, Any


class MathRequest(BaseModel):
    operation: str = Field(..., pattern="^(pow|fibonacci|factorial)$")
    input_data: Dict[str, Any]

    def __init__(self, **data):
        super().__init__(**data)
        op = self.operation
        data = self.input_data

        if op == "pow":
            if not all(k in data for k in ("x", "y")):
                raise ValueError("Operatia 'pow' necesita cheile 'x' și 'y'")
            if not isinstance(data["x"], int) or not isinstance(data["y"], int):
                raise ValueError("'x' și 'y' trebuie sa fie intregi")

        elif op == "fibonacci":
            if "n" not in data:
                raise ValueError("Operația 'fibonacci' necesita cheia 'n'")
            if not isinstance(data["n"], int) or data["n"] < 0:
                raise ValueError(
                    "'n' trebuie sa fie un numar intreg pozitiv"
                )

        elif op == "factorial":
            if "n" not in data:
                raise ValueError("Operatia 'factorial' necesita cheia 'n'")
            if not isinstance(data["n"], int) or data["n"] < 0:
                raise ValueError("'n' trebuie să fie un numar intreg pozitiv")
