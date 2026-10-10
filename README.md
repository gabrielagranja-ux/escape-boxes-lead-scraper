# 🚀 Escape Boxes Lead Scraper

> Generación automatizada de leads corporativos mediante Selenium, Google Maps y Python para identificar empresas potencialmente interesadas en actividades de team building, gamificación corporativa y Escape Boxes.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Selenium](https://img.shields.io/badge/Selenium-Automation-green)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-orange)
![Status](https://img.shields.io/badge/Status-Academic%20Prototype-yellow)

---

# 📖 Descripción

Este proyecto ha sido desarrollado como ejercicio práctico de automatización con Python y Selenium.

Su objetivo es reducir el trabajo manual de prospección comercial mediante la identificación automática de empresas potencialmente interesadas en soluciones de team building y experiencias gamificadas para empresas.

El sistema realiza búsquedas en Google Maps, recopila información pública de las empresas encontradas, visita sus páginas web corporativas y trata de localizar direcciones de correo electrónico públicamente accesibles para generar una base de datos estructurada.

---

# 💡 Caso de Uso

Imaginemos una empresa especializada en experiencias gamificadas corporativas como Escape Boxes.

Tradicionalmente, el proceso de captación comercial implica:

- Buscar empresas manualmente.
- Abrir fichas de Google Maps.
- Visitar páginas web una a una.
- Buscar correos electrónicos de contacto.
- Copiar los datos a una hoja Excel.

Este proceso puede requerir varias horas de trabajo.

Con este proyecto:

- La búsqueda se automatiza.
- Los datos se consolidan automáticamente.
- Los resultados se exportan a Excel y CSV.
- El equipo comercial puede dedicar más tiempo a contactar y menos a buscar.

---

# ⚙️ Tecnologías Utilizadas

| Tecnología | Uso |
|------------|-----|
| Python | Lenguaje principal |
| Selenium | Automatización del navegador |
| Google Maps | Fuente inicial de empresas |
| Pandas | Procesamiento de datos |
| OpenPyXL | Exportación a Excel |
| Git | Control de versiones |
| GitHub | Gestión del repositorio |

---

# 🏗 Arquitectura del Proyecto

```text
Google Maps
     │
     ▼
 Selenium
     │
     ▼
 Empresas encontradas
     │
     ▼
 Web corporativa
     │
     ▼
 Extracción de emails públicos
     │
     ▼
 Procesamiento y clasificación
     │
     ▼
 CSV + Excel
```

---

# 🔍 Funcionamiento

## 1. Búsqueda de empresas

El sistema realiza búsquedas en Google Maps utilizando categorías previamente definidas.

Ejemplos:

- Consultoras de Recursos Humanos
- Consultoras de Talento
- People & Culture
- Coworkings
- Empresas de Team Building

---

## 2. Navegación automática

Mediante Selenium:

- Abre Google Maps.
- Realiza la búsqueda.
- Hace scroll sobre los resultados.
- Detecta las fichas disponibles.

---

## 3. Extracción de datos

Para cada empresa se intenta obtener:

- Nombre
- Web corporativa
- Teléfono
- Dirección
- Ciudad

---

## 4. Visita de la web

Si la empresa dispone de página web:

- Se accede automáticamente.
- Se analiza el contenido público.
- Se buscan correos electrónicos visibles.

---

## 5. Clasificación de correos

Los correos encontrados se clasifican automáticamente:

### Genéricos

```text
info@
contacto@
hola@
comercial@
marketing@
rrhh@
```

### Personales

```text
nombre.apellido@
n.apellido@
```

---

## 6. Exportación

Los resultados se exportan automáticamente a:

```text
leads_escape_boxes_madrid.csv
leads_escape_boxes_madrid.xlsx
```

Estos archivos no se suben al repositorio (están en `.gitignore`) porque pueden contener datos de contacto reales. En `examples/leads_ejemplo.csv` hay una muestra ficticia del formato de salida.

---

# 📂 Estructura del Proyecto

```text
escape-boxes-lead-scraper/
│
├── scraper_maps.py
├── README.md
├── requirements.txt
├── .gitignore
│
└── examples/
    └── leads_ejemplo.csv
```

---

# 🚀 Instalación

Clonar repositorio:

```bash
git clone https://github.com/gabrielagranja/escape-boxes-lead-scraper.git
```

Entrar en la carpeta:

```bash
cd escape-boxes-lead-scraper
```

Crear entorno virtual:

```bash
python -m venv .venv
```

Activar entorno:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

# ▶️ Ejecución

```bash
python scraper_maps.py
```

---

# 📊 Resultados de Prueba

Durante las pruebas realizadas se consiguió:

| Métrica | Resultado |
|----------|-----------|
| Empresas detectadas | +100 |
| Categorías analizadas | 4 |
| Tecnologías integradas | 5 |
| Formatos exportados | CSV + XLSX |
| Navegación automatizada | Sí |

*Los resultados pueden variar según los cambios de Google Maps y la disponibilidad de información pública en cada sitio web.*

---

# 🧠 Lecciones Aprendidas

Durante el desarrollo se trabajó con conceptos como:

- Selenium WebDriver
- XPath
- Automatización de navegación web
- Tratamiento de datos con Pandas
- Exportación de datos estructurados
- Git
- GitHub
- Depuración de procesos automatizados
- Gestión de excepciones
- Web Scraping responsable

---

# 🎯 Retrospectiva

## Lo que funcionó

- Automatización de Google Maps.
- Extracción de datos corporativos.
- Exportación automática.
- Clasificación de correos.

## Principales retos

- Cambios dinámicos de Google Maps.
- Elementos cargados mediante JavaScript.
- Detección fiable de fichas únicas.
- Disponibilidad limitada de emails visibles.

## Mejoras futuras (V2)

- Sistema de scoring de leads.
- Integración con CRM.
- Detección automática de formularios de contacto.
- Exportación a Mailchimp.
- Segmentación por sector.
- Dashboard de métricas.

---

# ⚖️ Consideraciones Éticas y Legales

Este proyecto ha sido desarrollado con fines formativos y de aprendizaje técnico.

La aplicación:

✅ Utiliza únicamente información públicamente accesible.

✅ No accede a áreas privadas o autenticadas.

✅ No evade mecanismos de seguridad.

✅ No realiza ataques ni explotación de vulnerabilidades.

No obstante, cualquier uso posterior de los datos obtenidos deberá cumplir con:

- Reglamento General de Protección de Datos (RGPD)
- Ley Orgánica de Protección de Datos (LOPDGDD)
- Ley de Servicios de la Sociedad de la Información (LSSI-CE)
- Políticas de uso de las plataformas consultadas

Los resultados generados deben considerarse una ayuda para la investigación comercial y requieren siempre revisión humana antes de cualquier acción comercial.

---

# 📌 Estado del Proyecto

Versión actual:

```text
v1.0 - Prototipo funcional
```

Características implementadas:

- Búsqueda automática en Google Maps.
- Extracción de información corporativa.
- Procesamiento de datos.
- Exportación a CSV.
- Exportación a Excel.

---

# 👨‍💻 Autor

Gabriela Granja

Proyecto académico desarrollado para la práctica de automatización web con Python y Selenium.
