from pathlib import Path

def save(rows, path: Path) -> None:
    """
    Сохраняет результаты benchmark в Md
    rows — последовательность результатов
    path — путь к файлу отчёта
    """
    # Создаём директорию для отчёта, если она ещё не существует
   
    path.parent.mkdir(parents=True, exist_ok=True)

    # Открываем файл в режиме записи
    # После выхода из блока with файл закроется автоматически
    with path.open("w", encoding="utf-8") as f:

        # Записываем заголовок md
        f.write(
            "| n | Набор | Insertion, мс | Quick, мс |\n"
        )
        f.write(
            "|---:|---|---:|---:|\n"
        )
        # Получаем результаты измерений
        for n, kind, a, b in rows:

            # Записываем одну строку таблицы
            # Время округляем до четырёх знаков
            f.write(f"| {n} | {kind} | {a:.4f} | {b:.4f} |\n")