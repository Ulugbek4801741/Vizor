# VIZOR

VIZOR is a standalone learning platform for students, teachers, parents, and administrators.

## Initial deployment

This repository is being prepared for deployment on Render. The first release provides a FastAPI backend, health checks, API documentation, and PostgreSQL-backed data models. The web interface and learning modules will be added in staged releases.


## Contact settings

The public contact endpoint is `GET /api/contact`. It returns the configured support phone number and defaults to `+998919797236`.

Administrators can read and update the number with `GET /api/admin/contact` and `PUT /api/admin/contact`. These routes require an authenticated account with the `admin` role. Example request body:

```json
{"phone":"+998919797236"}
```

The current repository contains the FastAPI backend only. The web/admin frontend and existing map UI are not present in this repository, so this backend change does not remove a Telegram field from a UI or produce installable Android/Windows packages yet.
