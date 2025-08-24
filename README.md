# YOLO Детекция объектов

Этот проект демонстрирует использование YOLO (You Only Look Once) для детекции лиц в видео и изображениях. Проект включает в себя готовые модели, скрипты для запуска и обучения, а также примеры использования.

## 📁 Структура проекта

### Основные файлы

- **`run.py`** - Основной скрипт для запуска YOLO модели в реальном времени
- **`track.py`** - Скрипт для обработки видео с детекцией объектов
- **`yolo_train.ipynb`** - Jupyter notebook для обучения собственных YOLO моделей

### Модели

- [`yolov12n-face.pt`](https://github.com/YapaLab/yolo-face/releases/download/v0.0.0/yolov12n-face.pt) - Готовая модель YOLOv12 для детекции лиц
- [`yolov12s-face.pt`](https://github.com/YapaLab/yolo-face/releases/download/v0.0.0/yolov12s-face.pt) - Готовая модель YOLOv12s для детекции лиц


### Видео файлы

- [`people-walking.mp4`](https://media.roboflow.com/supervision/video-examples/people-walking.mp4 ) - Видео с гуляниями людей
- [`vehicles.mp4`](https://media.roboflow.com/supervision/video-examples/vehicles.mp4) - Видео с транспортом для тестирования
- [`skiing.mp4`](https://media.roboflow.com/supervision/video-examples/how-to/track-objects/skiing-hd.mp4) - Видео с катаниями на лыжах 

## 🚀 Быстрый старт

### 1. Запуск детекции лиц в реальном времени

```bash
python run.py
```

Скрипт `run.py` запускает веб-камеру и выполняет детекцию лиц в реальном времени. Для выхода нажмите ESC.

### 2. Обработка видео файла

```bash
python track.py
```

Скрипт `track.py` обрабатывает видео файл `vehicles.mp4` и сохраняет результат в `result_vehicles.mp4`.

### 3. Обучение собственной модели

Откройте `yolo_train.ipynb` в Jupyter Notebook или Google Colab для обучения собственных YOLO моделей.

## 📚 Подробное описание файлов

### `run.py`
- Загружает предобученную модель YOLOv12 для детекции лиц
- Запускает веб-камеру
- Выполняет детекцию в реальном времени
- Сохраняет кадры с детекцией
- Отображает результат в окне

### `track.py`
- Использует библиотеку supervision для аннотации
- Обрабатывает видео файлы
- Применяет обученную модель для детекции
- Сохраняет результат с bounding box'ами

### `yolo_train.ipynb`
- Пошаговое руководство по обучению YOLO
- Установка зависимостей
- Подготовка датасета
- Настройка параметров обучения
- Запуск тренировки
- Оценка результатов

## Про Computer vision читать тут
Мой телеграм канал: https://t.me/AI_bolno_ml

## 📋 Требования

```bash
pip install ultralytics opencv-python supervision numpy
```

## 🔧 Настройка

1. Установите зависимости
2. Скачайте предобученные модели (уже включены в проект)
3. Запустите нужный скрипт

