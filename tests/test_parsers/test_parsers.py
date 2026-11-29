import pytest


from reservoirs.models import Reservoir
from services.parsers import EbvuDocxParser, RushydroParser


@pytest.mark.parametrize(
    'name',
    [
        'Богучанская',
        'Братская',
        'Бурейская',
        'Вилюйская',
        'Волжская',
        'Воткинская',
        'Жигулевская',
        'Зейская',
        'Ирганайская',
        'Иркутская',
        'Камская',
        'Колымская',
        'Майнская',
        'Нижегородская',
        'Нижне-Бурейская',
        'Нижнекамская',
        'Новосибирская',
        'Рыбинская',
        'Саратовская',
        'Саяно-Шушенская',
        'Угличская',
        'Усть-Илимская',
        'Усть-Среднеканская',
        'Чебоксарская',
        'Чиркейская',
    ]
)
def test_rushydro_parser(name, rushydro_informer):
    reservoir = Reservoir(station_name=name, name=name)
    parser = RushydroParser()
    assert parser.parse(page=rushydro_informer, reservoir=reservoir)


def test_ebvu_get_columns_shuffled():
    header = [
        'Приток\nбок/общий,\nкуб.м/сек',
        'Наименование водохранилища',
        'Холостой сброс, куб.м/сек',
        'УВБ, м\nБС',
        'УНБ, м БС',
        'Сброс, куб.м/сек',
        'Свободная емкость, %',
    ]
    assert EbvuDocxParser.get_columns(header) == {
        'inflow': 0,
        'name': 1,
        'spillway': 2,
        'level': 3,
        'outflow': 5,
    }
