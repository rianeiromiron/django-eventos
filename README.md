# Eventos

A Django app for managing event registrations and attendance confirmation,
built with a reactive UI powered by HTMX and Tailwind CSS (no full page
reloads on confirmation).

## Model

`Asistente` (Attendee):

| Field        | Type          | Notes                     |
|--------------|---------------|----------------------------|
| `nombre`     | `CharField`   | Attendee's name            |
| `email`      | `CharField`   | Attendee's email           |
| `confirmado` | `BooleanField`| Attendance confirmed, defaults to `False` |

## Views

- `registro_evento` (`GET`) — renders the full registration page listing all attendees.
- `confirmar_asistencia` (`POST`) — HTMX endpoint that marks a given attendee as confirmed and returns only the updated button fragment (no full page render).

## Templates

- `registro.html` — main page, extends the shared `blog_estatico/base.html` layout, styled with Tailwind CSS. Lists all attendees and includes the confirmation button/badge fragment for each.
- `fragmento_boton.html` — the swappable HTMX fragment: shows a "Confirm attendance" button for unconfirmed attendees, or a confirmed badge otherwise.

## Routes

| URL                     | View                  | Name                  |
|--------------------------|-----------------------|------------------------|
| `/eventos/`               | `registro_evento`     | `registro_evento`      |
| `/eventos/confirmar/<pk>/`| `confirmar_asistencia`| `confirmar_asistencia` |

## Admin

`Asistente` is registered in the Django admin with `list_display = ('nombre', 'email', 'confirmado')`.

## Setup

This app is part of the `django_mastery` Django project. From the project root:

```bash
python manage.py migrate eventos
python manage.py runserver
```

Then visit `/eventos/` to see the registration page.
