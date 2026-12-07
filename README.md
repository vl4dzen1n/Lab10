# Лабораторная работа №10 — UML-моделирование

**Тема:** Университетская информационная система.

Объектная модель научно-педагогического и административного состава университета: факультеты, кафедры, сотрудники, преподаватели, проекты, участие в проектах и учебные курсы. Приложение на Java (JDK 17+), данные хранятся в оперативной памяти. Роли на диаграмме прецедентов описывают предполагаемых пользователей; консольный прототип не выполняет аутентификацию и разграничение доступа.

## UML-диаграммы

### 1. Use Case Diagram

![Use Case](Laboratory10/Diagrams/UseCase.jpeg)

### 2. Class Diagram — проектная модель

![Class Diagram](Laboratory10/Diagrams/DiagrClass.jpeg)

### 3. Sequence Diagram — назначение курса преподавателю (UC6)

![Sequence Diagram](Laboratory10/Diagrams/DiagrSequence.jpeg)

### 4. Activity Diagram — назначение курса преподавателю (UC6)

![Activity Diagram](Laboratory10/Diagrams/Activity.jpeg)

### 5. Class Diagram — обратное проектирование

![Reverse Class Diagram](Laboratory10/Diagrams/DIagrClassreverse.jpeg)

## Компиляция и запуск

Исходный код расположен в `Laboratory10/UniversitySystemJ`. Из корня репозитория выполните:

```bash
javac --release 17 -encoding UTF-8 -d out Laboratory10/UniversitySystemJ/*.java
java -Dfile.encoding=UTF-8 -cp out Main
```

Для проверки UC6 выберите пункт 6, введите код преподавателя `102` и ID курса `2`. После назначения выберите пункт 2: у преподавателя появится курс «Базы данных». Повторное назначение, отсутствующий преподаватель и отсутствующий курс обрабатываются как ошибки. Пункт 7 создаёт новый курс; пункт 5 регистрирует участие научного сотрудника в проекте.

### Результат выполнения

![Console output](Laboratory10/Diagrams/consoleOutput.jpeg)

[Полный журнал проверки](Laboratory10/Diagrams/consoleOutput.txt).

## Генерация и обратное проектирование

Используется альтернативное средство моделирования: декларативная модель JSON, PlantUML, SVG и Python. Исходный проект Visual Paradigm (`.vpp`) не создавался. `tools/build_model.py` формирует модель и генерирует Java-классы предметной области из деклараций и тел методов; `Main.java` содержит консольный ввод/вывод. `tools/reverse.py` извлекает объявления полей, методов и наследования из скомпилированных классов командой `javap -p`; семантические связи и кратности задаются отдельно. `tools/draw_diagrams.py` создаёт JPEG и SVG, используя исходные декларации для проектной модели и результат `javap` для обратной. Редактируемые исходники диаграмм `.puml` и `.svg` находятся рядом с JPEG.

Для повторного построения (Python 3, Graphviz, CairoSVG, Pillow, JDK):

```bash
python tools/build_model.py
javac --release 17 -encoding UTF-8 -d out Laboratory10/UniversitySystemJ/*.java
python tools/reverse.py
python tools/draw_diagrams.py
```
