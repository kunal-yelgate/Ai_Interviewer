from pathlib import Path


def delete_private_file(file_key: str) -> None:
    Path(file_key).unlink(missing_ok=True)
