import pathlib
import os
from typing import List, Dict

def _validate_path(path: str) -> None:
    p = pathlib.Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Path does not exist or must start with /: {path}")
    
    if not p.is_dir():
        raise NotADirectoryError(f"Path must be a directory: {path}")

def _get_files_path(path: str, dirs:bool) -> List[str]:
    p = pathlib.Path(path)
    if dirs:
        return [str(p/f) for f in os.listdir(path=path)]
    return [str(p/f) for f in os.listdir(path=path) if os.path.isfile(p/f)]