import sys
from pathlib import Path
from unittest.mock import MagicMock
from behave import given, when, then

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from vacancy_processor import (
    add_python_experience,
    filter_programmers,
    get_unique_professions,
    process_vacancies,
)


@given('a list of vacancies with duplicates:')
def step_given_vacancies(context):
    context.vacancies = [{'job-name': row['job-name']} for row in context.table]


@given('a list of professions:')
def step_given_professions(context):
    context.professions = [row['title'] for row in context.table]


@given('fixed salaries "{salaries_str}"')
def step_given_fixed_salaries(context, salaries_str):
    salaries = [int(s.strip()) for s in salaries_str.split(',')]
    context.salary_gen = MagicMock(return_value=iter(salaries))


@when('I extract unique sorted professions')
def step_when_extract_unique(context):
    context.result = get_unique_professions(context.vacancies)


@when('I filter programmers and add Python experience')
def step_when_filter_and_enrich(context):
    filtered = filter_programmers(context.professions)
    context.result = add_python_experience(filtered)


@when('I run the full vacancy processing pipeline')
def step_when_run_pipeline(context):
    context.result = process_vacancies(context.vacancies, salary_gen=context.salary_gen)


@then('the resulting list should be:')
def step_then_check_result(context):
    expected = [row['title'] for row in context.table]
    assert context.result == expected, f'Expected {expected}, but got {context.result}'
