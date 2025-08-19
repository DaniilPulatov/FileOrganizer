import os

import pathlib
import shutil
from typing import List, Dict
from datetime import datetime

from .utils import _validate_path, _get_files_path

def _map_date(files: List[str]) -> Dict[str, List[str]]:
    dst: Dict[str, List[str]] = dict()
    for f in files:
        stmp = os.path.getctime(f)

        cDarw = datetime.fromtimestamp(stmp).date().__str__()
        if dst.get(cDarw, None) is None:
            dst.update({cDarw: [f]})
        else:
            dst[cDarw].append(f)
    
    return dst

def sort_files(path: str, dirs: bool) -> None:
    _validate_path(path=path)
    files = _get_files_path(path=path, dirs=dirs)
    rule = _map_date(files=files)
    
    p = pathlib.Path(path)
    for k, val in rule.items():
        res = p/k
        pathlib.Path.mkdir(res, exist_ok=True)
        
        for v in val:
            try:
                shutil.move(v, res)
            except Exception as e:
                print(e)
                