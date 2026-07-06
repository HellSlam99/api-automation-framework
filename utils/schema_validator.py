import json
from pathlib import Path

from jsonschema import validate


class SchemaValidator:

    ROOT = Path(__file__).resolve().parents[1]

    @classmethod
    def validate(cls, response, schema_name):

        schema_path = (
            cls.ROOT
            / "data"
            / "schemas"
            / schema_name
        )

        with open(schema_path) as file:
            schema = json.load(file)

        validate(
            instance=response.json(),
            schema=schema
        )