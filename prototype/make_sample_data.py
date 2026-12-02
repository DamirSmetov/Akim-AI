# SPDX-License-Identifier: Apache-2.0
"""Generate SYNTHETIC demo reports for the Bronze layer. This is NOT real citizen data."""
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

OUT = Path(__file__).parent / "data" / "bronze" / "raw_reports.jsonl"

DISTRICTS = {  # approximate district centres of Almaty
    "Алмалинский": (43.256, 76.915), "Бостандыкский": (43.228, 76.925),
    "Медеуский": (43.240, 76.960), "Ауэзовский": (43.230, 76.855),
    "Турксибский": (43.300, 76.945), "Жетысуский": (43.285, 76.925),
}
TEMPLATES = {
    "Дороги": ["Огромная яма на дороге на {d}, машины объезжают", "Нет разметки и сломан светофор, {d} район",
               "Разбитый асфальт после ремонта, {d}", "Пробка из-за перекопанной дороги в {d} районе"],
    "ЖКХ": ["Уже три дня нет горячей воды, {d}", "Течёт крыша в подъезде, {d} район",
            "Не работает отопление в доме, {d}", "Прорвало трубу во дворе, {d}"],
    "Транспорт": ["Автобус не приходит по полчаса, {d}", "Переполненные автобусы утром, {d} район",
                  "Остановка без навеса и расписания, {d}", "Маршрут отменили без объявления, {d}"],
    "Мусор": ["Мусорные баки переполнены, {d}", "Свалка во дворе уже неделю, {d} район",
              "Мусор не вывозят, запах на весь двор, {d}", "Стихийная свалка у реки, {d}"],
    "Экология": ["Смог и дым от котельной, {d}", "Пыль от стройки, дышать нечем, {d} район",
                 "Срубили деревья в сквере, {d}", "Сильный запах гари ночью, {d}"],
    "Освещение": ["Не горят фонари на улице, {d}", "Тёмный двор, фонари сломаны, {d} район",
                  "Нет освещения у школы, {d}", "Перегорели фонари на переходе, {d}"],
}
SOURCES = ["Threads", "Новости", "Открытые данные 109"]


def generate(seed: int = 42, per_category: int = 25) -> list[dict]:
    random.seed(seed)
    start = datetime(2026, 11, 1)
    rows = []
    for category, templates in TEMPLATES.items():
        for _ in range(per_category):
            district, (lat, lon) = random.choice(list(DISTRICTS.items()))
            rows.append({
                "text": random.choice(templates).format(d=district), "district": district,
                "lat": lat + random.uniform(-0.008, 0.008), "lon": lon + random.uniform(-0.008, 0.008),
                "source": random.choice(SOURCES), "author_id": f"u{random.randint(1, 60)}",
                "created": (start + timedelta(days=random.randint(0, 25))).isoformat(),
                "label": category if random.random() < 0.6 else None,  # ~60% labelled
            })
    rows += random.sample(rows, 6)  # duplicates -> exercises deduplication
    rows.append({"text": "!!!", "district": "Алмалинский", "lat": 43.256, "lon": 76.915,
                 "source": "Threads", "author_id": "u1", "created": start.isoformat(), "label": None})  # junk
    random.shuffle(rows)
    return rows


if __name__ == "__main__":
    data = generate()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        for row in data:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"Bronze: {len(data)} raw records -> {OUT}")
