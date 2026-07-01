# План проекта voice-diag

## Идея

Объективное измерение качества голоса с помощью Praat для отслеживания изменений в течение дня и выявления факторов, влияющих на голос.

## Архитектура

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│  CLI (Python) │────▶│  Praat Script │────▶│  CSV Report  │
│  record      │     │  voice_analyzer│     │              │
│  analyze     │     │  .praat       │     │  sessions/*  │
│  compare     │     └──────────────┘     │  .csv        │
│  list        │                          └─────────────┘
│  plot        │
└─────────────┘
       │
       ▼
┌──────────────┐
│  Config TOML │
│  ~/.config/  │
│  voice-diag/ │
└──────────────┘
```

## Формат тестовой записи

- 5 нот: до-ре-ми-фа-соль **большой октавы** (C2-G2, 65–98 Hz)
- 3 гласных: **У, А, И**
- Каждый звук: ~2 секунды, пауза между звуками ~0.5 сек
- Последовательность: C2_У, C2_А, C2_И, D2_У, D2_А, D2_И, ..., G2_И
- Всего 15 звуков, ~40 секунд записи

## Измеряемые параметры

| Параметр | Метод в Praat | Что показывает |
|---|---|---|
| **Spectral slope** | To Ltas → Get slope | Глубина/бас (главный параметр) |
| **CPPS** | To PowerCepstrogram → Get CPPS | Общее качество голоса (стандарт ASHA) |
| **HNR** | To Harmonicity (cc) → Get mean | Соотношение сигнал/шум |
| **Pitch (F0)** | To Pitch → Get mean | Частота основного тона |
| **Jitter** | To PointProcess → Get jitter (local) | Стабильность частоты (усталость) |
| **Shimmer** | To PointProcess → Get shimmer (local) | Стабильность амплитуды (усталость) |

## Структура файлов проекта

```
/projects/audio/voice-diag/
├── README.md
├── PLAN.md
├── .gitignore
├── pyproject.toml
├── install.sh
├── uninstall.sh
├── voice_analyzer.praat        # основной скрипт
├── voice_diag/                 # Python-пакет
│   ├── __init__.py
│   ├── config.py               # загрузка TOML-конфига
│   ├── templates/
│   │   └── config.toml         # шаблон конфигурации
│   ├── cli.py                  # точка входа argparse
│   ├── analyze.py              # запуск Praat, парсинг CSV
│   ├── compare.py              # дельты и цветная таблица
│   ├── plot.py                 # Plotly-визуализация трендов
│   └── models.py               # dataclass'ы
├── scripts/
│   └── generate_sample.py      # генерация тестового WAV
├── docs/
│   └── usage.md                # документация
├── sessions/                   # WAV + TextGrid файлы
└── reports/                    # CSV отчёты
```

## План реализации

1. ✅ README.md, PLAN.md, .gitignore (начальные)
2. ✅ pyproject.toml (setuptools, entry point voice-diag)
3. ✅ voice_diag/__init__.py (пустой)
4. ✅ voice_diag/templates/config.toml (шаблон)
5. ✅ voice_diag/config.py (load_config)
6. ✅ voice_diag/models.py (Metrics, Segment, Session)
7. ✅ voice_analyzer.praat (акустический анализ)
8. ✅ voice_diag/analyze.py (Praat subprocess + CSV)
9. ✅ voice_diag/compare.py (дельты, таблица)
10. ✅ voice_diag/cli.py (argparse, 4 команды)
11. ✅ scripts/generate_sample.py (тестовый WAV)
12. ✅ docs/usage.md (документация)
13. ✅ install.sh / uninstall.sh (установка)
14. ✅ Тестирование (генерация, анализ, сравнение)
15. ✅ voice_diag/plot.py (Plotly-визуализация трендов)
