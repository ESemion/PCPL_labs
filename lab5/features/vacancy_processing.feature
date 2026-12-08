Feature: Vacancy list processing pipeline
  As a data processing module
  I want to filter, format and enrich vacancy titles with salary info
  So that the output contains clean programmer job offers

  Scenario: Remove duplicate professions ignoring case and sort alphabetically
    Given a list of vacancies with duplicates:
      | job-name            |
      | Программист Python  |
      | программист python  |
      | Аналитик данных     |
    When I extract unique sorted professions
    Then the resulting list should be:
      | title               |
      | Аналитик данных     |
      | Программист Python  |

  Scenario: Filter programmer specialties and append Python experience
    Given a list of professions:
      | title               |
      | Аналитик данных     |
      | Программист C#      |
      | Менеджер проектов   |
      | Программист C++     |
    When I filter programmers and add Python experience
    Then the resulting list should be:
      | title                            |
      | Программист C# с опытом Python   |
      | Программист C++ с опытом Python  |

  Scenario: Run full vacancy pipeline with mocked salaries
    Given a list of vacancies with duplicates:
      | job-name             |
      | Программист Java     |
      | программист java     |
      | Системный аналитик   |
    And fixed salaries "165000"
    When I run the full vacancy processing pipeline
    Then the resulting list should be:
      | title                                              |
      | Программист Java с опытом Python, зарплата 165000 руб. |
