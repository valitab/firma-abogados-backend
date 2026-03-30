# ⚖️ Sistema Backend - Firma de Abogados

## Autor

Paola Valeria Burgos Pomacusi

## Descripción

Este proyecto consiste en el desarrollo de un backend para la gestión de una firma de abogados, implementado con Django y Django REST Framework.
El sistema permite administrar clientes, abogados, casos legales, documentos y audiencias, simulando un entorno real de trabajo jurídico.

---

## Objetivo

Desarrollar una API REST que permita la gestión eficiente de información dentro de una firma legal, aplicando buenas prácticas de desarrollo backend.

---

## Tecnologías utilizadas

* Python
* Django
* Django REST Framework
* SQLite
* DBeaver
* Git & GitHub

---

## Estructura del proyecto

```
firma_abogados_backend/
│
├── legal/
├── config/
├── db.sqlite3
├── manage.py
├── requirements.txt
└── .gitignore
```

---

## Modelos implementados

El sistema cuenta con los siguientes modelos:

* **Cliente**
* **Abogado**
* **Caso**
* **Documento**
* **Audiencia**

### Relaciones principales:

* Un cliente puede tener varios casos
* Un abogado puede gestionar varios casos
* Un caso puede tener múltiples documentos y audiencias

---

## Validaciones personalizadas

Se implementaron validaciones como:

* Nombre mínimo de caracteres
* Experiencia no menor a 0 años
* Validación lógica en cierre de casos (fecha obligatoria)

---

## Panel de Administración

Se configuró el panel de administración de Django para gestionar:

* Clientes
* Abogados
* Casos (con filtros y visualización personalizada)

---

## API REST

Se implementaron endpoints utilizando Django REST Framework:

### ViewSets

* `/api/clientes/`
* `/api/abogados/`
* `/api/casos/`

### APIs personalizadas

* Casos por cliente
  `/api/casos/cliente/<id>/`

* Casos abiertos
  `/api/casos/abiertos/`

* Resumen del sistema
  `/api/resumen/`

---

## Instalación y ejecución

### 1. Clonar repositorio

```
git clone https://github.com/valitab/firma-abogados-backend.git
cd firma-abogados-backend
```

---

### 2. Crear entorno virtual

```
python -m venv venv
```

Activar:

* Windows:

```
venv\Scripts\activate
```

---

### 3. Instalar dependencias

```
pip install -r requirements.txt
```

---

### 4. Ejecutar migraciones

```
python manage.py makemigrations
python manage.py migrate
```

---

### 5. Crear superusuario

```
python manage.py createsuperuser
```

---

### 6. Ejecutar servidor

```
python manage.py runserver
```

Acceder en navegador:

```
http://127.0.0.1:8000/
```

---

## Pruebas

Puedes probar los endpoints desde:

* Navegador
* Thunder Client
* Postman

---

## Base de datos

Se utilizó SQLite como base de datos local.
Puede ser visualizada mediante DBeaver para análisis de tablas y relaciones.

---


