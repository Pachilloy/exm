# Full-stack приложение «Грузовые перевозки»

Готовый учебный проект под экзаменационное задание.

## Что реализовано

### Backend
- FastAPI
- CRUD REST API для двух сущностей:
  - `TransportVehicle` — транспортное средство
  - `ShipmentOrder` — заказ на перевозку
- Реляционная база данных SQLite
- Связь между сущностями через внешний ключ `vehicle_id`
- Автодокументация FastAPI: `/docs`

### Frontend
- Vue 3 + Vite
- Интерфейс для просмотра, создания, редактирования и удаления:
  - транспорта
  - заказов на перевозку
- Взаимодействие с сервером через Axios

## Структура проекта

```text
cargo_transport_fullstack_project/
├── backend/
│   ├── app/
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── crud.py
│   │   └── main.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── VehicleManager.vue
│   │   │   └── OrderManager.vue
│   │   ├── services/api.js
│   │   ├── App.vue
│   │   ├── main.js
│   │   └── styles.css
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## Как запустить

### 1. Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend будет доступен по адресу:
- `http://127.0.0.1:8000`
- `http://127.0.0.1:8000/docs`

### 2. Frontend

Во втором терминале:

```bash
cd frontend
npm install
npm run dev
```

Frontend обычно запускается на:
- `http://localhost:5173`

## Основные API endpoint'ы

### Транспорт
- `GET /vehicles`
- `GET /vehicles/{id}`
- `POST /vehicles`
- `PUT /vehicles/{id}`
- `DELETE /vehicles/{id}`

### Заказы
- `GET /orders`
- `GET /orders/{id}`
- `POST /orders`
- `PUT /orders/{id}`
- `DELETE /orders/{id}`

## Сущности предметной области

### TransportVehicle
- id
- brand
- model
- plate_number
- capacity_tons
- status

### ShipmentOrder
- id
- cargo_name
- weight_tons
- departure_point
- destination_point
- delivery_date
- status
- vehicle_id

## Что можно сказать на защите

Это full-stack приложение для предметной области грузовых перевозок. На backend реализован CRUD REST API для двух сущностей — транспортных средств и заказов на перевозку. Данные хранятся в реляционной базе SQLite, а между таблицами настроена связь через внешний ключ. На frontend используется Vue 3, интерфейс позволяет работать с заказами и транспортом через HTTP-запросы к backend.
