# Punto 13 — Correcciones de vulnerabilidades y validación

Evidencia de validación: `reports/zap/api-before/` (antes) y `reports/zap/api-after/` (después). Escaneo OWASP ZAP en modo API sobre las 33 rutas publicadas por el gateway.

| No. | Hallazgo (severidad) | Control aplicado | Antes | Después | Estado |
| --- | --- | --- | ---: | ---: | --- |
| 1 | Respuestas 500 en `/api/v1/roles` (bajo) | Credenciales de PocketBase corregidas y servicio reconectado; el error ya no es 500 | 25 | 0 | Resuelto |
| 2 | Cabecera `X-Content-Type-Options` ausente (bajo) | Middleware en el gateway que agrega `nosniff` | 2 | 0 | Resuelto |
| 3 | Cabecera `Cross-Origin-Resource-Policy` ausente (bajo) | Middleware en el gateway con `cross-origin` | 2 | 0 | Resuelto |

Resultado del re-escaneo: 0 alertas altas, 0 medias y 0 bajas.

## Pendientes de severidad alta y media

Estos hallazgos vienen de la revisión manual del código y no de ZAP. Siguen abiertos.

| No. | Hallazgo | Severidad | Control actual | Pendiente |
| --- | --- | --- | --- | --- |
| 4 | Credenciales de superusuario de PocketBase y `SECRET_KEY` compartidos en el chat | Alta | Están solo en `.env`, que Git ignora | Rotar la contraseña del superusuario y el `SECRET_KEY` |
| 5 | El registro revela si un correo ya tiene cuenta | Media | Ninguno | Límite de intentos por IP y mensaje genérico |
| 6 | El registro no verifica el correo | Media | Dominio institucional para estudiantes y docentes, rol Invitado por defecto | Enlace de verificación por correo |

---

# Punto 14 — Logs de aplicación y de seguridad

## a) Logs de aplicación (funcionalidades críticas)

| Servicio | Evento | Cuándo se registra | Campos principales | Estado |
| --- | --- | --- | --- | --- |
| reservation-service | `reservation.created` | Se crea una reserva | reservation_id, laboratory_id, requested_by, status | Implementado |
| reservation-service | `reservation.cancelled` | Se cancela una reserva | reservation_id, laboratory_id, cancelled_by, requested_by | Implementado |
| inventory-service | Préstamos y movimientos de equipos | — | — | Pendiente |
| role-service | Cambios de roles | — | — | Pendiente |
| supply-reservation-service | Reservas de insumos | — | — | Pendiente |

## b) Logs de usuario y seguridad (auth-service)

| Evento | Cuándo se registra | Resultado |
| --- | --- | --- |
| `auth.login.succeeded` | Login correcto | success |
| `auth.login.failed` | Contraseña incorrecta o cuenta no reconocida | failed |
| `auth.account.locked` | Tercer intento fallido, cuenta bloqueada | failed |
| `auth.account.unlocked` | Desbloqueo por administrador | success |
| `auth.password.changed` | Cambio de contraseña propio | success |
| `auth.password.reset` | Reinicio de credenciales por administrador | success |
| `auth.session.revoked` | Cierre de sesión o de todas las sesiones | success |
| `auth.account.registered` | Registro de cuenta nueva | success |
| `auth.captcha.failed` | reCAPTCHA rechazado | failed |
| `auth.captcha.unavailable` | reCAPTCHA no disponible | failed |
| `auth.sso_login.succeeded` / `blocked` | Login institucional | success / failed |
| `user.deactivated` | Baja de usuario | success |

Estos eventos se guardan en `security_audit_event` de PocketBase y se muestran al rol OSI en `/app/seguridad`. Por consola salen en JSON con `timestamp`, `level`, `service`, `action`, `actor_email`, `result` y `reason`. Ninguno incluye campos de contraseña; una prueba automatizada verifica que los eventos de seguridad no tengan claves relacionadas con contraseñas.
