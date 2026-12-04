# Informe detallado de seguridad — LabConnect

Fecha de elaboración: 03/12/2026
Alcance: puntos 12, 13 y 14 del trabajo de seguridad, matrices de riesgos e incidentes, registro de usuarios y cuenta de auditoría OSI.

---

## 1. Resumen ejecutivo

| Punto | Estado | Evidencia principal |
| --- | --- | --- |
| 12. Escaneo de vulnerabilidades con OWASP ZAP | Realizado (modo API sobre el gateway) | `reports/zap/api-before/`, `reports/zap/api-after/` |
| 13. Corrección de vulnerabilidades y re-escaneo | Parcial: 3 de 3 hallazgos de ZAP resueltos; 3 pendientes de severidad alta y media | `reports/security/13_14_correcciones_y_logs.md`, pestaña "Correcciones ZAP" |
| 14. Logs de aplicación y de seguridad | Implementado: 13 tipos de evento de seguridad, 2 de aplicación | Sección 5 de este informe, pestaña "Seguridad" |
| Matriz de riesgos y registro de incidentes | Implementado en Excel y en la app | `reports/security/*.xlsx`, pestaña "Matriz y registro" |
| Registro de usuarios con reglas de correo | Implementado y probado por API y pruebas automatizadas | Sección 6 |
| Auditoría OSI | Cuenta creada en PocketBase; falta verificar el login en el navegador | Sección 7 |

Pruebas automatizadas al cierre:
- auth-service: **124 pasan, 0 fallan**.
- reservation-service: **105 pasan, 18 fallan**. Esas 18 fallas ya existían antes de los cambios de esta sesión y no son de seguridad: el esquema `LabScheduleResponse` exige campos que los datos de prueba no traen.
- Frontend: lint y build de producción pasan. **No se probó en navegador** porque la herramienta de navegador no estuvo disponible.

---

## 2. Punto 12 — Escaneo con OWASP ZAP

### 2.1 Qué se escaneó

- **Herramienta:** OWASP ZAP, imagen oficial `ghcr.io/zaproxy/zaproxy:stable`, ejecutada en Docker.
- **Objetivo:** gateway local `http://localhost:8000` (contenedor `api-gateway`).
- **Modo:** escaneo de API (`zap-api-scan.py`) con la especificación OpenAPI del gateway, `http://localhost:8000/openapi.json`.
- **Rutas evaluadas:** 33 rutas publicadas por el gateway.
- **Script:** `scripts/run_zap_scan.sh` con `SCAN_MODE=api`. Usa `scripts/summarize_zap_report.py` para generar el resumen por severidad.

### 2.2 Por qué no se usó solo el baseline

Se corrió primero el escaneo baseline. Solo encontró **2 endpoints** y el 100 % de las respuestas fueron 4xx. Ese reporte no sirve como evidencia de seguridad, porque casi no recorrió la aplicación. Por eso se hizo el escaneo de API, que sí recorre las rutas declaradas.

### 2.3 Resultados

| Hallazgo | Severidad ZAP | Antes | Después |
| --- | --- | ---: | ---: |
| Respuestas 500 del servidor en `/api/v1/roles` | Baja | 25 instancias | 0 |
| Cabecera `X-Content-Type-Options` ausente | Baja | 2 | 0 |
| Cabecera `Cross-Origin-Resource-Policy` ausente | Baja | 2 | 0 |
| Alertas altas | — | 0 | 0 |
| Alertas medias | — | 0 | 0 |

Alertas informativas sin cambio: "Storable and Cacheable Content" (5 instancias) y "Non-Storable Content" (5). Son observaciones de caché, no vulnerabilidades. El conteo de respuestas 4xx subió de 393 a 418 porque el escáner envía entradas inválidas a propósito; ese aumento es esperado.

### 2.4 Qué no cubre este escaneo

- No hay escaneo autenticado: ZAP no entró con una cuenta válida.
- Solo se escaneó el gateway. Los servicios internos (`auth-service`, `role-service`) no están publicados en el host y no se escanearon directamente.
- No se hizo escaneo activo contra PocketBase remoto ni contra entornos de otras personas.

---

## 3. Punto 13 — Correcciones y validación

### 3.1 Hallazgos de ZAP corregidos

**Hallazgo 1 — Errores 500 en `/api/v1/roles`.**
- Causa: las credenciales de superusuario de PocketBase en `.env` eran inválidas. El servicio de roles fallaba al autenticarse y devolvía 500.
- Corrección: se restauraron credenciales válidas en `.env` y se recrearon los servicios con `docker-compose up -d`.
- Validación: el endpoint responde 401 sin token, en lugar de 500. En el re-escaneo no quedó ningún 500.

**Hallazgo 2 — Cabecera `X-Content-Type-Options` ausente.**
- Corrección: middleware en `api-gateway/app/main.py` que agrega `X-Content-Type-Options: nosniff` a todas las respuestas.
- Validación: la cabecera aparece en `/health` y en las respuestas reenviadas a `/api/v1/roles`.

**Hallazgo 3 — Cabecera `Cross-Origin-Resource-Policy` ausente.**
- Corrección: el mismo middleware agrega `Cross-Origin-Resource-Policy: cross-origin`.
- Decisión: se usó `cross-origin` y no `same-origin`, porque el frontend consume la API desde otro origen y `same-origin` podría bloquear recursos cargados entre orígenes.

### 3.2 Hallazgos pendientes de severidad alta y media

Estos no se corrigieron todavía. Son hallazgos de revisión manual del código, no de ZAP.

| No. | Hallazgo | Severidad | Control actual | Qué falta |
| --- | --- | --- | --- | --- |
| 4 | Credenciales de superusuario de PocketBase y `SECRET_KEY` compartidos en el chat | Alta | Están solo en `.env`, que Git ignora | Rotar la contraseña del superusuario y el `SECRET_KEY`. Al cambiar el `SECRET_KEY` se cierran todas las sesiones activas |
| 5 | El registro revela si un correo ya tiene cuenta | Media | Ninguno | Límite de intentos por IP y mensaje genérico |
| 6 | El registro no verifica que el correo sea del solicitante | Media | Dominio institucional para estudiantes y docentes; rol Invitado por defecto | Enlace de verificación por correo |

---

## 4. Matriz de riesgos y registro de incidentes

### 4.1 Archivos

- `reports/security/Matriz de Riesgos SI - LabConnect.xlsx`: copia de la plantilla "U3 MatrizRiesgos SI UCB Est" con 9 riesgos.
- `reports/security/Registro de Incidentes SI - LabConnect.xlsx`: copia de la plantilla "SIS 321 U3 Análisis de Incidentes y registro" con 7 incidentes.

Ambos mantienen el título, las columnas, los colores y las hojas originales.

### 4.2 Escalas usadas

**Matriz de riesgos** (hoja MatrizCalor de la plantilla):

| Rango de riesgo (P × I) | Nivel | Tratamiento |
| --- | --- | --- |
| 1 a 4 | Bajo | Aceptar |
| 5 a 9 | Moderado | Reducir |
| 10 a 16 | Alto | Evitar, compartir o reducir |
| 20 a 25 | Extremo | Atención inmediata |

**Clasificación de incidentes** (imagen "Clasificación de incidentes de SI"):

| Urgencia \ Impacto | Alto | Medio | Bajo |
| --- | --- | --- | --- |
| Alta | Crítico | Crítico | Moderado |
| Media | Crítico | Moderado | Leve |
| Baja | Moderado | Leve | Leve |

### 4.3 Riesgos registrados

| No. | Activo | Riesgo | P | I | Inherente | Nivel | Residual | Nivel residual |
| ---: | --- | --- | ---: | ---: | ---: | --- | ---: | --- |
| 1 | API Gateway | Cabeceras de seguridad faltantes | 3 | 2 | 6 | Moderado | 1 | Bajo |
| 2 | role-service | Errores 500 por credenciales inválidas | 4 | 2 | 8 | Moderado | 2 | Bajo |
| 3 | Plataforma de usuarios | Credenciales compartidas en el chat | 3 | 5 | 15 | Alto | 10 | Alto |
| 4 | Plataforma de usuarios | Enumeración de cuentas en el registro | 4 | 3 | 12 | Alto | 12 | Alto |
| 5 | Plataforma de usuarios | Registro sin verificación de correo | 4 | 3 | 12 | Alto | 6 | Moderado |
| 6 | Plataforma de usuarios | Tipo de usuario declarado por el solicitante | 3 | 2 | 6 | Moderado | 2 | Bajo |
| 7 | auth-service | Falta de pistas de auditoría | 3 | 4 | 12 | Alto | 3 | Bajo |
| 8 | Reservas | Falta de trazabilidad de reservas | 3 | 3 | 9 | Moderado | 4 | Bajo |
| 9 | Inventario, roles, insumos | Falta de trazabilidad en operaciones críticas | 3 | 3 | 9 | Moderado | 9 | Moderado |

Los riesgos 3, 4 y 5 quedan altos o moderados porque sus controles están pendientes. Eso se dice en la matriz; no se ocultó.

### 4.4 Incidentes registrados

| No. | Descripción | Ocurrencia | Solución | Impacto | Urgencia | Criticidad |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | Errores 500 en `/api/v1/roles` | 02/12/2026 | 03/12/2026 | Medio | Media | Moderado |
| 2 | Cabecera `X-Content-Type-Options` ausente | 02/12/2026 | 03/12/2026 | Bajo | Baja | Leve |
| 3 | Cabecera `Cross-Origin-Resource-Policy` ausente | 02/12/2026 | 03/12/2026 | Bajo | Baja | Leve |
| 4 | Credenciales compartidas en el chat | 02/12/2026 | Pendiente | Alto | Alta | Crítico |
| 5 | Credenciales de PocketBase rechazadas; servicios sin conexión | 03/12/2026 | 03/12/2026 | Alto | Alta | Crítico |
| 6 | Registro revela cuentas existentes | 02/12/2026 | Pendiente | Medio | Media | Moderado |
| 7 | Registro sin verificación de correo | 02/12/2026 | Pendiente | Medio | Media | Moderado |

Nota: en el ejemplo de tu plantilla, la fila 5 (impacto Medio, urgencia Alta) aparece como "Moderado", pero la imagen de clasificación marca esa combinación como Crítico. Usé la imagen. Ningún incidente de este registro tiene esa combinación.

### 4.5 Dónde se usan en la app

Ruta: **Seguridad → Matriz y registro**.
- **Matriz de riesgos:** formulario para agregar, editar y eliminar. Calcula el riesgo inherente y residual con P × I y muestra el nivel. Botón **Exportar CSV**.
- **Registro de incidentes:** muestra la matriz de clasificación arriba. Calcula la criticidad con la tabla de la sección 4.2. Botón **Exportar CSV**.

**Persistencia:** los registros se guardan en la base de datos (PocketBase, colecciones `risk_matrix_entry` e `incident_register_entry`) mediante los endpoints `/v1/security/risk-matrix` y `/v1/security/incident-register`. Se ven desde cualquier computadora. Consultar exige `consultar_matriz_riesgos` o `consultar_incidentes_seguridad`; crear, editar y eliminar exige `gestionar_matriz_riesgos` o `registrar_incidentes_seguridad`. Los niveles y la criticidad los calcula el servidor, y cada escritura queda en la auditoría de seguridad con el correo de quien la hizo.

---

## 5. Punto 14 — Logs de aplicación y de seguridad

### 5.1 Formato de cada línea de log

Todos los logs de los servicios salen por consola en JSON, una línea por evento:

```json
{"timestamp": "2026-12-03T20:52:30+00:00", "level": "INFO", "service": "auth-service", "logger": "labconnect.security", "message": "auth.login.succeeded", "action": "auth.login.succeeded", "actor_email": "usuario@ucb.edu.bo", "actor_id": "abc123", "result": "success", "target_type": "", "target_id": "", "reason": ""}
```

Campos comunes: `timestamp`, `level`, `service`, `logger`, `message`. Los eventos de seguridad agregan `action`, `actor_email`, `actor_id`, `result`, `target_type`, `target_id` y `reason`. Los eventos de aplicación agregan los campos propios de cada evento.

Los logs **nunca incluyen contraseñas**. Hay una prueba automatizada que verifica que los eventos de seguridad no tengan claves relacionadas con contraseñas.

### 5.2 Logs de seguridad y usuario (auth-service)

| Evento | Cuándo | Resultado | Motivo registrado |
| --- | --- | --- | --- |
| `auth.login.succeeded` | Login correcto | success | — |
| `auth.login.failed` | Contraseña incorrecta o cuenta no reconocida | failed | `invalid_credentials` |
| `auth.account.locked` | Tercer intento fallido; la cuenta queda bloqueada | failed | `three_failed_logins` |
| `auth.account.unlocked` | Un administrador desbloquea la cuenta | success | — |
| `auth.password.changed` | El usuario cambia su propia contraseña | success | — |
| `auth.password.reset` | Un administrador reinicia las credenciales | success | — |
| `auth.session.revoked` | Cierre de sesión o de todas las sesiones | success | — |
| `auth.account.registered` | Registro de cuenta nueva | success | — |
| `auth.captcha.failed` | reCAPTCHA rechazado | failed | `challenge_rejected` |
| `auth.captcha.unavailable` | reCAPTCHA no disponible | failed | `verification_unavailable` |
| `auth.sso_login.succeeded` | Login institucional correcto | success | — |
| `auth.sso_login.blocked` | Login institucional bloqueado por cuenta bloqueada | failed | `account_locked` |
| `user.deactivated` | Un administrador da de baja una cuenta | success | — |

**Dónde se guardan:**
1. En consola, como JSON, para revisión técnica (`docker logs auth-service`).
2. En PocketBase, en la colección `security_audit_event`. Si PocketBase no responde, el evento sigue saliendo por consola.

**Quién lo ve:** el rol **OSI - Auditor de Seguridad** consulta los eventos en **Seguridad → Actividad del sistema**, mediante `/v1/security/audit-events`, que exige el permiso `consultar_auditoria_seguridad`. Un usuario sin ese permiso recibe 403.

**Estado actual:** en la sesión en curso, el contador de eventos de seguridad en consola es 0 desde el último reinicio de auth-service. Se va llenando conforme alguien hace login, registro o cambios. Eso es el comportamiento esperado.

### 5.3 Logs de aplicación (funcionalidades críticas)

| Servicio | Evento | Cuándo | Campos |
| --- | --- | --- | --- |
| reservation-service | `reservation.created` | Se crea una reserva | `reservation_id`, `laboratory_id`, `requested_by`, `status` |
| reservation-service | `reservation.cancelled` | Se cancela una reserva | `reservation_id`, `laboratory_id`, `cancelled_by`, `requested_by` |

**Pendientes de logs de aplicación:**
- inventory-service: préstamos y movimientos de equipos.
- role-service: cambios de roles.
- supply-reservation-service: reservas de insumos.

Estos servicios no tienen logs de aplicación todavía. La matriz de riesgos los registra como riesgo 9.

### 5.4 Pruebas automatizadas de logs

- `auth-service/tests/test_security_logging.py`: 3 pruebas. Formato JSON, registro de eventos aunque PocketBase falle, y ausencia de campos de contraseña.
- `auth-service/tests/test_osi_audit_visibility.py`: 2 pruebas. Un usuario OSI ve `auth.account.registered` y `auth.login.succeeded`; un estudiante recibe 403.

---

## 6. Registro de usuarios

### 6.1 Reglas implementadas

**Estudiante:**
- Correo generado: `nombre.apellido@ucb.edu.bo`. Ejemplo: `ana.quispe@ucb.edu.bo`.
- Si ya existe, agrega la inicial del segundo apellido al final: `ana.quispem@ucb.edu.bo`.
- Si ya existe y no se ingresó segundo apellido, pide ingresarlo.

**Docente:**
- Correo generado: inicial del primer nombre más el apellido: `crojas@ucb.edu.bo`.
- Si ya existe, agrega la inicial del segundo apellido: `crojasv@ucb.edu.bo`.
- Este formato lo elegí porque tu instrucción no indicaba punto. Si lo quieres con punto (`c.rojas`), es un cambio pequeño.

**Externo:**
- Escribe su propio correo. Debe tener formato válido y no puede terminar en `@ucb.edu.bo`.
- Si ya está registrado, se rechaza.

**Reglas comunes:**
- Los acentos y la ñ se quitan del correo: José Ñuñez → `jose.nunez@ucb.edu.bo`.
- La contraseña cumple la política: 12 a 128 caracteres, mayúscula, minúscula, número y símbolo.
- Todas las cuentas nuevas reciben el rol **Invitado**. Los permisos los asigna un administrador.
- El correo se genera en el backend, no en el navegador. La vista previa del formulario solo es informativa.

### 6.2 Pruebas

- 13 pruebas en `auth-service/tests/test_registration.py`: formatos de estudiante, docente y externo; duplicados; acentos; correos de dominio UCB para externos; formato inválido; contraseñas débiles; confirmación distinta; fallo de almacenamiento (503).
- Verificación por API a través del gateway: estudiante, duplicado con segundo apellido, duplicado sin segundo apellido (400), docente, externo propio (201) y externo con dominio UCB (400).

### 6.3 Limitaciones

- No hay verificación de correo. Cualquiera puede registrar un correo que no es suyo. Está en la matriz como riesgo 5.
- El tipo de usuario lo elige el solicitante. Como todos reciben Invitado, no obtiene permisos extra por elegir "Docente".

---

## 7. Cuenta OSI y prueba de auditoría

### 7.1 Estado de las cuentas de prueba en PocketBase

| Cuenta | Existe | Autentica |
| --- | --- | --- |
| prueba.admin@ucb.edu.bo | Sí | Sí |
| prueba.accesos@ucb.edu.bo | Sí | Sí |
| prueba.encargado@ucb.edu.bo | Sí | Sí |
| prueba.docente@ucb.edu.bo | No | No |
| prueba.estudiante@ucb.edu.bo | No | No |
| prueba.invitado@ucb.edu.bo | No | No |
| prueba.osi@ucb.edu.bo | Sí (creada el 03/12/2026) | Sí |

La cuenta OSI se creó con el repositorio de la aplicación, con rol **OSI - Auditor de Seguridad**, activa y con autenticación local. El rol existe en PocketBase.

### 7.2 Qué falta verificar

- Entrar con `prueba.osi@ucb.edu.bo` en `http://localhost:5173` y abrir **Seguridad → Actividad del sistema**. Ahí deben aparecer los eventos de login y registro.
- Confirmar que el rol OSI tiene el permiso `consultar_auditoria_seguridad` en PocketBase. Si la lista sale vacía o no aparece el menú, es un problema de permisos del rol.

---

## 8. Cómo verificar todo paso a paso

1. **Backend:** `cd auth-service && python -m pytest -q`. Debe mostrar 124 pruebas pasando.
2. **Gateway:** `curl -i http://localhost:8000/health`. Debe responder 200 con `X-Content-Type-Options: nosniff`.
3. **Frontend:** abrir `http://localhost:5173`. Pestaña **Registrarse**: probar Estudiante, Docente y Externo, y ver cómo cambia la vista previa del correo.
4. **Seguridad:** entrar con una cuenta de rol OSI o Administrador de Accesos y abrir **Seguridad**. Revisar las pestañas:
   - **Actividad del sistema:** eventos de seguridad.
   - **Correcciones ZAP:** hallazgos corregidos y pendientes (punto 13).
   - **Matriz y registro:** matriz de riesgos y registro de incidentes, con exportación CSV.
5. **Excel:** abrir los dos archivos de `reports/security/`.
6. **ZAP:** `SCAN_MODE=api sh scripts/run_zap_scan.sh http://host.docker.internal:8000/openapi.json reports/zap/nuevo`.

---

## 9. Lo que no está terminado

1. Rotación de credenciales de PocketBase y `SECRET_KEY` (hallazgo 4).
2. Límite de intentos y mensaje genérico en el registro (hallazgo 5).
3. Verificación de correo en el registro (hallazgo 6).
4. Logs de aplicación en inventory-service, role-service y supply-reservation-service.
5. Login OSI verificado en el navegador.
7. Acceso desde otra computadora: hay que cambiar las URLs del frontend, agregar el origen en CORS y registrar la IP en reCAPTCHA.
8. Escaneo autenticado de ZAP y escaneo de los servicios internos.
9. Las 18 pruebas de reservation-service que ya fallaban.
10. Commit de los cambios y decisión sobre `reports/` (no está en `.gitignore`).

---

## 10. Archivos principales de esta entrega

**Backend:**
- `auth-service/app/application/use_cases/account_registration.py`: registro y reglas de correo.
- `auth-service/app/domain/institutional_email.py`: generación de correos.
- `auth-service/app/infrastructure/logging_config.py`: formato JSON y eventos.
- `auth-service/app/interfaces/http/router.py`: endpoints de registro y auditoría.
- `api-gateway/app/main.py`: cabeceras de seguridad.
- `reservation-service/app/api/v1/endpoints/reservations.py`: logs de reservas.

**Frontend:**
- `src/features/auth/components/RegisterForm.jsx` y `AuthField.jsx`: registro.
- `src/features/auth/pages/LoginView.jsx`: login con diseño nuevo.
- `src/features/security/pages/SecurityAuditPage.jsx`: pestañas de seguridad.
- `src/features/security/components/RemediationReport.jsx`: correcciones ZAP.
- `src/features/security/components/SecurityRegistries.jsx`: matriz y registro.

**Reportes:**
- `reports/zap/api-before/` y `reports/zap/api-after/`.
- `reports/security/13_14_correcciones_y_logs.md`.
- `reports/security/Matriz de Riesgos SI - LabConnect.xlsx`.
- `reports/security/Registro de Incidentes SI - LabConnect.xlsx`.
- `reports/security/INFORME_DETALLADO_SEGURIDAD.md`: este informe.
