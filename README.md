# Math CLI & API

Acest proiect oferă o interfață de linie de comandă (CLI) și o API web (FastAPI) pentru operații matematice de bază: putere, Fibonacci și factorial. Include validare input, cache, logare în baza de date și testare automată.

## Cerințe
- Python 3.10+
- FastAPI
- pydantic
- uvicorn
- click
- flake8
- pytest
- requests
- anyio

Instalează dependențele cu:
```
pip install -r requirement.txt
```

## Utilizare CLI
Rulează comenzile din directorul proiectului:
```
python -m app.cli pow --x 2 --y 8
python -m app.cli fibonacci --n 10
python -m app.cli factorial --n 6
```

## Utilizare API
Pornește serverul FastAPI:
```
python -m uvicorn main:app --reload
```
Accesează documentația interactivă:
```
http://127.0.0.1:8000/docs
```

### Endpoint-uri API
- `POST /pow` cu JSON:
  ```json
  { "x": 2, "y": 8 }
  ```
- `POST /fibonacci` cu JSON:
  ```json
  { "n": 10 }
  ```
- `POST /factorial` cu JSON:
  ```json
  { "n": 6 }
  ```

### Răspuns API
Fiecare endpoint returnează direct rezultatul calculului (număr):
- `/pow` → `16`
- `/fibonacci` → `55`
- `/factorial` → `720`

### Exemplu folosire rapidă din Swagger UI
1. Accesează `/docs` în browser.
2. Selectează endpoint-ul dorit (`/pow`, `/fibonacci`, `/factorial`).
3. Completează doar numerele necesare și apasă "Execute".
4. Vezi rezultatul direct în răspuns.

## Testare
Rulează testele cu:
```
pytest
```

## Linting
Verifică stilul codului cu:
```
python -m flake8 app cli.py main.py
```

## Structură proiect
- `app/cli.py` - CLI pentru operații matematice
- `app/api.py` - API FastAPI
- `app/models.py` - Validare input cu Pydantic
- `app/database.py` - Logare operații
- `app/cache.py` - Cache rezultate
- `main.py` - Pornire server API
- `test_cli.py` - Teste automate

---

## Probleme cunoscute

Dacă primești o eroare de tip:
```
TypeError: ForwardRef._evaluate() missing 1 required keyword-only argument: 'recursive_guard'
```
la instalarea dependențelor din `requirement.txt`, rezolvă cu:
```
pip install --pre pydantic --upgrade
```
