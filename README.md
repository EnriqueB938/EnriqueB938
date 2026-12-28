<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cabecera-oscuro.svg">
  <img src="assets/cabecera-claro.svg" alt="Enrique Báez Galeras. Estudiante de Ingeniería Informática. Sistemas, software y datos." width="100%">
</picture>
</p>

Estudio 3.º de Ingeniería Informática y construyo software en distintos niveles: desde firmware en C para un microcontrolador hasta una aplicación de escritorio que analiza partidos de fútbol. Me interesan los sistemas, la automatización y las herramientas que resuelven un problema concreto.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Ver_perfil-0B5CAD?style=flat-square)](https://www.linkedin.com/in/enrique-b%C3%A1ez-galeras-b56278395/)
[![Correo](https://img.shields.io/badge/Correo-Escribir-24364B?style=flat-square)](mailto:enbagale@gmail.com)

## Proyectos

<p>
<a href="https://github.com/EnriqueB938/FutAnalists"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tarjeta-futanalists-oscuro.svg"><img src="assets/tarjeta-futanalists-claro.svg" alt="FutAnalists. Análisis y preparación de partidos de La Liga, con pizarra táctica en 3D." width="418"></picture></a>
<a href="https://github.com/EnriqueB938/Practicas-PW"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tarjeta-refugio-oscuro.svg"><img src="assets/tarjeta-refugio-claro.svg" alt="Refugio de animales. Aplicación web y API REST para gestionar un refugio, en equipo." width="418"></picture></a>
<a href="https://github.com/EnriqueB938/Smart-Fridge-NFC"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tarjeta-smart-fridge-oscuro.svg"><img src="assets/tarjeta-smart-fridge-claro.svg" alt="Smart-Fridge-NFC. Lista de la compra compartida que se abre con una etiqueta NFC." width="418"></picture></a>
<a href="https://github.com/EnriqueB938/Redes"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tarjeta-redes-oscuro.svg"><img src="assets/tarjeta-redes-claro.svg" alt="Juego en red. Servidor TCP en C para partidas de estrategia por turnos." width="418"></picture></a>
<a href="https://github.com/EnriqueB938/Practicas-SE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tarjeta-sistemas-empotrados-oscuro.svg"><img src="assets/tarjeta-sistemas-empotrados-claro.svg" alt="Sistemas empotrados. API de temporizadores en C para un microcontrolador ARM7." width="418"></picture></a>
<a href="https://github.com/EnriqueB938/SO"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tarjeta-sistemas-operativos-oscuro.svg"><img src="assets/tarjeta-sistemas-operativos-claro.svg" alt="Sistemas operativos. Procesos, señales, hilos POSIX, mutex y semáforos." width="418"></picture></a>
<a href="https://github.com/EnriqueB938/PAS"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tarjeta-administracion-oscuro.svg"><img src="assets/tarjeta-administracion-claro.svg" alt="Administración de sistemas. Scripts para automatizar tareas y analizar texto y registros." width="418"></picture></a>
<a href="https://github.com/EnriqueB938/BD"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tarjeta-bases-de-datos-oscuro.svg"><img src="assets/tarjeta-bases-de-datos-claro.svg" alt="Bases de datos. Consultas y bloques PL/SQL sobre un sistema de encuestas electorales." width="418"></picture></a>
</p>

### [FutAnalists](https://github.com/EnriqueB938/FutAnalists)

Aplicación de escritorio para Windows que ayuda a preparar partidos de La Liga: propone once y formación, estima el resultado y estudia al rival. Funciona en local, sin cuentas ni instalación.

- **Modelo estadístico** (Poisson con corrección de Dixon y Coles), validado con partidos que no había visto: acierta el 55 % de los resultados de la 2026/27, frente al 42 % de la referencia.
- **Pizarra táctica en 3D** y editor para dibujar sobre vídeos de partidos.
- **Pruebas automáticas** y generación del ejecutable con GitHub Actions en cada cambio.

### [Refugio de animales](https://github.com/EnriqueB938/Practicas-PW)

Aplicación web y API REST para gestionar los animales, las adopciones, el personal y las visitas escolares de un refugio. Proyecto universitario en un equipo de cuatro personas.

- Java y Spring Boot, con vistas en Thymeleaf y datos en MySQL.
- API de 37 operaciones que comprueba las normas del refugio antes de cada cambio.
- Acceso a cada sección según el puesto del trabajador.

### [Smart-Fridge-NFC](https://github.com/EnriqueB938/Smart-Fridge-NFC)

Lista de la compra compartida que se abre al acercar el móvil a una etiqueta NFC en el frigorífico. Sustituye a una aplicación que exigía iniciar sesión y no sincronizaba entre los miembros de la casa.

- Inventario en la nube, compartido en tiempo real entre varios usuarios.
- Migración de los datos de la aplicación anterior con Bash y SQLite.
- Interfaz pensada para usarse con una sola mano en el supermercado.

### [Juego de estrategia en red](https://github.com/EnriqueB938/Redes)

Servidor en C que empareja jugadores y dirige partidas por turnos con un protocolo de texto propio sobre TCP.

- Hasta 10 jugadores y 4 partidas a la vez en un solo proceso, con `select()`.
- Registro, inicio de sesión y aviso al rival si alguien se desconecta.

### [API de temporizadores para ARM7](https://github.com/EnriqueB938/Practicas-SE)

Práctica de sistemas empotrados sobre el microcontrolador LPC2378. A partir del código de la asignatura, la gestión del tiempo pasa a un módulo propio, probado en la placa.

- API en C para iniciar, parar y reiniciar el temporizador, con códigos de error.
- Interrupciones externas y de temporizador, y salida por puerto serie.

## Qué aporto

- **Visión de principio a fin.** Parto de un problema real, elijo la solución más sencilla que lo resuelve y la llevo hasta que alguien la usa.
- **Base sólida de sistemas.** Trabajo con concurrencia, memoria e interrupciones, no solo con capas de alto nivel.
- **Decisiones con datos.** Compruebo los modelos con datos que no han visto y los comparo con una referencia.
- **Automatización.** Uso scripts para migrar datos e integración continua para probar y compilar.
- **Código ordenado.** Separo responsabilidades en módulos, gestiono los errores y documento las decisiones.
- **Aprendizaje constante.** Completo la carrera con proyectos propios y formación en Linux y desarrollo con IA.

## Tecnologías

| Área | Tecnologías |
| :-- | :-- |
| **Lenguajes** | ![C](https://img.shields.io/badge/C-24364B?style=flat-square&logo=c&logoColor=white) ![C++](https://img.shields.io/badge/C%2B%2B-24364B?style=flat-square&logo=cplusplus&logoColor=white) ![Python](https://img.shields.io/badge/Python-24364B?style=flat-square&logo=python&logoColor=white) ![Java](https://img.shields.io/badge/Java-24364B?style=flat-square&logo=openjdk&logoColor=white) ![Bash](https://img.shields.io/badge/Bash-24364B?style=flat-square&logo=gnubash&logoColor=white) ![SQL](https://img.shields.io/badge/SQL-24364B?style=flat-square) |
| **Web** | ![Spring Boot](https://img.shields.io/badge/Spring%20Boot-24364B?style=flat-square&logo=springboot&logoColor=white) ![Thymeleaf](https://img.shields.io/badge/Thymeleaf-24364B?style=flat-square&logo=thymeleaf&logoColor=white) ![HTML5](https://img.shields.io/badge/HTML5-24364B?style=flat-square&logo=html5&logoColor=white) ![CSS](https://img.shields.io/badge/CSS-24364B?style=flat-square&logo=css&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-24364B?style=flat-square&logo=javascript&logoColor=white) ![Three.js](https://img.shields.io/badge/Three.js-24364B?style=flat-square&logo=threedotjs&logoColor=white) |
| **Sistemas** | ![Linux](https://img.shields.io/badge/Linux-24364B?style=flat-square&logo=linux&logoColor=white) ![Ubuntu (WSL)](https://img.shields.io/badge/Ubuntu%20%28WSL%29-24364B?style=flat-square&logo=ubuntu&logoColor=white) ![Procesos e hilos POSIX](https://img.shields.io/badge/Procesos%20e%20hilos%20POSIX-24364B?style=flat-square) ![Sockets TCP](https://img.shields.io/badge/Sockets%20TCP-24364B?style=flat-square) ![ARM7](https://img.shields.io/badge/ARM7-24364B?style=flat-square) |
| **Datos** | ![MySQL](https://img.shields.io/badge/MySQL-24364B?style=flat-square&logo=mysql&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-24364B?style=flat-square&logo=sqlite&logoColor=white) ![Google Sheets](https://img.shields.io/badge/Google%20Sheets-24364B?style=flat-square&logo=googlesheets&logoColor=white) ![AppSheet](https://img.shields.io/badge/AppSheet-24364B?style=flat-square) |
| **Herramientas** | ![Git](https://img.shields.io/badge/Git-24364B?style=flat-square&logo=git&logoColor=white) ![GitHub](https://img.shields.io/badge/GitHub-24364B?style=flat-square&logo=github&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-24364B?style=flat-square&logo=docker&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-24364B?style=flat-square&logo=githubactions&logoColor=white) ![Make](https://img.shields.io/badge/Make-24364B?style=flat-square) ![OpenOCD](https://img.shields.io/badge/OpenOCD-24364B?style=flat-square) |
| **En formación** | ![AWS](https://img.shields.io/badge/AWS-24364B?style=flat-square) ![Cisco](https://img.shields.io/badge/Cisco-24364B?style=flat-square&logo=cisco&logoColor=white) |

## Actividad

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/actividad-oscuro.svg"><img src="assets/actividad-claro.svg" alt="Calendario de contribuciones en GitHub durante el último año" width="100%"></picture>
</p>

## Formación

- **Ingeniería Informática**, 3.º curso.
- **Linux Unhatched**, Cisco.
- **Desarrollo con IA: Programa con agentes**, Big School.
- **Próximo objetivo:** certificaciones de AWS y Cisco.

## Contacto

¿Buscas a alguien con base técnica y ganas de aprender en un equipo? Escríbeme a [enbagale@gmail.com](mailto:enbagale@gmail.com) o por [LinkedIn](https://www.linkedin.com/in/enrique-b%C3%A1ez-galeras-b56278395/).
