import csv
import argparse
from tabulate import tabulate
import sys


# оборачиваем код в функцию для тестирования
def main():
    # Создаем парсер
    parser = argparse.ArgumentParser()

    #  Определяем аргумент для передачи файлов
    parser.add_argument("--files", nargs="+", metavar="FILE", required=True)

    # Определяем аргумент который выдет отчет по определенной команде
    parser.add_argument("--report", choices=["average-gdp"], default="average-gdp")

    # Сохраняем аргументы парсера в переменную
    args = parser.parse_args()

    # Определяем переменую для записи таблицы
    all_data = []
    # Переменная для заголовка таблицы
    headers = None

    # Проводим итерацию всех переданных адресов файлов
    for file_path in args.files:
        # проверяем наличие файла
        try:
            # декодируем и открываем файлы
            with open(file_path, newline="", encoding="utf-8") as f:
                # читаем файлы как список
                reader = list(csv.reader(f))
                # оставляем заголовок первого файла и соединяем таблицы
                if headers is None:
                    headers = reader[0]
                    all_data.extend(reader[1:])
                else:
                    all_data.extend(reader[1:])
        # если файл не найден
        except FileNotFoundError:
            print(f'Файл "{file_path}" не найден.')
            sys.exit(1)

    # создаем словарь для сохранения определенных столбцов
    stats = {}

    # функционал для команды average-gdp
    if args.report == "average-gdp":
        # итерируем строки списка с таблицами
        for row in all_data:
            # созраняем стобцы как ключ-значение
            country = row[0]
            gdp = float(row[2])
            if country not in stats:
                stats[country] = []
            stats[country].append(gdp)

        # создаем результирующий список
        report_data = []
        # итерируем данные из словаря
        for country, values in stats.items():
            # вычисляем среднее по значению и добавляем в результирующий список
            avg_gdp = sum(values) / len(values)
            report_data.append([country, round(avg_gdp, 2)])
    print(tabulate(report_data, headers=["country", "gdp"], tablefmt="grid"))


if __name__ == "__main__":
    main()
