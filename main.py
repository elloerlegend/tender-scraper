import argparse
from scraper import get_tenders
from storage import save_to_csv, save_to_sqlite

def main():
    parser = argparse.ArgumentParser(description="Загрузка тендеров с b2b-center")
    parser.add_argument("--max", type=int, default=10, help="Максимум тендеров для загрузки")
    parser.add_argument("--output", type=str, default="tenders.csv",
                        help="Имя файла для сохранения (.csv или .db)")

    args = parser.parse_args()

    print(f"Загрузка до {args.max} тендеров...")
    tenders = get_tenders(args.max)

    if not tenders:
        print("Тендеры не найдены или произошла ошибка.")
        return

    if args.output.endswith(".csv"):
        save_to_csv(tenders, args.output)
        print(f"Данные сохранены в CSV файл: {args.output}")
    elif args.output.endswith(".db"):
        save_to_sqlite(tenders, args.output)
        print(f"Данные сохранены в SQLite БД: {args.output}")
    else:
        print("Ошибка: Поддерживаются только форматы .csv и .db")

if __name__ == "__main__":
    main()
