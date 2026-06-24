# UploadDesk (Path Traversal)

## Описание
Имя файла берётся напрямую. Можно загрузить ../../secret.txt

## Запуск
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8043
```
Откройте http://127.0.0.1:8043/

Порт: 8043
Тема: Path Traversal
