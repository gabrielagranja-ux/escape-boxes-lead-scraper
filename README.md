# Escape Boxes Lead Scraper

## Descripción

Proyecto desarrollado en Python para automatizar la identificación de empresas potencialmente interesadas en soluciones de team building y gamificación corporativa.

El sistema utiliza Selenium para navegar por Google Maps, localizar empresas objetivo y recopilar información pública disponible en Internet.

---

## Objetivo

Reducir el tiempo necesario para construir una base de datos inicial de empresas susceptibles de contratar experiencias como:

- The Hive Escape Boxes
- Team Building
- Gamificación corporativa
- Formación experiencial

---

## Tecnologías utilizadas

| Tecnología | Uso |
|------------|-----|
| Python | Lenguaje principal |
| Selenium | Automatización de navegador |
| Google Maps | Fuente de empresas |
| Requests | Descarga de páginas web |
| Pandas | Tratamiento de datos |
| OpenPyXL | Exportación a Excel |

---

## Funcionamiento

### 1. Búsqueda de empresas

El sistema realiza búsquedas en Google Maps utilizando términos previamente definidos:

```python
BUSQUEDAS = [
    "consultora recursos humanos Madrid",
    "team building empresas Madrid",
    "consultora people and culture Madrid",
    "coworking Madrid"
]
```

### 2. Navegación automática

Selenium:

- Abre Google Maps
- Acepta cookies
- Ejecuta scroll automático
- Carga resultados adicionales

### 3. Extracción de información

Para cada empresa se intenta obtener:

- Nombre
- Web corporativa
- Teléfono
- Dirección

### 4. Enriquecimiento

Si existe página web:

- Se visita automáticamente
- Se buscan emails públicos
- Se clasifican los emails encontrados

### 5. Exportación

Los datos se exportan a:

```text
leads_escape_boxes_madrid.csv
leads_escape_boxes_madrid.xlsx
```

---

## Arquitectura

```text
Google Maps
     │
     ▼
Empresas objetivo
     │
     ▼
Web corporativa
     │
     ▼
Emails públicos
     │
     ▼
CSV / Excel
```

---

## Instalación

### Clonar repositorio

```bash
git clone URL_DEL_REPOSITORIO
cd escape-boxes-lead-scraper
```

### Crear entorno virtual

```bash
python -m venv .venv
```

### Activar entorno

Windows:

```bash
.venv\Scripts\activate
```

Git Bash:

```bash
source .venv/Scripts/activate
```

### Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## Ejecución

```bash
python scraper_maps.py
```

---

## Archivos generados

| Archivo | Descripción |
|----------|------------|
| leads_escape_boxes_madrid.csv | Exportación principal |
| leads_escape_boxes_madrid.xlsx | Versión Excel |
| scraper_maps.py | Código fuente |

---

## Aprendizajes técnicos

Durante el desarrollo se trabajó con:

- Selenium WebDriver
- Automatización de Chrome
- Manejo de selectores XPath
- Scraping de páginas web
- Gestión de datos con Pandas
- Exportación de datos estructurados
- Automatización de procesos de captación comercial

---

## Limitaciones

- Dependencia de la estructura HTML de Google Maps.
- Algunas webs no publican emails de contacto.
- Los resultados requieren revisión humana.
- Google puede modificar la interfaz en cualquier momento.

---

## Consideraciones éticas y legales

Este proyecto únicamente recopila información públicamente accesible.

No debe utilizarse para:

- envío masivo de correos electrónicos,
- spam,
- tratamiento automatizado de datos personales sin base legal.

Todos los datos obtenidos deben ser revisados manualmente antes de cualquier acción comercial y utilizarse respetando:

- RGPD (Reglamento General de Protección de Datos)
- LOPDGDD
- LSSI-CE

---

## Futuras mejoras

- Sistema de scoring de leads.
- Integración con CRM.
- Detección de LinkedIn corporativo.
- Clasificación automática de empresas.
- Exportación directa a HubSpot o Airtable.
- Sistema de validación de emails.