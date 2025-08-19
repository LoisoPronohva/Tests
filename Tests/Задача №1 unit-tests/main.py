def solve(models: list, available: list, manufacturers: list):
    repair_count = 0
    ssds = []

    for model, is_available in zip(models, available):
        if is_available:
            for manufacturer in manufacturers:
                if manufacturer in model:
                    ssds.append(model)
                    repair_count += 1
                    break

    return ssds, repair_count


import pytest


@pytest.mark.parametrize("models, available, manufacturers, expected_ssds, expected_count", [
    # Тест
    (
            [
                '480 ГБ 2.5" SATA накопитель Kingston A400',
                '500 ГБ 2.5" SATA накопитель Samsung 870 EVO',
                '480 ГБ 2.5" SATA накопитель ADATA SU650',
                '240 ГБ 2.5" SATA накопитель ADATA SU650',
                '250 ГБ 2.5" SATA накопитель Samsung 870 EVO',
                '256 ГБ 2.5" SATA накопитель Apacer AS350 PANTHER',
                '480 ГБ 2.5" SATA накопитель WD Green',
                '500 ГБ 2.5" SATA накопитель WD Red SA500'
            ],
            [1, 1, 1, 1, 0, 1, 1, 0],
            ['Intel', 'Samsung', 'WD'],
            ['500 ГБ 2.5" SATA накопитель Samsung 870 EVO', '480 ГБ 2.5" SATA накопитель WD Green'],
            2
    ),
    #Доступные диски
    (
            ["480 ГБ Samsung", "500 ГБ WD"],
            [0, 0],
            ["Samsung", "WD"],
            [],
            0
    ),
    #Производители
    (
            ["480 ГБ Kingston", "500 ГБ Seagate"],
            [1, 1],
            ["Samsung", "Intel"],
            [],
            0
    ),
    #Подходят
    (
            ["256 ГБ Samsung", "512 ГБ WD"],
            [1, 1],
            ["Samsung", "WD"],
            ["256 ГБ Samsung", "512 ГБ WD"],
            2
    ),
    #Часть
    (
            ["1TB Samsung EVO", "500GB Crucial", "256GB WD Black"],
            [1, 1, 1],
            ["Samsung", "WD"],
            ["1TB Samsung EVO", "256GB WD Black"],
            2
    ),
])
def test_solve(models, available, manufacturers, expected_ssds, expected_count):
    ssds, count = solve(models, available, manufacturers)
    assert ssds == expected_ssds
    assert count == expected_count


if __name__ == '__main__':
    models = [
        '480 ГБ 2.5" SATA накопитель Kingston A400',
        '500 ГБ 2.5" SATA накопитель Samsung 870 EVO',
        '480 ГБ 2.5" SATA накопитель ADATA SU650',
        '240 ГБ 2.5" SATA накопитель ADATA SU650',
        '250 ГБ 2.5" SATA накопитель Samsung 870 EVO',
        '256 ГБ 2.5" SATA накопитель Apacer AS350 PANTHER',
        '480 ГБ 2.5" SATA накопитель WD Green',
        '500 ГБ 2.5" SATA накопитель WD Red SA500'
    ]
    available = [1, 1, 1, 1, 0, 1, 1, 0]
    manufacturers = ['Intel', 'Samsung', 'WD']

    result = solve(models, available, manufacturers)
    assert result == (['500 ГБ 2.5" SATA накопитель Samsung 870 EVO', '480 ГБ 2.5" SATA накопитель WD Green'], 2)
    print("Тест из условия пройден!")