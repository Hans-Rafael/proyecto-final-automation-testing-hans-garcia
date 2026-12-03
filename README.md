# Framework de Automatización de Pruebas

[![Pruebas automatizadas](https://github.com/Hans-Rafael/proyecto-final-automation-testing-hans-garcia/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Hans-Rafael/proyecto-final-automation-testing-hans-garcia/actions/workflows/tests.yml)

Trabajo Final Integrador de QA Automation. **Autor:** Hans Garcia

## Propósito
Automatizar pruebas de UI sobre [SauceDemo](https://www.saucedemo.com) y pruebas de API sobre
[JSONPlaceholder](https://jsonplaceholder.typicode.com) y [Restful-Booker](https://restful-booker.herokuapp.com),
con reportes HTML, logs y capturas automáticas ante fallos.

## Tecnologías
Python 3.12 · Pytest · Selenium WebDriver · Requests · pytest-html · Allure · Git y GitHub · GitHub Actions

## Estructura
```text
├── pages/              # Page Objects (una clase por página)
├── tests/
│   ├── ui/             # Pruebas de UI y fixtures (incluye capturas ante fallos)
│   └── api/            # Pruebas de API
├── utils/              # Configuración, driver, cliente HTTP y lectura de datos
├── data/               # Datos de prueba (JSON y CSV)
├── docs/img/           # Capturas usadas en este README
├── reports/            # Reporte HTML y capturas (generados)
├── logs/               # Log de ejecución (generado)
├── .github/workflows/  # Integración continua
├── pytest.ini
└── requirements.txt
```

## Instalación
Requisitos: Python 3.10 o superior y Google Chrome. Selenium Manager descarga el driver automáticamente.

```bash
git clone https://github.com/Hans-Rafael/proyecto-final-automation-testing-hans-garcia.git
cd proyecto-final-automation-testing-hans-garcia
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecución
```bash
pytest                    # todas las pruebas
pytest -m ui              # solo UI
pytest -m api             # solo API
HEADLESS=false pytest -m ui   # ver el navegador (Linux/macOS)
```
En Windows PowerShell: `$env:HEADLESS="false"; pytest -m ui`

## Casos cubiertos
| Área | Escenarios |
|---|---|
| Login | Exitoso, 4 casos negativos (CSV) y logout |
| Catálogo | Ordenamiento por nombre y precio (4 variantes) |
| Compra | Carrito, checkout completo y validación de campo obligatorio |
| API posts | GET, filtro, POST parametrizado, DELETE y error 404 |
| API reservas | Flujo crear → consultar → borrar → verificar, y borrado sin autorización (403) |

## Reportes en línea
Última ejecución publicada en GitHub Pages: https://hans-rafael.github.io/proyecto-final-automation-testing-hans-garcia/

## Capturas

### Reporte HTML (pytest-html)
![Reporte HTML con las pruebas, su estado y duración](docs/img/reporte-html.png)

### Reporte Allure
![Resumen del reporte Allure](docs/img/reporte-allure.png)

### Integración continua en GitHub Actions
![Ejecuciones del workflow en GitHub Actions](docs/img/github-actions.png)

### Captura automática ante un fallo
Ejemplo obtenido **forzando a propósito** el fallo de `test_successful_login` para mostrar la funcionalidad.
![Pantalla capturada automáticamente al fallar una prueba](docs/img/captura-fallo.png)

## Interpretación de los reportes
- **`reports/reporte.html`**: se abre en el navegador. Muestra cada test, su estado (*Passed*, *Failed*,
  *Error*), su duración y, al desplegarlo, los logs. En las pruebas de UI fallidas incluye la captura.
  *Failed* indica que falló la prueba; *Error*, que falló su preparación (fixture).
- **`reports/screenshots/`**: capturas nombradas `<test>_<AAAAMMDD_HHMMSS>.png`.
- **`logs/ejecucion.log`**: fecha, nivel, componente y mensaje de cada paso (clics, peticiones y respuestas).

## Reporte Allure
Cada ejecución de `pytest` deja los resultados en `reports/allure-results/`. Para generar y abrir el reporte
(requiere Java y Node.js):

```bash
npx allure-commandline@2.46.2 serve reports/allure-results
```
Muestra el resumen de resultados, duración, logs y las capturas de las pruebas de UI fallidas.
En GitHub Actions, el artefacto `reportes` incluye la carpeta `allure-report/`; tras descomprimirlo, abrirlo con
`npx allure-commandline@2.46.2 open allure-report`.

## Integración continua
GitHub Actions ejecuta las pruebas en cada *push* y *pull request*. Los reportes y logs se descargan desde
la pestaña **Actions**, en el artefacto `reportes` de cada ejecución.

## Notas
- Cada prueba usa su propio navegador o sesión HTTP, por lo que son independientes.
- Las pruebas dependen de servicios públicos externos; una caída de estos puede provocar fallos.
- JSONPlaceholder simula las escrituras sin persistirlas; por eso el encadenamiento usa Restful-Booker.
- Variables opcionales: `UI_BASE_URL`, `API_BASE_URL`, `BOOKER_BASE_URL`, `HEADLESS`, `TIMEOUT`.
