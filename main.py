import json

class CRUDHandler:
    def __init__(self, file_manager):
        self.fm = file_manager

    def create(self):
        new_data = input("Введите данные для добавления: ")
        existing = self.fm.read()
        if not isinstance(existing, list):
            existing = []
        existing.append(new_data)
        self.fm.write(existing)

    def read(self):
        content = self.fm.read()
        if isinstance(content, list):
            if content:
                print("Содержимое:")
                for i, item in enumerate(content, 1):
                    print(f"{i}. {item}")
            else:
                print("Файл пуст.")
        else:
            print("Файл или формат повреждён.")

    def update(self):
        new_data = input("Введите новые данные (Заменит всё): ")
        self.fm.write([new_data])

    def delete(self):
        confirm = input("Удалить всё содержимое файла? (y/n): ").lower()
        if confirm == "y":
            self.fm.write([])
            print("Файл очищен.")
        else:
            print("Отменено.")

    def delete_by_index(self):
        content = self.fm.read()
        if not content:
            print("Файл пуст.")
            return
        try:
            index = int(input("Введите номер записи для удаления: ")) - 1
            if 0 <= index < len(content):
                removed = content.pop(index)
                print(f"Удалено: {removed}")
                self.fm.write(content)
            else:
                print("Неверный индекс.")
        except ValueError:
            print("Введите число.")

    def search(self):
        keyword = input("Введите ключевое слово для поиска: ").lower()
        content = self.fm.read()
        results = [item for item in content if keyword in item.lower()]
        if results:
            print("Найдено:")
            for i, item in enumerate(results, 1):
                print(f"{i}. {item}")
        else:
            print("Ничего не найдено.")

class CLIApp:
    def __init__(self):
        self.fm = FileManager("data.json")
        self.handler = CRUDHandler(self.fm)
        self.actions = {
            "1": self.handler.create,
            "2": self.handler.read,
            "3": self.handler.update,
            "4": self.handler.delete,
            "5": self.exit_app,
            "6": self.handler.delete_by_index,
            "7": self.handler.search
        }

    def show_menu(self):
        print("Меню действий\n")
        print("1. Создать")
        print("2. Просмотреть")
        print("3. Обновить")
        print("4. Удалить")
        print("5. Выход")
        print("6. Удалить по номеру")
        print("7 Поиск по ключевому слову")

    def run(self):
        while True:
            self.show_menu()
            choice = input("Выберите действие (1–5):\t").strip()
            action = self.actions.get(choice)
            if action:
                action()
            else:
                print("Неверный выбор. Попробуйте снова.")
    
    def exit_app(self):
        confirm = input("Вы уверены, что хотите выйти? (y/n): ")
        if confirm == "y":
            print("Выход из приложения")
            exit(0)
        else:
            print("Отмененно.")

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def write(self, content):
        try:
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump(content, f, ensure_ascii=False, indent=4)
            print(f"Записанно в файл: {self.filename}")
        except Exception as e:
            print(f"Ошибка при записи")

    def read(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                content = json.load(f)
            print(f"Содержимое файла: {self.filename}")
            return content
        except FileNotFoundError:
            print(f"Файл не был найден: {self.filename}")
            return []
        except json.JSONDecodeError:
            print(f"Файл пуст или повреждён: {self.filename}")
            return []
        except Exception as e:
            print(f"Ошибка при чтении: {e}")
            return []

if __name__ == "__main__":
    app = CLIApp()
    app.run()