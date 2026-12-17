# АИС «СтудФест» — программа информационного обеспечения фестиваля художественной самодеятельности студентов

Проект рейтинговой работы № 2 по дисциплине «Проектная деятельность в ИТ».
Автор: Халаджи Виктория Викторовна. Вариант «Х».

## Состав репозитория

| Каталог / файл | Содержание |
|---|---|
| `docs/TZ_GOST_34.602-2020.md` | Техническое задание по ГОСТ 34.602-2020 |
| `docs/WBS.md` | Иерархическая структура работ |
| `docs/requirements.md` | Функциональные и нефункциональные требования, матрица трассируемости |
| `docs/risks.md` | Реестр рисков и матрица рисков |
| `docs/test-plan.md` | План тестирования |
| `docs/diagrams/src/` | Исходники диаграмм: Mermaid (`.mmd`), Graphviz (`.dot`), HTML (IDEF0, BPMN, ИСР, прототипы UI) |
| `docs/diagrams/png/` | Изображения диаграмм |
| `db/schema.sql` | DDL-скрипт PostgreSQL, сгенерированный из модели данных |
| `tools/gen_ddl.py` | Генератор DDL из декларативной модели данных |
| `simulation/entry_queue_sim.py` | Имитационная модель очереди зрителей на входе (AS-IS / TO-BE) |

## Диаграммы

| № | Диаграмма | Файл |
|---|---|---|
| 1 | ИСР (WBS) | `01_wbs.png` |
| 2–3 | IDEF0: A-0 и A0 | `04a_idef0.png`, `04c_idef0_a0.png` |
| 4 | BPMN «Приём и модерация заявок» | `04b_bpmn.png` |
| 5 | UML: компоненты | `05_components.png` |
| 6 | ER-диаграмма | `06_er.png` |
| 7–8 | UML: классы (2 фрагмента) | `07a_class.png`, `07b_class.png` |
| 9 | UML: состояния «Заявка» | `08_state.png` |
| 10 | Матрица рисков | `09_risk.png` |
| 11–12 | UML: последовательности | `11a_seq_submit.png`, `11b_seq_score.png` |
| 13 | UML: деятельность | `12_activity.png` |
| 14–16 | Прототипы интерфейса | `13a_ui.png`, `13b_ui.png`, `13c_ui.png` |
| 17 | UML: развёртывание | `17_deploy.png` |
| 18 | Результаты имитационного моделирования | `19_sim.png` |
| 19 | Диаграмма Ганта | `21_gantt.png` |

## Как воспроизвести артефакты

```bash
python3 tools/gen_ddl.py db/schema.sql          # генерация DDL из модели
python3 simulation/entry_queue_sim.py result.json # имитационное моделирование
```

Диаграммы `.mmd` открываются в любом редакторе с поддержкой Mermaid (в том числе прямо на GitHub), `.dot` — Graphviz (`dot -Tpng file.dot -o file.png`).

## Ветки

Структура веток создана в РР1 по ИСР: `master` (релиз), `develop` (интеграция), `feature/*` (пакеты работ: requirements, tor, design, architecture, database-design, ui-design, testing, deployment и др.).
Материалы РР2 размещены в ветке `feature/design-models` (от `feature/design`) и слиты по цепочке `feature/design-models` → `develop` (pull request #1) → `master` (pull request #2).
