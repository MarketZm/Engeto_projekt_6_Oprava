Tento repozitář obsahuje projekt automatizace testování webové platformy Medevio.cz. Testy jsou vytvořeny v rámci studia na Engeto Akademii.

## Obsah testů
1. **Integrita navigačního menu** – ověří, že hlavní navigační odkazy (`Pacienti`, `Lékaři`, `Ceník`) jsou viditelné a odkazují na správné URL.
2. **Validace kontaktního formuláře** – data-driven test, který ověřuje zobrazení správné chybové hlášky při chybějícím povinném poli (jméno / telefon).
3. **Přechod na stránku Pro lékaře** – ověří, že klik na odkaz `Lékaři` přesměruje na správnou URL a zobrazí klíčové CTA tlačítko.

## Použité technologie
* Python 3.9+
* pytest
* pytest-playwright
* playwright

## Struktura projektu
```
├── conftest.py       # Sdílený fixture pro přijetí cookies (spouští se před každým testem)
├── test_Medevio.py   # Tři automatizované testy
├── requirements.txt  # Závislosti projektu
└── README.md
```

## Instrukce ke spuštění

### 1. Instalace závislostí
```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. Spuštění testů
```bash
pytest test_Medevio.py -v
```

Testy běží ve výchozím headless režimu (bez otevřeného okna prohlížeče). Pro zobrazení prohlížeče přidejte příznak `--headed`:
```bash
pytest test_Medevio.py -v --headed
```
