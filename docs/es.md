# Discord App Access

Hace que las dos aplicaciones de escritorio de Discord sean utilizables con NVDA: la aplicación nueva (Phoenix) y la anterior. Funciona en todos los idiomas de Discord. Requiere NVDA 2025.1 o posterior.

## Dos formas de usar Discord

Pulse NVDA+alt+n en Discord para pasar de una a otra, en cualquier momento; NVDA dice cuál está activa. La elección se conserva al reiniciar NVDA.

- La forma del complemento (activada por defecto): modo de navegación, como en una página web, con todas las mejoras descritas más abajo.
- La forma propia de Discord: el complemento no crea ninguna página. Se usan las teclas propias de Discord (Tab, flechas, F6), y todas las teclas de Discord le llegan, como Q, R o E sobre un mensaje.

La misma opción está en las opciones de NVDA, categoría Discord App Access: «Usar el modo de navegación en Discord».

## Teclas

Estas teclas solo funcionan en Discord. Se pueden cambiar en los Gestos de entrada de NVDA, categoría Discord.

- NVDA+F5: leer de nuevo toda la ventana (aplicación nueva).
- NVDA+F7: lista de encabezados, enlaces, botones y otros elementos (aplicación nueva).
- Escape: cerrar el diálogo en el que estás; en el campo de mensaje, volver al modo de navegación.
- Ctrl+Fin: en la lista de mensajes, ir al último mensaje.
- Aplicaciones o Mayús+F10: menú del elemento en el que estás; en una palabra mal escrita, las correcciones.
- NVDA+alt+f: enumerar los errores de ortografía del campo de mensaje.
- NVDA+alt+p: en un canal de voz, decir el ping; con dos pulsaciones, también la media y la pérdida de paquetes.
- Ctrl+Mayús+M y Ctrl+Mayús+D: teclas de Discord para el micrófono y el sonido; NVDA dice qué ha cambiado.
- Ctrl+6: abrir el 6.º servidor, en teclados donde esta tecla da "-" (AZERTY francés).
- NVDA+alt+m: volver a la última opción del menú (aplicación anterior).
- NVDA+alt+r: guardar un informe anónimo sobre el elemento actual.
- NVDA+alt+n: pasar de la forma del complemento a la forma propia de Discord y viceversa (modo de navegación activado o desactivado).

## Opciones

En las opciones de NVDA, la categoría Discord App Access tiene tres opciones:

- Usar el modo de navegación en Discord (activada por defecto). Cuando está desactivada, el complemento no crea ninguna página: se usa el acceso por teclado propio de Discord (Tab, flechas, F6), y todas las teclas de Discord le llegan, como Q, R o E sobre un mensaje. NVDA+alt+n hace lo mismo.
- Buscar actualizaciones en GitHub una vez al día (no se muestra cuando el complemento procede de la Tienda de complementos).
- Ofrecer también versiones preliminares (desactivada por defecto; no se muestra cuando el complemento procede de la Tienda de complementos). Las versiones preliminares son versiones de prueba publicadas en GitHub antes de la oficial. Están menos probadas y pueden tener más errores que las versiones estables.

## Aplicación nueva

- El acceso por teclado propio de Discord funciona: F6 se mueve entre sus áreas y Tab entre los elementos. El complemento añade el modo de navegación encima, como con la aplicación anterior.
- En las ventanas de Discord (mensajes fijados, bandeja de entrada), el mensaje bajo el cursor de NVDA se resalta con el ratón, de modo que se puede llegar a los botones que solo aparecen bajo el ratón, como «Ir». Discord debe estar en primer plano.
- El modo de navegación funciona como en una página web: flechas, teclas de navegación rápida (H para mensajes, D para regiones, B para botones, K para enlaces, E para campos de edición, I para elementos de lista), Intro para activar.
- La página sigue a Discord por sí sola: mensajes nuevos, cambios de canal.
- Al cambiar de canal, el foco va al campo de mensaje; donde no se puede escribir, el cursor va al último mensaje.
- Los mensajes antiguos se cargan al llegar al principio de un canal; las listas largas (amigos, miembros) se cargan al llegar a su final.
- Intro en un servidor o en un mensaje directo lo abre; en una categoría de canales, la pliega o la despliega.
- Las palabras mal escritas reproducen el sonido de error de NVDA mientras escribes.
- El micrófono y el sonido son interruptores: pulsa X para llegar a ellos.
- La coma y Mayús+coma saltan al final o al principio de una lista o de un mensaje.
- Si Discord se congela, NVDA lo dice en lugar de congelarse con él.

## Aplicación anterior

- Los menús contextuales se leen enteros; en el control deslizante del volumen del usuario, izquierda y derecha cambian el volumen, arriba y abajo se mueven por el menú.
- La lista de servidores pasa sola al modo de enfoque.
- Al cambiar de canal, el foco va al campo de mensaje, no a la lista de miembros.

## Actualizaciones

Una vez al día, el complemento busca en GitHub una versión nueva y pregunta antes de instalarla. Con «Ofrecer también versiones preliminares» marcada, ofrece también versiones de prueba y lo dice en su pregunta. Las versiones preliminares están menos probadas y pueden tener más errores que las versiones estables. No hay búsqueda cuando se instaló desde la Tienda de complementos: la Tienda la actualiza.

## Informar de un problema

Pulsa NVDA+alt+r en el elemento donde ocurre el problema. El informe se guarda en `%APPDATA%\nvda\discordAppAccess-reports`. Es anónimo: los nombres de personas, servidores y canales, los mensajes y los números se sustituyen por códigos neutros (m1, m2, 0) antes de guardar el archivo. Envíalo con una descripción en [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Las preguntas, ideas y comentarios son bienvenidos en las [discusiones](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licencia

GNU General Public License version 2. Autor: Naxedim.
