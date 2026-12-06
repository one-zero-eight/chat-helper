import pytest

from src.spam import is_spam


@pytest.mark.parametrize(
    "text",
    [
        "Работа в твоём городе!\nНабираем курьеров в нашу команду!\nДля устройства не обязательно залог! \nТовар: Sk, MeF, AmF\nПиши: @AlisssXx2",
        "Лучший заработок без вложений в твоём городе, платим от 20.000р в день, пиши https://t.me/Arinakarpova8.",
    ],
)
def test_spam_detected(text):
    assert is_spam(text)


@pytest.mark.parametrize(
    "text",
    [
        "Когда будет пересдача по матанализу?",
        "Спасибо, всё получилось",
        "Где сегодня лабораторная, в 108?",
    ],
)
def test_ham_not_flagged(text):
    assert not is_spam(text)
