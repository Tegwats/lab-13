from stegano import lsb

def create_file(filename, content):
    if not filename:
        print("Ошибка: имя файла не указано")
        return
    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)

def read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return "Файл не найден"


def file_stats(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        return {"lines": 0, "words": 0, "chars": 0}
    return {
        "lines": len(text.splitlines()),
        "words": len(text.split()),
        "chars": len(text),
    }


def append_to_file(filename, text):
    with open(filename, "a", encoding="utf-8") as file:
        file.write(text + "\n")


def hide_text(image_path, secret_text, output_path):
    secret = lsb.hide(image_path, secret_text)
    secret.save(output_path)


def extract_text(image_path):
    try:
        message = lsb.reveal(image_path)
    except Exception:
        return "Сообщение не найдено"
    if not message:
        return "Сообщение не найдено"
    return message


if __name__ == "__main__":
    create_file("greeting.txt", "Привет!\nДобро пожаловать в мир Python.")
    print(read_file("greeting.txt"))
    print(file_stats("greeting.txt"))
    print(file_stats("noname.txt"))

    append_to_file("log.txt", "Новое событие")
    append_to_file("log.txt", "Ещё одно событие")
    print(read_file("log.txt"))


    hide_text("123.png", "Secret massege", "secret_photo.png")
    print(extract_text("secret_photo.png"))
