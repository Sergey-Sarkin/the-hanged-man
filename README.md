# 💀 The Hanged Man (Виселица)
Консольная игра Виселица

## 🎯 Цель
Учебный pet-проект

## ⚙️ Функционал
- Неблокирующий ввод с клавиатуры.
- Управление клавишами (↑, ↓, →, ← навигация и enter подтверждение).
- Текстовое меню и стилизация интерфейса в терминале.

## 🗺️ Roadmap
### Завершённые версии
- [x] **v1.0.0** Релиз.
- [x] **v1.1.0** `game/storage` на ООП.
- [x] **v1.2.0** `game/logic` на ООП.
- [x] **v1.3.0** `game/ui` на ООП.
- [x] **v1.4.0** `game/game` на ООП.
- [x] **v1.5.0** `utils` на ООП.
- [x] **v1.6.0** `menu/logic` на ООП.
- [x] **v1.7.0** `menu/ui` на ООП.
- [x] **v1.8.0** `menu` на ООП.
- [x] **v2.0.0** Релиз на новой архитектуре.
- [x] **v2.1.0** Рефакторинг ООП архитектуры.
- [x] **v2.2.0** Расширение игровой функциональности.
### Планируемые версии
- [ ] **v2.3.0** Обновление пользовательского интерфейса.

## 🛠️ Стек
- **Язык:** Python 3.11+
- **Встроенные модули:** `json`, `pathlib`, `random`, `sys`.
- **Инструменты разработки:** 
    - `pytest` тестирование.
    - `pytest-cov` анализ покрытия тестами.
    - `ruff` линтинг и форматирование.
    - `mypy` статическая проверка типов.
- **Сторонние модули:** 
    - `pyinstaller` сборка.
    - `readchar` посимвольный ввод.

## 🚀 Запуск
```bash
git clone https://github.com/Sergey-Sarkin/the-hanged-man.git
cd the-hanged-man

python -m venv .venv

# Для Windows (PowerShell / CMD)
.venv\Scripts\activate

# Для Linux / macOS
source .venv/bin/activate

python -m pip install -r requirements.txt

python app/main.py
```

## 🔧 Сборка
```bash
pyinstaller --onefile --name="The Hanged Man" --icon="data/icon.ico" --add-data "data/words.json;data" --copy-metadata readchar --copy-metadata rich app/main.py
```

## 🎮 Расширение игровой функциональности (v2.2.0)
- [x] Повторная игра без возврата в главное меню.
- [x] Выход в меню через ESC.
- [ ] Добавление меню настроек.
- [ ] Реализация уровней сложности.
- [ ] Отображение игровой статистики.
- [ ] Сохранение и загрузка игровых сессий.