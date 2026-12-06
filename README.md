# woodcalc

Консольный калькулятор экономики idle-игры (стоимость улучшений, доход, окупаемость).
Учебный проект по дисциплине «Инструменты поддержки промышленной разработки ПО».

## Команды

```bash
poetry install                 # установка зависимостей
poetry run pytest              # тесты
poetry build                   # wheel + sdist в каталог dist/
poetry run pyinstaller --onefile --name woodcalc src/woodcalc/__main__.py   # автономный исполняемый файл
poetry run woodcalc cost --base 10 --growth 1.15 --level 5
```
