# Discord App Access

Hace que las dos aplicaciones de escritorio de Discord sean utilizables con NVDA: la aplicación nueva (Phoenix) y la anterior. Funciona en todos los idiomas de Discord. Requiere NVDA 2025.1 o posterior.

## Dos formas de usar Discord

En la aplicación nueva, pulse NVDA+alt+n para pasar de una a otra, en cualquier momento; NVDA dice cuál está activa. La elección se conserva al reiniciar NVDA.

- La forma del complemento (activada por defecto): modo exploración, como en una página web, con todas las mejoras descritas más abajo.
- La forma propia de Discord: el complemento no crea ninguna página. Se usan las teclas propias de Discord (Tab, flechas, F6), y todas las teclas de Discord le llegan, como Q, R o E sobre un mensaje.

La misma opción está en las opciones de NVDA, categoría Discord App Access: «Usar el modo exploración en la nueva aplicación de Discord». La aplicación anterior ya es una página web: siempre conserva el modo exploración, y allí basta con NVDA+espacio para usar las teclas propias de Discord.

## Teclas

Estas teclas solo funcionan en Discord. Las que empiezan por NVDA+alt se pueden cambiar: estando en Discord, abra el menú NVDA, Preferencias, Gestos de entrada, categoría Discord.

- NVDA+F5: leer de nuevo toda la ventana (aplicación nueva).
- NVDA+F7: lista de encabezados, enlaces, botones y otros elementos (aplicación nueva).
- Escape: cerrar el diálogo en el que estás; en el campo de mensaje, volver al modo exploración.
- Ctrl+Fin: en la lista de mensajes, ir al último mensaje.
- Aplicaciones o Mayús+F10: menú del elemento en el que estás; en una palabra mal escrita, las correcciones.
- NVDA+alt+f: enumerar los errores de ortografía del campo de mensaje.
- NVDA+alt+p: en un canal de voz, decir el ping; con dos pulsaciones, también la media y la pérdida de paquetes (aplicación nueva).
- NVDA+alt+i: leer el último mensaje y luego los anteriores; NVDA+alt+o vuelve hacia el último. Uno se queda donde está, incluso en mitad de una frase (aplicación nueva).
- NVDA+alt+a: leer automáticamente los mensajes nuevos, o dejar de hacerlo (aplicación nueva).
- NVDA+alt+e: decir quién está escribiendo (aplicación nueva).
- NVDA+alt+v: poner un marcador en el canal o servidor en el que está, o quitarlo; NVDA+alt+d: lista de marcadores; NVDA+alt+q y NVDA+alt+w: marcador anterior y siguiente (aplicación nueva, experimental, desactivado de forma predeterminada).
- Ctrl+Mayús+M y Ctrl+Mayús+D: teclas de Discord para el micrófono y el sonido; NVDA dice qué ha cambiado.
- Ctrl+6: abrir el 6.º servidor, en teclados donde esta tecla da "-" (AZERTY francés).
- NVDA+alt+m: volver a la última opción del menú (aplicación anterior).
- NVDA+alt+r: guardar un informe anónimo sobre el elemento actual.
- NVDA+alt+n: pasar de la forma del complemento a la forma propia de Discord y viceversa, con el modo exploración activado o desactivado (aplicación nueva).

## Opciones

En las opciones de NVDA, la categoría Discord App Access tiene doce opciones y dos botones:

- Usar el modo exploración en la nueva aplicación de Discord (activada por defecto). Cuando está desactivada, el complemento no crea ninguna página: se usa el acceso por teclado propio de Discord (Tab, flechas, F6), y todas las teclas de Discord le llegan, como Q, R o E sobre un mensaje. NVDA+alt+n hace lo mismo. La aplicación anterior no cambia.
- Foco al abrir un canal («En el campo de mensaje» de forma predeterminada): en las dos aplicaciones. En un canal donde no se puede escribir, la primera opción lee el último mensaje.
- Leer automáticamente los mensajes nuevos del canal abierto (desactivado de forma predeterminada): NVDA dice el autor y el texto de cada mensaje que llega, sin salir del campo de mensaje. En un canal muy activo, habla a menudo. NVDA+alt+a hace lo mismo.
- Anunciar los mensajes nuevos como («Autor y texto» de forma predeterminada): el autor y el texto, solo el autor o solo un sonido corto.
- Número máximo de mensajes nuevos leídos a la vez (5 de forma predeterminada, de 1 a 20): cuando llegan más a la vez, NVDA dice cuántos son y luego lee solo los últimos.
- Longitud de los mensajes nuevos («Mensaje entero» de forma predeterminada): NVDA detiene los mensajes largos tras 100, 200, 500 o 1000 caracteres y dice que el mensaje se ha cortado. NVDA+alt+i siempre lee el mensaje entero.
- Hora de los mensajes («Al volver a leer los mensajes» de forma predeterminada): no se dice nunca, se dice con NVDA+alt+i y NVDA+alt+o, o se dice siempre, también cuando llega un mensaje.
- Decir quién está escribiendo en la conversación abierta (activado de forma predeterminada), como en la aplicación anterior.
- Idioma del corrector ortográfico («Automático» de forma predeterminada, el idioma de NVDA): uno de los idiomas para los que Windows tiene un diccionario.
- Usar marcadores en canales y servidores (experimental, desactivado de forma predeterminada): solo en la aplicación nueva. Un marcador señala un canal o un servidor para volver a encontrarlo rápidamente. En la lista (NVDA+alt+d), Intro abre el marcador, incluso en otro servidor, y Supr lo quita. La lista es un árbol: cada servidor, con sus canales debajo. NVDA+alt+q y NVDA+alt+w solo mueven el foco, entre los marcadores del servidor abierto. Nunca se entra automáticamente en un canal de voz: el foco va a él y usted pulsa Intro. Los marcadores se guardan solo en su ordenador.
- Buscar actualizaciones en GitHub automáticamente (no se muestra cuando el complemento procede de la Tienda de complementos).
- Ofrecer también preversiones (desactivada por defecto; no se muestra cuando el complemento procede de la Tienda de complementos). Las versiones preliminares son versiones de prueba publicadas en GitHub antes de la oficial. Están menos probadas y pueden tener más errores que las versiones estables.
- Buscar una versión estable y Buscar una preversión: dos botones que buscan en GitHub al momento (no se muestran cuando el complemento procede de la Tienda de complementos).

## Aplicación nueva

- El acceso por teclado propio de Discord funciona: F6 se mueve entre sus áreas y Tab entre los elementos. El complemento añade el modo exploración encima, como con la aplicación anterior.
- En las ventanas de Discord (mensajes fijados, bandeja de entrada), el mensaje bajo el cursor de NVDA se resalta con el ratón, de modo que se puede llegar a los botones que solo aparecen bajo el ratón, como «Ir». Discord debe estar en primer plano.
- El modo exploración funciona como en una página web: flechas, teclas de navegación rápida (H para mensajes, D para regiones, B para botones, K para enlaces, E para campos de edición, I para elementos de lista), Intro para activar.
- La página sigue a Discord por sí sola: mensajes nuevos, cambios de canal.
- Al cambiar de canal, el foco va al campo de mensaje; donde no se puede escribir, el cursor va al último mensaje.
- Los mensajes antiguos se cargan al llegar al principio de un canal; las listas largas (amigos, miembros) se cargan al llegar a su final.
- Intro en un servidor o en un mensaje directo lo abre; en una categoría de canales, la pliega o la despliega.
- Las palabras mal escritas reproducen el sonido de error de NVDA mientras escribes.
- El micrófono y el sonido son interruptores: pulse X para llegar a ellos.
- La coma y Mayús+coma saltan al final o al principio de una lista o de un mensaje.
- Si Discord se congela, NVDA lo dice en lugar de congelarse con él.

## Aplicación anterior

- Los menús contextuales se leen enteros; en el control deslizante del volumen del usuario, izquierda y derecha cambian el volumen, arriba y abajo se mueven por el menú.
- La lista de servidores pasa sola al modo de enfoque.
- Al cambiar de canal, el foco va al campo de mensaje, no a la lista de miembros, y el modo exploración sigue activado: pulse Intro para escribir.

## Actualizaciones

Cada vez que se inicia NVDA, y después cada 3 horas, el complemento busca en GitHub una versión nueva y pregunta antes de instalarla: ahora, mañana, en 3 días o en 7 días. Cerrar la pregunta la aplaza un día. Con «Ofrecer también preversiones» marcada, ofrece también versiones de prueba y lo dice en su pregunta. Las versiones preliminares están menos probadas y pueden tener más errores que las versiones estables. No hay búsqueda cuando se instaló desde la Tienda de complementos: la Tienda la actualiza.

## Informar de un problema

Pulsa NVDA+alt+r en el elemento donde ocurre el problema. El informe se guarda en `%APPDATA%\nvda\discordAppAccess-reports`. Es anónimo: los nombres de personas, servidores y canales, los mensajes y los números se sustituyen por códigos neutros (m1, m2, 0) antes de guardar el archivo. Envíalo con una descripción en [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Las preguntas, ideas y comentarios son bienvenidos en las [discusiones](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licencia

GNU General Public License version 2. Autor: Naxedim.

## Notas de la versión

La versión más reciente aparece primero.

### 1.5.1

#### Novedades

- Aplicación nueva: usted elige cómo se anuncian los mensajes nuevos (autor y texto, solo el autor o un sonido), cuántos se leen a la vez y lo largos que pueden ser.
- Aplicación nueva: usted elige cuándo se dice la hora de los mensajes.
- Aplicación nueva: usted elige el idioma del corrector ortográfico.
- Ambas aplicaciones: usted elige adónde va el foco al abrir un canal (campo de mensaje, último mensaje o donde lo pone Discord).
- Aplicación nueva, experimental: marcadores en canales y servidores para volver a encontrarlos rápidamente. Actívelos en las opciones.

#### Correcciones

- Aplicación nueva: una palabra mal escrita se sustituye antes después de elegir la corrección.

### 1.5.0

#### Novedades

- Aplicación nueva: NVDA puede leer los mensajes nuevos del canal abierto en cuanto llegan. Desactivado de forma predeterminada; NVDA+alt+a lo activa o desactiva.
- Aplicación nueva: NVDA+alt+i y NVDA+alt+o vuelven a leer los últimos mensajes sin salir del campo de mensaje.
- Aplicación nueva: NVDA dice quién está escribiendo, como en la aplicación anterior; NVDA+alt+e lo dice a petición.
- Aplicación anterior: NVDA+alt+n y NVDA+alt+p dicen que son para la aplicación nueva.

#### Correcciones

- Aplicación nueva: después de NVDA+alt+n, el modo exploración funciona enseguida.
- Aplicación nueva: al cambiar de canal, el foco va al campo de mensaje sin que se le quite si ya está haciendo otra cosa.
- Aplicación nueva: cuando Discord se congela, NVDA ya no espera con él y dice que Discord no responde.
- Aplicación nueva: el texto que acaba de enviar ya no se vuelve a leer.
- Aplicación nueva: K, B y F ponen el cursor en el propio elemento, ya no justo antes.
- Aplicación nueva: NVDA+F7 ordena los encabezados por nivel y actúa sobre el elemento elegido aunque la página haya cambiado.
- Aplicación nueva: Verbalizar todo ya no desplaza los mensajes mientras los lee.
- Aplicación nueva: la vuelta a los mensajes recientes se detiene en cuanto usted hace otra cosa.
- Aplicación nueva: con dos pulsaciones, NVDA+alt+p solo lee los detalles de la voz.
- Aplicación nueva: NVDA+alt+r escribe siempre un informe, incluso cuando la página no se puede leer.
- Ambas aplicaciones: las actualizaciones se buscan de verdad cada 3 horas, y de nuevo a los 5 minutos cuando no hay red.
- Ambas aplicaciones: cuando se ofrece una actualización, el foco está en Mañana, para que un Intro pulsado en ese momento no la instale; la pregunta se repite cuando vuelve a su ventana.
- Ambas aplicaciones: una actualización ya instalada no se vuelve a ofrecer antes de que se reinicie NVDA.

### 1.4.2

#### Novedades

- Aplicación nueva: lectura más rápida; un mensaje nuevo o una reacción solo actualiza la parte de la ventana donde ocurre.
- Aplicación nueva: los campos de búsqueda (búsqueda en el servidor, Ctrl+K, emojis) son campos de edición; la tecla E va a ellos.
- Aplicación nueva: NVDA+alt+p dice el ping al instante; con dos pulsaciones, también la media y la pérdida de paquetes.
- Aplicación nueva: la tecla D llega a todas las regiones de Discord, y el canal abierto se anuncia como página actual.
- Aplicación nueva: una opción de menú que abre otras opciones se anuncia como submenú.
- Aplicación anterior: al cambiar de canal, el foco va al campo de mensaje en lugar de a la lista de miembros.
- Aplicación anterior: al cambiar de canal, el modo exploración sigue activado en el campo de mensaje; pulse Intro para escribir.
- Aplicación anterior: NVDA+alt+n y la opción del modo exploración ya no le afectan; siempre conserva el modo exploración.
- Ambas aplicaciones: donde no se puede escribir, el cursor va al último mensaje y NVDA lo lee.
- Ambas aplicaciones: dos botones en las opciones, para buscar una actualización estable o una preversión.
- Ambas aplicaciones: las actualizaciones se buscan cada vez que se inicia NVDA y cada 3 horas; la pregunta se puede aplazar 1, 3 o 7 días, y cerrarla la aplaza un día.
- Ambas aplicaciones: los informes no conservan nada de los textos, ni siquiera la longitud de las palabras.
- Esta guía tiene notas de la versión.

#### Correcciones

- Aplicación nueva: al cambiar de canal, el foco va al campo de mensaje con más fiabilidad.
- Aplicación nueva: Ctrl+Fin en la lista de mensajes va siempre al último mensaje, y mucho más rápido.
- Aplicación nueva: ya no se pierde ni se corta ninguna palabra de un mensaje.
- Aplicación nueva: los mensajes de la bandeja de entrada se leen con su hora, y el nombre ya no se lee dos veces.
- Aplicación nueva: cuando desaparece el elemento bajo el cursor, el cursor se queda cerca de su sitio.
- Aplicación nueva: la tecla Aplicaciones abre el menú del elemento correcto aunque esté fuera de la pantalla y después vuelve al mismo sitio.
- Aplicación nueva: las actividades, las etiquetas de servidor y las tarjetas de enlace se leen enteras.

### 1.4.0

#### Novedades

- Ambas aplicaciones: NVDA+alt+n pasa del modo exploración del complemento al acceso por teclado propio de Discord y viceversa.
- Ambas aplicaciones: categoría Discord App Access en las opciones de NVDA.
- Ambas aplicaciones: esta guía, en los 30 idiomas de Discord.
- Ambas aplicaciones: los informes son anónimos.
- Aplicación nueva: al cambiar de servidor o de canal, el foco va al campo de mensaje.
- Aplicación nueva: después de desplazarse hacia arriba, un botón después de la lista de mensajes vuelve a los mensajes recientes; Ctrl+Fin hace lo mismo.
- Aplicación nueva: la coma y Mayús+coma saltan al final o al principio de una lista o de un mensaje.
- Aplicación nueva: Ctrl+6 abre el 6.º servidor en teclados donde esta tecla da "-".
- Aplicación nueva: Intro pliega o despliega una categoría de canales y abre los botones que tienen un menú.
- Aplicación nueva: Escape cierra la bandeja de entrada, los ajustes y otros diálogos; en el campo de mensaje, vuelve al modo exploración.
- Aplicación nueva: se puede llegar a los botones que solo aparecen bajo el ratón, como «Ir».
- Aplicación nueva: NVDA+alt+p dice el ping en un canal de voz.
- Aplicación nueva: si Discord se congela, NVDA lo dice en lugar de congelarse con él.

#### Correcciones

- Aplicación nueva: escribir en el campo de mensaje ya no va con retraso.
- Aplicación nueva: los mensajes de varias líneas se leen enteros, línea por línea.
- Aplicación nueva: un mensaje que sigue a otro de la misma persona dice su hora.
- Aplicación nueva: el texto de un mensaje editado ya no se lee como un encabezado.
- Aplicación nueva: los mensajes antiguos y las listas largas (amigos, miembros) se cargan por completo mientras los lees.
- Aplicación nueva: los mensajes directos sin leer de la parte superior de la lista de servidores están uno por línea, y cada uno se puede abrir.
- Aplicación nueva: Intro ya no puede enviar un borrador por error.
- Aplicación nueva: después de enviar un mensaje, su última palabra ya no se une a la primera palabra del siguiente.
- Aplicación nueva: la duración de la llamada ya no interrumpe la voz.
- Aplicación nueva: en los ajustes, el botón de opción elegido se anuncia como marcado y los valores se leen una sola vez.

### 1.3.1

#### Novedades

- Ambas aplicaciones: NVDA+alt+f enumera los errores de ortografía del campo de mensaje.
- Aplicación nueva: las palabras mal escritas reproducen un sonido mientras escribes, y la tecla Aplicaciones propone correcciones.
- Aplicación nueva: los mensajes antiguos se cargan al llegar al principio de un canal.

#### Correcciones

- Aplicación nueva: en el campo de mensaje, la tecla Aplicaciones abre el menú de la palabra que está en el cursor.
- Aplicación nueva: el texto del campo de mensaje se lee una sola vez.

### 1.3.0

#### Novedades

- Compatibilidad con la nueva aplicación de Discord (Phoenix): modo exploración como en una página web, con teclas de navegación rápida, encabezados y regiones, en una página que sigue a Discord por sí sola.
- Aplicación nueva: Intro en un servidor o en un mensaje directo lo abre.
- Aplicación nueva: el micrófono y el sonido son interruptores; Ctrl+Mayús+M y Ctrl+Mayús+D dicen qué ha cambiado.
- Aplicación nueva: la tecla Aplicaciones abre el menú del elemento en el que estás.

### 1.2.1

#### Correcciones

- La pregunta de actualización ya no congela NVDA, y se lee antes que sus botones.

### 1.2.0

#### Correcciones

- El complemento funciona junto con el complemento Discord Message Hotkeys.

### 1.1.0

#### Novedades

- El complemento busca actualizaciones una vez al día; puedes instalar de inmediato o hacer que te vuelva a preguntar mañana o dentro de 7 días.

### 1.0.0

Primera versión pública, para la aplicación anterior.

#### Novedades

- Los menús contextuales se leen enteros; en el control deslizante del volumen del usuario, arriba y abajo se mueven por el menú.
- La lista de servidores pasa sola al modo de enfoque.
- Los botones de cámara, compartir pantalla y actividades dicen lo que hacen.
- El complemento habla los 30 idiomas de Discord y busca actualizaciones en GitHub.
