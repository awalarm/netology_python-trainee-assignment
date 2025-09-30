from typing import List

import aiohttp
import asyncio


async def get_matrix(url: str) -> List[int]:
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, timeout=30) as response:
                response.raise_for_status()
                data = await response.text()

    except aiohttp.ClientError as e:
        raise Exception(f"Ошибка сети: {e}")
    except asyncio.TimeoutError:
        raise Exception("Превышено время ожидания")
    except Exception as e:
        raise Exception(f"Непредвиденная ошибка: {e}")

    matrix = parse_matrix(data)
    n = len(matrix)
    result = []

    top = 0
    bottom = n - 1
    left = 0
    right = n - 1

    while top <= bottom and left <= right:
        # сверху вниз
        for y in range(top, bottom + 1):
            result.append(matrix[y][left])

        # слева направо
        for x in range(left + 1, right + 1):
            result.append(matrix[bottom][x])

        # снизу вверх
        if top != bottom:
            for y in range(bottom - 1, top - 1, -1):
                result.append(matrix[y][right])

        # справа налево
        if right != left:
            for x in range(right - 1, left, -1):
                result.append(matrix[top][x])

        # Сужаем границы
        top += 1
        bottom -= 1
        left += 1
        right -= 1

    return result


def parse_matrix(text: str) -> List[List[int]]:
    cleaned_text = (
        text
        .replace(' ', '')
        .replace('+', '')
        .replace('-', '')
        .split('\n')
    )

    matrix = []
    for line in cleaned_text:
        if line != '':
            cells = line.split('|')
            row_numbers = []
            for cell in cells:
                if cell != '':
                    row_numbers.append(int(cell))
            matrix.append(row_numbers)

    return matrix


SOURCE_URL = 'https://raw.githubusercontent.com/avito-tech/python-trainee-assignment/main/matrix.txt'
TRAVERSAL = [
    10, 50, 90, 130,
    140, 150, 160, 120,
    80, 40, 30, 20,
    60, 100, 110, 70,
]


def test_get_matrix():
    assert asyncio.run(get_matrix(SOURCE_URL)) == TRAVERSAL


test_get_matrix()
