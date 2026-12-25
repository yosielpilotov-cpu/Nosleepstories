# RPG de hábitos: diseño (versión 1)

**Intención:** un RPG sencillo para celular donde los hábitos de la vida real mejoran al personaje. De Skyrim se toma la idea de "mejoras lo que practicas", no el mundo abierto 3D.

**Aprobado por el usuario en la conversación:**
- 2D vertical, una mano, sesiones de 3 a 5 minutos, en el navegador del celular.
- Hábitos: Ejercicio→Fuerza, Leer/estudiar→Magia, Dormir bien→Vida, Meditar→Voluntad.
- Cada hábito sube su habilidad y da 1 de energía. Explorar gasta energía: sin hábitos no se avanza.
- Mapa de una zona, tocando a dónde ir: combates, cofres, personajes, pedazos de historia.
- Combate por turnos: atacar, magia, defender, objeto. 3 enemigos y 1 jefe que pide cierto nivel.
- Fallar un día no quita nada.
- Mundo provisional; el lore del usuario lo reemplaza después.

**Fuera de la versión 1:** cuentas, tiendas de apps, notificaciones, hábitos personalizados, más zonas.

**Enfoques:**
1. Página web de un solo archivo, sin librerías (elegido): abre con un enlace, fácil de cambiar.
2. Motor de juego (Godot/Unity): más potente, pero exige instalar y publicar para probar.
3. App nativa: notificaciones y salud del teléfono, pero lenta de iterar. Queda para cuando se sepa que engancha.

**Decisiones del constructor:**
- Vive en `habit-rpg/`, separado de los videos.
- Reglas puras (`rules.js`) aparte del texto del mundo (`world.js`) y de la pantalla, para cambiar el lore sin tocar el juego y probar las reglas.
- Un hábito se marca una vez por día (fecha local) y se puede desmarcar solo si su energía no se ha gastado.
- La energía no caduca. Perder un combate no quita progreso: se vuelve al campamento.
- El progreso se guarda en el dispositivo.
- Estilo visual: pixel art (pedido por el usuario). Los dibujos fuente están en `tools/source.mjs` y `tools/bake.mjs` genera `art/`.
