# Sprint_7

API-тесты Яндекс Самоката

| Ручка | Сценарии |
| --- | --- |
| `POST /api/v1/courier` | Успешная регистрация, полный дубль, занятый логин с другими данными, отсутствие каждого поля |
| `POST /api/v1/courier/login` | Успешная авторизация, отсутствие логина или пароля, неверный логин или пароль, незарегистрированный курьер |
| `POST /api/v1/orders` | Параметризация для `BLACK`, `GREY`, обоих цветов и запроса без ключа `color` |
| `GET /api/v1/orders` | Ответ содержит массив `orders` |

| Название теста | Что проверяет |
| --- | --- |
| `test_create_courier_with_valid_data` | Курьер создаётся с корректными данными. API возвращает `201` и `{"ok": true}` |
| `test_create_identical_courier_returns_conflict` | Повторная регистрация с теми же данными возвращает `409` и сообщение о занятом логине |
| `test_create_courier_with_existing_login_returns_conflict` | Регистрация с занятым логином, другим паролем и другим именем возвращает `409` и сообщение о занятом логине |
| `test_create_courier_without_required_field_returns_bad_request` | При отсутствии `login`, `password` или `firstName` ожидаются `400` и сообщение о недостатке данных. Каждое поле проверяется отдельно |
| `test_login_registered_courier_returns_id` | Зарегистрированный курьер может войти. API возвращает `200` и положительный целочисленный `id` |
| `test_login_without_required_field_returns_bad_request` | При отсутствии `login` или `password` ожидаются `400` и сообщение о недостатке данных. Каждое поле проверяется отдельно |
| `test_login_with_wrong_credentials_returns_not_found` | Вход с неверным логином или паролем возвращает `404` и сообщение «Учетная запись не найдена» |
| `test_login_unregistered_courier_returns_not_found` | Вход за незарегистрированного курьера возвращает `404` и сообщение «Учетная запись не найдена» |
| `test_create_order_returns_track` | Заказ создаётся с `BLACK`, `GREY`, обоими цветами или без ключа `color`. Каждый вариант проверяет `201` и положительный целочисленный `track` |
| `test_get_orders_returns_list` | API возвращает `200` и поле `orders` со списком заказов. Каждый элемент списка проверяется как JSON-объект |