import yaml  # Импортируем библиотеку для работы с YAML
from flask import Flask, jsonify

app = Flask(__name__)

# ФУНКЦИЯ ЗАГРУЗКИ ДАННЫХ
def load_products():
    """Читает данные из файла products.yaml"""
    try:
        with open('products.yaml', 'r', encoding='utf-8') as file:
            data = yaml.safe_load(file)
            # Возвращаем только список items из файла
            return data.get('items', [])
    except FileNotFoundError:
        return []
    except yaml.YAMLError as e:
        print(f"Ошибка в синтаксисе YAML: {e}")
        return []

# ЗАМЕНЯЕМ СТАРЫЙ СПИСОК НА ЗАГРУЗКУ ИЗ ФАЙЛА
# Было: products = [...]
# Стало:
products = load_products()

# ... остальной код (маршруты) без изменений ...