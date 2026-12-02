# SPDX-License-Identifier: Apache-2.0
import pandas as pd
import pytest

from classifier import LOW_CONFIDENCE, predict_one, to_gold, train_classifier

TOY = {
    "Дороги": ["Огромная яма на дороге", "Разбитый асфальт на улице", "Сломан светофор на перекрёстке", "Нет разметки на дороге"],
    "Мусор": ["Мусорные баки переполнены", "Свалка во дворе", "Мусор не вывозят неделю", "Стихийная свалка у реки"],
    "Освещение": ["Не горят фонари на улице", "Тёмный двор, нет освещения", "Перегорели фонари у школы", "Сломаны фонари на переходе"],
}


def _silver():
    rows = [{"text": t, "label": cat} for cat, texts in TOY.items() for t in texts]
    return pd.DataFrame(rows)


def test_train_returns_model_and_accuracy():
    model, accuracy = train_classifier(_silver())
    assert set(model.classes_) == set(TOY)
    assert 0.0 <= accuracy <= 1.0


def test_to_gold_adds_category_and_confidence():
    silver = _silver()
    model, _ = train_classifier(silver)
    gold = to_gold(silver, model)
    assert len(gold) == len(silver)
    assert gold["confidence"].between(0, 1).all()
    assert set(gold["category"]) <= set(TOY)


def test_predict_one_on_new_text():
    model, _ = train_classifier(_silver())
    category, confidence = predict_one(model, "Огромная яма на дороге у дома")
    assert category == "Дороги"
    assert confidence > LOW_CONFIDENCE


def test_training_requires_two_categories():
    one_class = pd.DataFrame({"text": ["Яма на дороге"] * 3, "label": ["Дороги"] * 3})
    with pytest.raises(ValueError):
        train_classifier(one_class)
