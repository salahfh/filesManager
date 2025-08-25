import argparse
import logging
from enum import StrEnum, auto
from pathlib import Path

from filesmanager import manager

logger = logging.getLogger(__name__)


class Action(StrEnum):
    Copy = auto()
    Move = auto()
    Remove = auto()
    Delete = auto()


def parser():
    parser = argparse.ArgumentParser(
        prog="FileManager",
        description="Avoid long delays for simple file operations on Windows",
        epilog="Text at the bottom of help",
    )

    parser.add_argument("action", type=str, choices=[act.value for act in Action])
    parser.add_argument(
        "-s",
        "--source-file",
        type=Path,
        help="Source file to perform action on.",
        required=True,
    )
    parser.add_argument("-t", "--target-file", type=Path, help="Target folder or file.")
    parser.add_argument("-v", "--verbose", action="store_true")

    return parser


def valid_target(args):
    assert args.target_file is not None, (
        "Must supply targe file with '-t' for this action"
    )


def main():
    args = parser().parse_args()

    try:
        match Action(args.action):
            case Action.Move:
                valid_target(args)
                manager.move_file(args.source_file, args.target_file)

            case Action.Copy:
                valid_target(args)
                manager.copy_file(args.source_file, args.target_file)

            case Action.Remove | Action.Delete:
                manager.delete_file(args.source_file)

    except ValueError:
        logger.error("Invalid Action !!")
        parser().print_help()
        exit(1)
