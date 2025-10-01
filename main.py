import os

from flask import Flask, Response

app = Flask(__name__)


def get_html_content(page_name):
    """
    Читает HTML файл и возвращает его содержимое
    """
    try:
        file_path = f"{page_name}.html"
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        return None
    except Exception as e:
        print(f"Ошибка при чтении файла {page_name}.html: {e}")
        return None


@app.route('/', methods=['GET'])
def index():
    """
    Обрабатывает GET-запрос на главную страницу
    """
    html_content = get_html_content('index')

    if html_content:
        return Response(
            html_content,
            mimetype='text/html',
            status=200
        )
    else:
        return Response(
            "<h1>Ошибка 404</h1><p>Главная страница не найдена</p>",
            mimetype='text/html',
            status=404
        )


@app.route('/index.html', methods=['GET'])
def index_html():
    """
    Обрабатывает GET-запрос на главную страницу (с явным указанием .html)
    """
    return index()


@app.route('/categories.html', methods=['GET'])
def categories():
    """
    Обрабатывает GET-запрос на страницу категорий
    """
    html_content = get_html_content('categories')

    if html_content:
        return Response(
            html_content,
            mimetype='text/html',
            status=200
        )
    else:
        return Response(
            "<h1>Ошибка 404</h1><p>Страница категорий не найдена</p>",
            mimetype='text/html',
            status=404
        )


@app.route('/orders.html', methods=['GET'])
def orders():
    """
    Обрабатывает GET-запрос на страницу заказов
    """
    html_content = get_html_content('orders')

    if html_content:
        return Response(
            html_content,
            mimetype='text/html',
            status=200
        )
    else:
        return Response(
            "<h1>Ошибка 404</h1><p>Страница заказов не найдена</p>",
            mimetype='text/html',
            status=404
        )


@app.route('/contacts.html', methods=['GET'])
@app.route('/contacts', methods=['GET'])
def contacts():
    """
    Обрабатывает GET-запрос на страницу контактов
    """
    html_content = get_html_content('contacts')

    if html_content:
        return Response(
            html_content,
            mimetype='text/html',
            status=200
        )
    else:
        return Response(
            "<h1>Ошибка 404</h1><p>Страница контактов не найдена</p>",
            mimetype='text/html',
            status=404
        )


@app.route('/<path:any_path>', methods=['GET'])
def any_other_path(any_path):
    """
    Обрабатывает ЛЮБОЙ другой GET-запрос и возвращает страницу контактов
    """
    html_content = get_html_content('contacts')

    if html_content:
        return Response(
            html_content,
            mimetype='text/html',
            status=200
        )
    else:
        return Response(
            "<h1>Ошибка 404</h1><p>Страница контактов не найдена</p>",
            mimetype='text/html',
            status=404
        )


if __name__ == '__main__':
    # Проверяем существование всех HTML файлов
    required_files = ['index.html', 'categories.html', 'orders.html', 'contacts.html']
    missing_files = [f for f in required_files if not os.path.exists(f)]

    if missing_files:
        print("ВНИМАНИЕ! Отсутствуют следующие файлы:")
        for file in missing_files:
            print(f" - {file}")
        print("\nПриложение будет запущено, но некоторые страницы могут не работать.")

    print("Запуск веб-приложения...")
    print("Доступные страницы:")
    print(" - http://localhost:5000/ (главная)")
    print(" - http://localhost:5000/categories.html (категории)")
    print(" - http://localhost:5000/orders.html (заказы)")
    print(" - http://localhost:5000/contacts.html (контакты)")
    print(" - ЛЮБОЙ другой путь вернет страницу контактов")

    app.run(debug=True, host='0.0.0.0', port=5000)
