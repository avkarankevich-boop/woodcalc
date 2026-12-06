import argparse
import sys

from loguru import logger

from woodcalc import __version__
from woodcalc.calculator import payback_time, upgrade_cost


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="woodcalc", description="Калькулятор экономики idle-игры")
    parser.add_argument("--version", action="version", version=f"woodcalc {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    cost = sub.add_parser("cost", help="стоимость улучшения на уровне")
    cost.add_argument("--base", type=float, required=True)
    cost.add_argument("--growth", type=float, required=True)
    cost.add_argument("--level", type=int, required=True)

    pay = sub.add_parser("payback", help="время окупаемости")
    pay.add_argument("--cost", type=float, required=True)
    pay.add_argument("--gain", type=float, required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    logger.remove()
    logger.add(sys.stderr, level="INFO", format="{time:HH:mm:ss} | {level} | {message}")
    args = build_parser().parse_args(argv)
    try:
        if args.command == "cost":
            print(f"{upgrade_cost(args.base, args.growth, args.level):.2f}")
        else:
            print(f"{payback_time(args.cost, args.gain):.1f}")
    except ValueError as exc:
        logger.error("Ошибка входных данных: {}", exc)
        return 1
    return 0
