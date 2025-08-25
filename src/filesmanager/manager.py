import logging
import shutil
from pathlib import Path

logger = logging.getLogger(__name__)


def delete_file(file: Path):
    logger.info(f"Deleting {file}")
    file.unlink()


def move_file(source: Path, target: Path):
    logger.info(f"Moving {source.name} to {target}")

    if target.is_dir():
        target = target / source.name

    shutil.move(source, target)


def copy_file(source: Path, target: Path):
    logger.info(f"Copying {source.name} to {target}")
    if target.is_dir():
        target = target / source.name

    shutil.copy(source, target)
