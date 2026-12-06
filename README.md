# Calmind

**Sistema web de orientación sobre bienestar y estrés académico mediante lógica difusa.**

## Descripción del proyecto

Calmind es una aplicación web desarrollada con Django que permite a estudiantes universitarios evaluar aspectos relacionados con el estrés, el descanso y la carga académica.

El sistema procesa las respuestas de un cuestionario de 10 preguntas sobre estrés percibido (PSS-10) y las combina con información sobre descanso y carga académica. Posteriormente, utiliza un sistema de inferencia difusa tipo Mamdani para generar un valor de orientación y clasificar el resultado en tres niveles: básica, moderada o prioritaria.

Calmind tiene una finalidad académica e informativa. Sus resultados no representan un diagnóstico psicológico ni sustituyen la atención de un profesional de la salud mental.

## Objetivo general

Desarrollar una aplicación web que utilice un sistema experto basado en lógica difusa para ofrecer orientación sobre el bienestar y el estrés académico de estudiantes universitarios, a partir de sus respuestas a un cuestionario.

## Funcionalidades principales

- Registro de usuarios.
- Inicio y cierre de sesión.
- Panel personal para consultar el resumen de las evaluaciones.
- Cuestionario de 10 preguntas sobre estrés percibido.
- Registro de información sobre calidad del descanso y carga académica.
- Validación de respuestas obligatorias y valores permitidos.
- Cálculo del puntaje de estrés.
- Procesamiento mediante un sistema de inferencia difusa Mamdani.
- Clasificación del resultado en tres niveles: básica, moderada y prioritaria.
- Visualización de recomendaciones generales.
- Historial de evaluaciones por usuario.
- Protección de páginas privadas mediante autenticación.

## Tecnologías utilizadas

- **Python:** lenguaje de programación.
- **Django:** framework para el desarrollo web.
- **HTML5:** estructura de las páginas.
- **CSS3:** estilos y diseño visual.
- **Bootstrap 5:** diseño adaptable a diferentes dispositivos.
- **JavaScript:** interacciones de la interfaz.
- **NumPy y SciPy:** soporte para operaciones numéricas y científicas.
- **scikit-fuzzy:** implementación del sistema de lógica difusa.
- **SQLite:** base de datos utilizada por la configuración predeterminada de Django.

## Sistema de inferencia difusa

Calmind utiliza un sistema de inferencia difusa tipo **Mamdani**.

### Variables de entrada

| Variable | Rango |
|---|---:|
| Estrés percibido | 0 a 40 |
| Calidad del descanso | 0 a 10 |
| Carga académica | 0 a 10 |

### Variable de salida

| Variable | Rango |
|---|---:|
| Valor de orientación | 0 a 10 |

### Clasificaciones

- **Básica:** nivel de orientación básica.
- **Moderada:** nivel de orientación moderada.
- **Prioritaria:** nivel de orientación prioritaria.

El sistema cuenta con 27 reglas de inferencia que relacionan los niveles de las variables de entrada para obtener un resultado.

## Requisitos

- Python instalado.
- pip.
- Git (opcional, para clonar el repositorio).

## Instalación en Windows

### 1. Clonar el repositorio

```powershell
git clone https://github.com/mdmr13/Calmind.git
```

### 2. Entrar a la carpeta del proyecto

```powershell
cd Calmind
```

### 3. Crear el entorno virtual

```powershell
py -m venv venv
```

### 4. Activar el entorno virtual

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Instalar las dependencias

```powershell
pip install -r requirements.txt
```

### 6. Aplicar las migraciones

```powershell
py manage.py migrate
```

### 7. Crear un superusuario (opcional)

```powershell
py manage.py createsuperuser
```

Este usuario permite acceder al panel de administración de Django.

### 8. Iniciar el servidor

```powershell
py manage.py runserver
```

### 9. Abrir la aplicación

Ingresar desde el navegador a:

http://127.0.0.1:8000/

## Estructura general del proyecto

```text
Calmind/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── web/
│   ├── migrations/
│   ├── templates/
│   │   └── web/
│   │       ├── index.html
│   │       ├── login.html
│   │       ├── registro.html
│   │       ├── panel.html
│   │       ├── cuestionario.html
│   │       ├── recomendaciones.html
│   │       ├── historial.html
│   │       └── aviso.html
│   │
│   ├── admin.py
│   ├── fuzzy_system.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## Consideraciones

- Es necesario ejecutar las migraciones antes de utilizar la aplicación.
- Las evaluaciones se almacenan asociadas al usuario que las realiza.
- Cada usuario puede consultar su propio historial.
- El servidor integrado de Django está destinado al desarrollo y las pruebas, no a producción.
- Los resultados de Calmind son orientativos y no constituyen un diagnóstico clínico.
