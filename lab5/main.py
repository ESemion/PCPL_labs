from pathlib import Path
from vacancy_processor import load_data, process_vacancies


def main():
    json_path = Path(__file__).resolve().parent.parent / 'lab5-4' / 'data_light.json'
    if json_path.exists():
        data = load_data(json_path)
    else:
        data = [
            {'job-name': 'Программист C#'},
            {'job-name': 'программист c#'},
            {'job-name': 'Программист Python'},
            {'job-name': 'Аналитик данных'},
        ]

    for line in process_vacancies(data):
        print(line)


if __name__ == '__main__':
    main()
