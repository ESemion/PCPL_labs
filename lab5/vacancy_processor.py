import json
import random


def default_salary_generator(count, begin=100000, end=200000):
    """Генератор случайных зарплат (из задачи gen_random ЛР 3-4)."""
    for _ in range(count):
        yield random.randint(begin, end)


def load_data(filepath):
    """Загрузка списка вакансий из JSON-файла (изолированный ввод-вывод)."""
    with open(filepath, encoding='utf-8') as f:
        return json.load(f)


def get_unique_professions(vacancies):
    """Извлечение уникальных профессий без учёта регистра с сортировкой (f1)."""
    seen = set()
    unique_titles = []
    for item in vacancies:
        title = item.get('job-name')
        if title is not None:
            lower_title = title.lower()
            if lower_title not in seen:
                seen.add(lower_title)
                unique_titles.append(title)
    return sorted(unique_titles, key=str.lower)


def filter_programmers(professions):
    """Фильтрация специальностей, начинающихся со слова 'программист' (f2)."""
    return list(filter(lambda x: x.lower().startswith('программист'), professions))


def add_python_experience(professions):
    """Добавление строки 'с опытом Python' к каждой специальности (f3)."""
    return list(map(lambda x: f'{x} с опытом Python', professions))


def assign_salaries(professions, salary_gen=default_salary_generator):
    """Формирование итоговых строк с зарплатой (поддерживает подмену генератора для Mock)."""
    salaries = salary_gen(len(professions), 100000, 200000)
    return [f'{job}, зарплата {salary} руб.' for job, salary in zip(professions, salaries)]


def process_vacancies(vacancies, salary_gen=default_salary_generator):
    """Полный конвейер обработки вакансий без побочных эффектов вывода."""
    step1 = get_unique_professions(vacancies)
    step2 = filter_programmers(step1)
    step3 = add_python_experience(step2)
    return assign_salaries(step3, salary_gen=salary_gen)
