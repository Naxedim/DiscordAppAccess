# Discord App Access

Discord App Access es un complemento de NVDA que facilita el uso de las dos aplicaciones de escritorio de Discord con un lector de pantalla:

- la **aplicación nueva**, escrita en Rust (Discord la llama Phoenix; se puede elegir en Ajustes > Phoenix);
- la **aplicación anterior**, basada en Chromium.

Funciona en todos los idiomas de Discord: se apoya en la estructura de las aplicaciones, nunca en sus textos. Sus propios mensajes y esta guía están disponibles en los 30 idiomas de Discord.

## Instalación

1. Descargue el archivo `.nvda-addon` de la [última versión](https://github.com/Naxedim/DiscordAppAccess/releases/latest) o instale el complemento desde la tienda de complementos de NVDA (Add-on Store).
2. Abra el archivo y confirme: NVDA instala el complemento y pide reiniciar.
3. Si usaba el complemento anterior llamado "Discord Phoenix Access" o "discordAccess", elimínelo: Discord App Access hace todo lo que ellos hacían.

El complemento necesita NVDA 2025.1 o posterior.

## Aplicación nueva (Phoenix)

La aplicación nueva no ofrece a NVDA ninguna página web: sin este complemento, no hay ningún modo exploración. El complemento construye uno, modelado sobre Discord en un navegador web, con los mismos encabezados, regiones, listas y roles.

### Leer la ventana

- El modo exploración funciona como en una página web: las flechas leen la ventana, funcionan las teclas de navegación rápida (H para cada mensaje, D para regiones, B para botones, K para vínculos, E para campos de edición, F para campos de formulario, I para elementos de lista), NVDA+F7 muestra la lista de elementos, Entrar activa, Mayús con las flechas selecciona texto.
- NVDA+F5 vuelve a leer toda la ventana.
- La página sigue a Discord: cuando cambia de canal y cuando llegan mensajes nuevos, sin que usted haga nada.
- Cada mensaje es un elemento de lista; su cabecera (autor y hora) es un encabezado de nivel 3. Un mensaje que sigue a otro de la misma persona empieza por su hora.
- La bandeja de entrada, los ajustes, el Soundboard y el uso compartido de pantalla son cuadros de diálogo, con los encabezados de la página web.
- Entrar en un servidor o en un mensaje directo lo abre; Entrar en una categoría de canales la contrae o la expande.
- Escape cierra el cuadro de diálogo en el que está, incluso cuando Discord dejó el foco en otro sitio. En el campo de mensaje, Escape vuelve al modo exploración.

### Mensajes

- Cuando llega a los primeros mensajes de un canal, se cargan los más antiguos.
- Una vez que ha desplazado hacia arriba, un botón "Ir a los mensajes recientes" sigue al último mensaje cargado, y Ctrl+Fin en la lista de mensajes hace lo mismo: Discord vuelve a los mensajes más recientes y el cursor va al último. En otros sitios, Ctrl+Fin sigue siendo una tecla de NVDA.
- Las listas de amigos, mensajes directos y miembros cargan el resto de sus elementos cuando llega al final.

### Escribir y ortografía

La aplicación nueva no indica a NVDA qué palabras están mal escritas. El complemento usa el corrector ortográfico de Windows (el que usan Edge y Word), en el idioma de su NVDA, o en el idioma de Windows si el de NVDA no tiene diccionario.

- En el campo de mensaje, NVDA reproduce su sonido de error ortográfico cuando escribe una palabra incorrecta, y lee los errores como lo hace en un navegador.
- NVDA+alt+f enumera los errores ortográficos del campo.
- La tecla Aplicaciones sobre una palabra incorrecta abre un menú: las correcciones, Omitir, Añadir al diccionario y el propio menú de Discord.

### Menús e interruptores

- La tecla Aplicaciones y Mayús+F10 abren el menú del elemento en el que está (la aplicación nueva abre el menú del elemento que está bajo el ratón).
- En los menús, las flechas ya no se quedan atascadas en las casillas de verificación; la flecha izquierda en un submenú vuelve a la opción que lo abrió.
- El micrófono y el sonido son interruptores (tecla X). Ctrl+Mayús+M y Ctrl+Mayús+D, las teclas propias de Discord, indican qué ha cambiado.
- Los botones de cámara, compartir pantalla y actividad dicen lo que hacen.

### Voz

- En un canal de voz, NVDA+alt+p indica la latencia media, la última latencia y la pérdida de paquetes. El complemento abre la ventana de detalles de voz, la lee y la cierra.

### Servidores

- Ctrl+6 abre el 6.º elemento de la lista de servidores en los teclados donde esta tecla da "-" (AZERTY francés): la aplicación nueva no lo hace por sí misma.

## Aplicación anterior

- Los menús contextuales (tecla Aplicaciones sobre una persona, un canal o un mensaje) se leen completos, incluidas las partes que Discord omite en el nombre de la opción; una opción que abre un submenú lo indica.
- En el control deslizante de volumen del usuario, las flechas izquierda y derecha cambian el volumen, y las flechas arriba y abajo pasan a las otras opciones del menú.
- Cuando Discord suelta el foco en la página mientras un menú sigue abierto, el foco vuelve a la última opción. NVDA+alt+m lo hace a mano.
- La lista de servidores pasa sola al modo foco: un servidor por línea.
- Los botones de cámara, compartir pantalla y actividad dicen lo que hacen.

## Teclas

Todas estas teclas funcionan solo en Discord. Se pueden cambiar en el diálogo Gestos de entrada de NVDA, categoría Discord.

| Tecla | Acción |
| --- | --- |
| NVDA+F5 | Aplicación nueva: volver a leer toda la ventana |
| NVDA+F7 | Aplicación nueva: lista de elementos (encabezados, vínculos, botones...) |
| Escape | Aplicación nueva: cerrar el cuadro de diálogo en el que está; en el campo de mensaje, volver al modo exploración |
| Ctrl+Fin | Aplicación nueva, en la lista de mensajes tras desplazar hacia arriba: volver a los mensajes más recientes |
| Aplicaciones, Mayús+F10 | Aplicación nueva: menú del elemento en el que está; sobre una palabra incorrecta, las correcciones |
| NVDA+alt+f | Enumerar los errores ortográficos del campo de mensaje |
| NVDA+alt+p | Aplicación nueva, en un canal de voz: decir el ping de la conexión |
| Ctrl+Mayús+M, Ctrl+Mayús+D | Aplicación nueva: las teclas propias de Discord para micrófono y sonido; NVDA dice qué ha cambiado |
| Ctrl+6 | Aplicación nueva, teclados donde esta tecla da "-": abrir el 6.º elemento de la lista de servidores |
| NVDA+alt+m | Aplicación anterior: volver a la última opción del menú |
| NVDA+alt+r | Escribir un informe sobre el elemento actual, en las dos aplicaciones |

## Actualizaciones

Una vez al día, el complemento busca una versión más reciente en GitHub y pregunta antes de instalarla: Instalar ahora, Mañana (también Escape) o Recordármelo en 7 días. Esta comprobación está desactivada cuando el complemento se instaló desde la tienda de complementos de NVDA, que gestiona las actualizaciones por sí misma. Se puede asignar una tecla para una comprobación manual en el diálogo Gestos de entrada de NVDA, categoría Discord.

## Lo que hace el complemento en su nombre

La aplicación nueva no ofrece a NVDA ninguna forma de hacer algunas cosas. Solo en estos casos, el complemento actúa como lo haría un usuario, dentro de la ventana de Discord:

- **Rueda del ratón**: para cargar mensajes más antiguos, para recuperar los recientes, para cargar el resto de una lista y para traer a la vista un elemento de una lista antes de que se abra su menú. La rueda es un mensaje enviado a la ventana de Discord: el puntero del ratón no se mueve.
- **Clic derecho**: la tecla Aplicaciones y Mayús+F10 abren el menú del elemento en el que está mediante un clic derecho en su posición.
- **Teclas**: al reemplazar una palabra incorrecta se escribe la corrección, mediante mensajes enviados a la ventana de Discord, no con pulsaciones de teclas reales. Se envía Entrar para abrir un servidor, un mensaje directo, un botón con menú o una ventana; se envía Escape después de devolver el foco a un cuadro de diálogo, para que Discord lo cierre.

Siempre que la aplicación nueva ofrece una forma de actuar mediante UI Automation, el complemento la usa y no envía nada. En la aplicación anterior, el complemento solo transmite a Discord sus propias teclas.

## Privacidad y red

La única conexión es la comprobación diaria de actualizaciones en las versiones de GitHub de este complemento (ninguna cuando se instaló desde la Add-on Store). No se recopila ni se envía nada a ninguna parte.

## Informar de un problema

1. Vaya al elemento donde ocurre el problema y pulse NVDA+alt+r: el complemento escribe un informe y dice "Informe de Discord guardado".
2. Los informes están en la carpeta `%APPDATA%\nvda\discordAppAccess-reports`. Pueden contener nombres de personas, servidores y canales: léalos antes de compartirlos.
3. Abra una incidencia (issue) en [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) con el informe y lo que hizo.

## Otros complementos

Discord App Access funciona junto con el complemento Discord Message Hotkeys: NVDA carga un solo módulo para Discord, así que este complemento pone el suyo primero y se apoya en el otro, cuyas teclas siguen funcionando. Ninguna otra aplicación ni ningún otro complemento se ve afectado.

## Licencia

Licencia Pública General de GNU versión 2. Autor: Naxedim.
