import os
import pathlib
import shutil

from typing import Dict, List
from .utils import _validate_path, _get_files_path


NOT_MUTCHING = "others"

def load_extensions() -> dict:
    file_extensions: Dict[str, str] = {
    # video
    "mp4": "video", "avi": "video", "mkv": "video", "mov": "video",
    "wmv": "video", "flv": "video", "webm": "video",

    # audio
    "mp3": "audio", "wav": "audio", "flac": "audio", "aac": "audio",
    "ogg": "audio", "wma": "audio",

    # documents 
    "docx": "documents", "xlsx": "documents", "pptx": "documents",
    "doc": "documents", "xls": "documents", "ppt": "documents",
    "odt": "documents", "ods": "documents", "odp": "documents",
    "pdf": "documents", "txt": "documents", "rtf": "documents",
    "md": "documents", "csv": "documents",

    # images
    "jpg": "images", "jpeg": "images", "png": "images", "gif": "images",
    "bmp": "images", "tiff": "images", "tif": "images", "webp": "images",
    "svg": "images", "heic": "images", "heif": "images",

    # archives
    "zip": "archives", "tar": "archives",
    "gz": "archives", "tar.gz": "archives",
    "bz2": "archives", "tar.bz2": "archives",
    "xz": "archives", "tar.xz": "archives",
    "7z": "archives", "rar": "archives"

}
    return file_extensions

def _map_ext(rule: Dict[str, str], files: List[str]) -> Dict[str, List[str]]:
    dest = dict()
    for f in files:
        ext = f.split(".")[-1]
        dstDir = rule.get(ext, NOT_MUTCHING)
        if dest.get(dstDir, None) is None:
            dest.update({dstDir: [f]})
        else:
            dest[dstDir].append(f)
    return dest

def sort_files(path: str, dirs=False) -> None:
    rule = load_extensions()
    path=path.strip()
    try:
        _validate_path(path=path)
    except Exception as e:
        print(e)
        return
    
    files = _get_files_path(path=path, dirs=dirs)
    mappedFiles = _map_ext(rule=rule, files=files)
    
    p = pathlib.Path(path)
    for k, val in mappedFiles.items():
        res = p/k
        pathlib.Path.mkdir(res, exist_ok=True)

        for f in val:
            try:
                shutil.move(f, res)
            except Exception as e:
                print(e)
