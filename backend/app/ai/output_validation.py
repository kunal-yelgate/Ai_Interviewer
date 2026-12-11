from pydantic import BaseModel, ValidationError


def validate_output(model_type: type[BaseModel], raw_text: str) -> BaseModel:
    import json

    try:
        return model_type.model_validate_json(json.dumps(json.loads(raw_text)))
    except (json.JSONDecodeError, ValidationError) as exc:
        raise ValueError("Invalid structured AI output") from exc
