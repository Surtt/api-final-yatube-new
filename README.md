# API для Yatube

REST API для социальной сети Yatube. Пользователи публикуют посты, комментируют их, читают сообщества и подписываются друг на друга.

## Возможности

- Аутентификация по JWT-токену
- Посты: просмотр, создание, изменение и удаление
- Комментарии к постам
- Сообщества (только просмотр, создаются в админке)
- Подписки на авторов и поиск по ним

Гости могут только читать, подписки им недоступны. Изменить или удалить запись может только её автор.

## Технологии

- Python 3
- Django 5.2
- Django REST Framework 3.17
- Djoser и Simple JWT

## Установка и запуск

Клонируйте репозиторий и перейдите в него:

```bash
git clone Surtt/api-final-yatube-new
cd api-final-yatube-new
```

Создайте и активируйте виртуальное окружение:

```bash
python3 -m venv venv
source venv/bin/activate
```

Установите зависимости:

```bash
pip install -r requirements.txt
```

Выполните миграции, создайте пользователя и запустите сервер:

```bash
cd yatube_api
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Документация API: <http://127.0.0.1:8000/redoc/>

## Примеры запросов

### Получить токен

`POST /api/v1/jwt/create/`

```json
{
  "username": "user",
  "password": "password"
}
```

Ответ:

```json
{
  "refresh": "<refresh-токен>",
  "access": "<access-токен>"
}
```

Передавайте токен в заголовке: `Authorization: Bearer <access-токен>`

### Создать пост

`POST /api/v1/posts/` (нужен токен)

```json
{
  "text": "Мой первый пост"
}
```

Ответ:

```json
{
  "id": 1,
  "author": "user",
  "text": "Мой первый пост",
  "pub_date": "2026-12-27T14:00:00Z",
  "image": null,
  "group": null
}
```

### Подписаться на автора

`POST /api/v1/follow/` (нужен токен)

```json
{
  "following": "author"
}
```

Ответ:

```json
{
  "user": "user",
  "following": "author"
}
```

## Автор

Alexander Sergeev, [GitHub](https://github.com/Surtt)
