import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, mock_open, patch

# Добавляем папку lab5 в пути поиска модулей для запуска из любого каталога
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from vacancy_processor import (
    add_python_experience,
    assign_salaries,
    filter_programmers,
    get_unique_professions,
    load_data,
    process_vacancies,
)


class TestVacancyProcessingTDD(unittest.TestCase):
    """Модульные TDD-тесты функций обработки вакансий."""

    def test_get_unique_professions_case_insensitive_and_sorted(self):
        raw_data = [
            {'job-name': 'Программист Python'},
            {'job-name': 'программист python'},
            {'job-name': 'Аналитик данных'},
            {'job-name': None},
        ]
        result = get_unique_professions(raw_data)
        self.assertEqual(result, ['Аналитик данных', 'Программист Python'])

    def test_filter_programmers(self):
        professions = ['Аналитик данных', 'Программист C#', 'программист Go', 'Менеджер']
        result = filter_programmers(professions)
        self.assertEqual(result, ['Программист C#', 'программист Go'])

    def test_add_python_experience(self):
        programmers = ['Программист C#', 'Программист C++']
        result = add_python_experience(programmers)
        self.assertEqual(
            result,
            ['Программист C# с опытом Python', 'Программист C++ с опытом Python']
        )

    def test_assign_salaries_format_and_range(self):
        professions = ['Программист Python с опытом Python']
        result = assign_salaries(professions)
        self.assertEqual(len(result), 1)
        self.assertTrue(result[0].startswith('Программист Python с опытом Python, зарплата '))
        self.assertTrue(result[0].endswith(' руб.'))
        salary_value = int(result[0].split('зарплата ')[1].split(' руб.')[0])
        self.assertTrue(100000 <= salary_value <= 200000)


class TestVacancyProcessingMocks(unittest.TestCase):
    """Дополнительное задание: тестирование с использованием Mock-объектов."""

    def test_process_vacancies_with_mocked_salary_generator(self):
        raw_data = [
            {'job-name': 'Программист C#'},
            {'job-name': 'программист c#'},
            {'job-name': 'Программист Python'},
            {'job-name': 'Системный администратор'},
        ]
        mock_salary_gen = MagicMock(return_value=iter([145000, 190000]))

        result = process_vacancies(raw_data, salary_gen=mock_salary_gen)

        mock_salary_gen.assert_called_once_with(2, 100000, 200000)
        self.assertEqual(
            result,
            [
                'Программист C# с опытом Python, зарплата 145000 руб.',
                'Программист Python с опытом Python, зарплата 190000 руб.',
            ]
        )

    @patch(
        'builtins.open',
        new_callable=mock_open,
        read_data='[{"job-name": "Программист Rust"}, {"job-name": "Тестировщик"}]'
    )
    def test_load_data_with_mock_open(self, mock_file):
        data = load_data('fake_path.json')
        mock_file.assert_called_once_with('fake_path.json', encoding='utf-8')
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]['job-name'], 'Программист Rust')


if __name__ == '__main__':
    unittest.main()
