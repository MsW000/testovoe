class CRUDHandler:
    def __init__(self, file_manager):
        self.fm = file_manager

    def create(self):
        new_data = input("Введите данные для добавления: ")
        existing = self.fm.read() or ""
        updated = existing + new_data + "\n"
        self.fm.write(updated)

    def read(self):
        self.fm.read()

    def update(self):
        new_data = input("Введите новые данные (Заменит всё): ")
        self.fm.write(new_data + "\n")

    def delete(self):
        confirm = input("Удалить всё содержимое файла? (y/n): ").lower()
        if confirm == "y":
            self.fm.write("")
            print("Файл очищен.")
        else:
            print("Отменено.")

class CLIApp:
    def __init__(self):
        self.fm = FileManager("data.txt")
        self.handler = CRUDHandler(self.fm)
        self.actions = {
            "1": self.handler.create,
            "2": self.handler.read,
            "3": self.handler.update,
            "4": self.handler.delete,
            "5": self.exit_app
        }

    def show_menu(self):
        print("Меню действий\n")
        print("1. Создать")
        print("2. Просмотреть")
        print("3. Обновить")
        print("4. Удалить")
        print("5. Выход")

    def run(self):
        while True:
            self.show_menu()
            choice = input("Выберите действие (1–5):\t").strip()
            action = self.actions.get(choice)
            if action:
                action()
            else:
                print("Неверный выбор. Попробуйте снова.")
    
    def exit_app():
        print("Выход из приложения")
        exit(0)

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def write(self, content):
        try:
            with open(self.filename, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Записанно в файл: {self.filename}")
        except Exception as e:
            print(f"Ошибка при записи")

    def read(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                f.read()
            print(f"Содержимое файла: {self.filename}")
        except FileNotFoundError:
            print(f"Файл не был найден: {self.filename}")
        except Exception as e:
            print(f"Ошибка при чтении: {e}")

if __name__ == "__main__":
    app = CLIApp()
    app.run()