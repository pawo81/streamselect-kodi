"""Prepare the verified upstream compatibility ZIP; Kodi installs it natively."""
import hashlib
from pathlib import Path
import shutil
import tempfile
from zipfile import ZipFile
from xml.etree import ElementTree as ET

HELPER_ID = "plugin.video.themoviedb.helper"
COMPAT_VERSION = "6.17.9"
ZIP_NAME = HELPER_ID + "-" + COMPAT_VERSION + ".zip"
SHA256 = "b1023f7fc82b2d3c037758384fcd32ea6b906f2551be674859c0e1deB37f7989".lower()

def verify_zip(path):
    path = Path(path)
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(262144), b""):
            digest.update(chunk)
    if digest.hexdigest() != SHA256:
        raise ValueError("Prüfsumme des TMDb-Kompatibilitätspakets stimmt nicht.")
    with ZipFile(path) as archive:
        root = ET.fromstring(archive.read(HELPER_ID + "/addon.xml"))
        if root.get("id") != HELPER_ID or root.get("version") != COMPAT_VERSION:
            raise ValueError("Unerwartete TMDb-Paketversion.")
        if archive.testzip() is not None:
            raise ValueError("TMDb-Kompatibilitätspaket ist beschädigt.")

def prepare_zip(source, kodi_home):
    source = Path(source)
    verify_zip(source)
    kodi_home = Path(kodi_home).resolve()
    directory = kodi_home / "streamselect-recovery"
    if directory.is_symlink() or directory.resolve().parent != kodi_home:
        raise ValueError("Unsicherer Zielordner.")
    directory.mkdir(exist_ok=True)
    target = directory / ZIP_NAME
    if target.is_symlink():
        raise ValueError("Unsicheres ZIP-Ziel.")
    if target.exists():
        verify_zip(target)
        return target
    with tempfile.NamedTemporaryFile(dir=directory, suffix=".tmp", delete=False) as handle:
        pending = Path(handle.name)
    try:
        shutil.copyfile(source, pending)
        verify_zip(pending)
        pending.replace(target)
    finally:
        if pending.exists():
            pending.unlink()
    return target
