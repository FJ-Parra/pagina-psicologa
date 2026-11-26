# Notas del proyecto: web de Clara Gómez González (Orientadora educativa)

## Forma de trabajar
- El código lo escribe Fran. El asistente explica paso a paso y luego revisa.
- Ir poco a poco: primero la parte visual (HTML + CSS) y después el backend.
- Los textos de la web son de ejemplo por ahora.

## Estado actual
- [x] index.html: página de inicio con menú de navegación unificado
- [x] reservas.html: formulario de reservas
- [x] sobre-mi.html: página Sobre mí completada (12/11) con foto, presentación, tarjetas y estilos responsivos
- [x] consultas.html: página de Tipos de consulta completada (18/11) con modalidades individual, familiar y en grupo
- [x] precios.html: página de Bonos y Precios completada (19/11) con tarifas, bonos, llamada informativa y ajuste de estilos (.precio y .tarjeta .boton)
- [x] eventos.html: página de Eventos y Talleres completada (19/11) con talleres para familias, estudiantes, charlas para centros y enlaces directos a WhatsApp
- [x] contacto.html: página de Contacto completada (17/11) con datos de ubicación, enlaces interactivos tel/mailto y estilos integrados

> **Hito alcanzado - Fin de Fase 1 (19/11):** ¡Toda la estructura visual (HTML + CSS) y la navegación de las 7 páginas están 100% terminadas, estilizadas y conectadas sin enlaces rotos!

> **Hito alcanzado - Día 7 (24/11) - Inicio de Fase 2 (Backend con Flask):**
> - Entorno virtual (`venv`) creado y configurado con Python 3.15.
> - Instalación de Flask 3.1.3 y dependencias.
> - Estructuración del proyecto en arquitectura Flask:
>   - Carpeta `templates/`: aloja los 7 archivos HTML como plantillas.
>   - Carpeta `static/`: aloja los estilos `styles.css` y las imágenes `img/`.
> - Creación de `app.py`: servidor web configurado con 7 rutas limpias (`/`, `/index`, `/sobre-mi`, `/reservas`, `/eventos`, `/consultas`, `/precios`, `/contacto`).
> - Menú de navegación, enlaces de tarjetas y recursos (`/static/...`) unificados y funcionando a través del backend sin enlaces rotos.

> **Hito alcanzado - Día 8 (26/11) - Conexión de Formulario y Base de Datos SQLite:**
> - Formulario de `reservas.html` configurado con método `POST` y acción hacia `/reservas`.
> - Base de datos local SQLite (`reservas.db`) creada e inicializada automáticamente desde `app.py`.
> - Tabla `reservas` estructurada con campos para nombre, email, teléfono, tipo de consulta, modalidad, fecha, hora, mensaje y marca de tiempo (`fecha_creacion`).
> - Ruta `/reservas` en Flask adaptada para procesar envíos mediante `request.form` e insertar registros de forma segura con consultas parametrizadas en SQLite.
> - Mensaje de confirmación y éxito renderizado dinámicamente con Jinja2 y estilizado con la paleta visual en `styles.css`.
> - Pruebas reales de usuario completadas con éxito, comprobando el guardado íntegro en la base de datos.

## Próximos pasos (Día 9)
- [ ] **Repaso y afianzamiento de Base de Datos SQLite:**
  - Dónde se guardan los datos físicamente (`reservas.db`).
  - Cómo abrirla y ver las tablas de forma visual (por ejemplo con la extensión SQLite Viewer en VS Code).
  - Cómo consultar los datos desde Python (`SELECT`, `fetchall()`) y entender el flujo `conexión -> cursor -> ejecutar -> cerrar`.
- [ ] Panel de administración privado para Clara (por ejemplo, ruta `/admin` o `/citas`) para ver la lista de citas reservadas.
- [ ] Opciones de gestión en el panel: marcar citas como atendidas o canceladas.

> Nota: el 11/11 se probó un registro con PHP + MySQL (XAMPP) y se deshizo.
> El backend se hace con Python (Flask) y SQLite.
