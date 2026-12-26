# DiabetiDeck

Plugin experimental para visualizar los niveles de glucosa de sensores Dexcom desde la aplicación AJAZZ StreamDock.

## Objetivo

Desarrollar un plugin propio que permita consultar los datos de glucosa directamente desde una tecla del StreamDock, ofreciendo una visualización rápida y cómoda desde el escritorio.

El proyecto utiliza los servicios de Dexcom Share para obtener los datos y mostrarlos de forma dinámica en el dispositivo.

## Vista previa

<p align="center">
  <img src="assets/diabetideck-preview.png" alt="DiabetiDeck funcionando en AJAZZ StreamDock" width="700">
</p>

## Estado del proyecto

El proyecto cuenta actualmente con una primera versión funcional, desarrollada y probada en un equipo Windows. Sin embargo, todavía se encuentra en fase de desarrollo y **no está preparado para su distribución ni para el uso por parte de otros usuarios**.

Aunque algunas de sus funcionalidades principales ya están implementadas, todavía es necesario mejorar la configuración, instalación y compatibilidad con otros equipos antes de ofrecer una versión pública.

Funcionalidades implementadas:

- [x] Crear la estructura del plugin.
- [x] Integrar el plugin con AJAZZ StreamDock.
- [x] Desarrollar un servicio en Python para obtener los datos de Dexcom.
- [x] Crear un endpoint local para consultar la información de glucosa.
- [x] Mostrar el valor real de glucosa y su tendencia.
- [x] Crear una representación visual dinámica mediante SVG.
- [x] Adaptar el color del indicador según el nivel de glucosa.
- [x] Automatizar la actualización de los datos.
- [x] Configurar el inicio automático del servicio.

Tareas pendientes:

- [ ] Mejorar la instalación y configuración para otros equipos.
- [ ] Ampliar y comprobar la compatibilidad con otros sensores Dexcom.
- [ ] Mejorar la gestión de errores y pérdida de conexión.
- [ ] Preparar una versión que pueda instalarse y utilizarse fácilmente por otros usuarios.

## Compatibilidad con sensores

La implementación actual utiliza la librería `pydexcom` y los servicios de Dexcom Share.

| Sensor | Compatibilidad |
|---|---|
| Dexcom G7 | Implementado y probado |
| Dexcom G6 | Pendiente de pruebas |
| Dexcom ONE | Pendiente de pruebas |
| Dexcom ONE+ | Pendiente de pruebas |
| FreeStyle Libre 2/3 | No compatible actualmente |
| Medtronic Guardian | No compatible actualmente |

La compatibilidad indicada no implica que todos los modelos pendientes de pruebas vayan a funcionar correctamente.

## Funcionamiento

DiabetiDeck utiliza dos componentes principales:

**Servicio en Python**

- Obtiene los datos de glucosa mediante `pydexcom`.
- Consulta Dexcom aproximadamente cada 60 segundos.
- Expone la información mediante un endpoint HTTP local.
- Gestiona los datos recibidos y su antigüedad.

**Plugin de StreamDock**

- Consulta el servicio local aproximadamente cada 30 segundos.
- Recibe el valor de glucosa y su tendencia.
- Actualiza la representación gráfica mediante SVG.
- Adapta los colores del indicador según el nivel de glucosa.

Endpoint local utilizado:

`http://127.0.0.1:8765/glucose`

## Tecnologías utilizadas

- Python
- JavaScript
- Node.js
- pydexcom
- Dexcom Share
- HTTP / API REST local
- SVG
- AJAZZ StreamDock SDK

## Requisitos y configuración

La implementación actual utiliza:

- Un dispositivo AJAZZ StreamDock.
- Un ordenador con Windows.
- Un sensor Dexcom compatible con la integración.
- Una cuenta de Dexcom con Dexcom Share activado.
- Un seguidor configurado en Dexcom Share.

Actualmente, la configuración está adaptada al equipo de desarrollo y no existe todavía un proceso de instalación preparado para otros usuarios.

## Privacidad y seguridad

- No publicar tokens, contraseñas ni credenciales de Dexcom.
- Mantener las credenciales y los datos personales fuera del repositorio.
- La información de glucosa se consulta mediante Dexcom Share.
- El proyecto no es una aplicación médica oficial ni está afiliado a Dexcom.
- No utilizar el plugin como única referencia para tomar decisiones sobre el tratamiento de la diabetes.

## Aviso

DiabetiDeck es un proyecto personal y experimental. Su desarrollo continúa activo y su funcionamiento actual se ha probado únicamente en el entorno de desarrollo.

Todavía no es una versión pública ni está preparado para su instalación y utilización por parte de otros usuarios.

## Autor

Javier Givica
