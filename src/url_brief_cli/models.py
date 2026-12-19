from pydantic import BaseModel

class Brief(BaseModel): # brief class inherits from the basemodel class from the pydantic (this is the syntax for the inhertence)
    """
    Describes the exact shape we want the LLM's output converted into.
    pydantic validates incoming data against this at runtime — if the
    LLM's JSON is missing a field or has the wrong type, constructing
    a Brief raises immediately, instead of bad data flowing deeper
    into the program silently.
    """
    title: str
    summary: str
    key_points: list[str]
    sources: list[str]

    