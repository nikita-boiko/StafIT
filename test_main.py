import pytest
from main import main


# создаем функцию теста
def test_main(monkeypatch, tmp_path):

    # создаем временный csv файл для теста
    d = tmp_path / "test_data.csv"
    d.write_text(
        "country,year,gdp,gdp_growth,inflation,unemployment,population,continent \nUnited States,2023,25462,2.1,3.4,3.7,339,North America\n"
    )

    # имитируем ввод команд
    test_args = ["main.py", "--files", str(d), "--report", "average-gdp"]
    monkeypatch.setattr("sys.argv", test_args)

    # запускаем скрипт и проверяем что он выполняется
    try:
        main()
    except SystemExit:
        pytest.fail("Скрипт завершилсяя с ошибкой")
