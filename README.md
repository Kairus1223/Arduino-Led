# Arduino-Led
# Arduino Web LED
Управление светодиодом Arduino Uno из браузера: телефон/ПК  Python HTTP-сервер  UART  плата.

## Архитектура
 Arduino:  слушает Serial (9600),
 Python: http.server + pyserial, мост HTTP  UART, отдаёт страницу управления.
 Фронт: HTML/CSS/JS, fetch без перезагрузки страницы.

## Запуск
1. Залить скетч в Uno (LED_BUILTIN, пин 13).
2. pip install pyserial
3. Указать COM-порт в server.py, запустить, открыть http://localhost:8000

## Стек
Python (http.server, pyserial), Arduino C++, HTML/CSS, JavaScript
