import argparse
from src import core


REPORTS = {
    "average-gdp": core.average_gdp,
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Макроэкономический отчет по странам")

    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Пути к файлам с данными в формате CSV",
    )

    parser.add_argument(
        "--report",
        required=True,
        help="Тип отчета (в нашем случае: average-gdp)",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_args()

    executor = REPORTS.get(args.report)
    if not executor:
        raise ValueError(
            f"Неизвестный тип отчета: {args.report}\n"
            f"Реализованные варианты: {', '.join(REPORTS.keys())}"
        )

    try:
        executor(args.files)
    except Exception as e:
        raise e


if __name__ == "__main__":
    main()
