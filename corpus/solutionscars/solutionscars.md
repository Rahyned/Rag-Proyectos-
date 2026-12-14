# Manual de uso de SolutionsCars

Versión de la aplicación descrita: 2.4.0. Diciembre de 2026. SolutionsCars es un programa de escritorio para Windows que sirve para administrar un taller mecánico, de GNC y lubricentro: clientes y vehículos, proveedores, stock de repuestos, lista de precios de trabajos, recepción de vehículos, facturación, caja diaria, vencimientos de obleas y pruebas hidráulicas, reportes y configuración. Este manual está organizado por tareas: cada pregunta tiene sus pasos, y los nombres de botones y mensajes son los que muestra el programa.

## Cómo está organizado SolutionsCars

### ¿Qué es SolutionsCars y qué puedo hacer con el programa?
SolutionsCars guarda en la misma computadora los clientes y sus vehículos, los proveedores, el stock de repuestos, la lista de precios de los trabajos, las recepciones de vehículos, los documentos (Factura A, Factura B, Remito y Presupuesto) y los movimientos de caja. Con esos datos arma comprobantes en PDF, controla los vencimientos de oblea y prueba hidráulica, calcula balances y exporta planillas de Excel. La factura electrónica se pide a AFIP desde el mismo programa.

### ¿Qué hay en el menú lateral?
A la izquierda está el menú con nueve accesos:
- Inicio.
- Clientes y Vehículos (incluye Proveedores).
- Inventario.
- Lista de Precios.
- Recepción.
- Facturación.
- Vencimientos.
- Reportes.
- Configuración.

Al pasar el mouse sobre cada ícono se ve su nombre. **Configuración** es solo para cuentas con rol administrador: si otra cuenta intenta entrar, el programa avisa "Acceso restringido: se requiere rol administrador" y vuelve al Inicio.

### Cómo ingreso a SolutionsCars
1. Abrí SolutionsCars. Aparece la pantalla de ingreso con el logo a un lado y el formulario al otro.
2. Escribí **Usuario** y **Contraseña**.
3. Tocá **Iniciar Sesión** o apretá **Enter**.

Si el usuario o la contraseña no coinciden, el programa dice "Usuario o contraseña incorrectos". Después de 5 intentos fallidos con el mismo usuario, bloquea ese usuario por 5 minutos y muestra "Demasiados intentos. Espere N segundos.".

El programa no tiene una pantalla para crear usuarios ni para recuperar una contraseña olvidada. Si no tenés la contraseña, tiene que dártela quien instaló o administra el programa.

### Qué pasa la primera vez que entro con la cuenta de administrador
La cuenta de administrador que trae el programa instalado tiene una contraseña provisoria. Al entrar por primera vez, SolutionsCars muestra "Cambio de contraseña obligatorio" y pide:
1. **Nueva contraseña** y **Confirmar contraseña** (tienen que ser iguales).
2. **Nuevo PIN de Facturación** y **Nuevo PIN de Inventario**.
3. Tocá **Guardar**.

Los PIN no pueden ser los valores que trae el programa por defecto; si lo intentás, avisa "Los PIN no pueden ser los valores por defecto". No se puede seguir sin definir los dos PIN. Elegí valores propios y no los compartas.

### Qué es el código de acceso de Facturación e Inventario
Al tocar **Facturación** o **Inventario** en el menú, aparece un cuadro "Acceso a Facturación" o "Acceso a Inventario" que pide "Ingrese su código de acceso". Es el PIN de cada usuario (el que se define en el primer ingreso).
1. Escribí el código en **Código**.
2. Tocá **Aceptar** (o Enter).

Si es incorrecto, dice "Código inválido". Con **Cancelar** volvés al Inicio. Los demás módulos no piden código.

### Qué veo en la pantalla de Inicio
El Inicio dice "Bienvenido a SolutionsCars" y muestra:
- Tarjetas de acceso rápido a cada módulo, entre ellas **Planilla Diaria** ("Caja del día"), que lleva directo a la caja de Facturación. La tarjeta de Configuración solo aparece para administradores.
- Un aviso de vencimientos (por ejemplo "3 vencidos · 2 en los próximos 7 días") con **Ver detalle →**, que abre Vencimientos.
- Si el certificado de AFIP está vencido o por vencer, una tarjeta "Certificado AFIP vencido" con **Renovar certificado AFIP** y **Configuración →**.
- Un panel **ACTIVIDAD RECIENTE** con los últimos hechos del sistema (clientes nuevos, recepciones, facturas, remitos y presupuestos, stock actualizado, vencimientos próximos). Si no hay nada, dice "Sin actividad reciente".

### Qué atajos de teclado tiene SolutionsCars
- **F5**: actualiza la pantalla actual (en el Inicio, vuelve a cargar los datos).
- **Ctrl + S**: guarda, en las pantallas que lo permiten (por ejemplo, la planilla de un proveedor).
- **Enter**: en la pantalla de ingreso, equivale a Iniciar Sesión.
- **Escape**: cierra los paneles de sugerencias de los campos de búsqueda de clientes y vehículos.

### Cómo cierro sesión o salgo del programa
Tocá **Salir** (arriba en el Inicio, o **Salir del programa**). El programa pregunta si querés **Cerrar sesión** (volver a la pantalla de ingreso), **Cerrar programa** o **Cancelar**.

### Dónde guarda SolutionsCars mis datos
Todo se guarda en la misma computadora, junto a la carpeta del programa:
- La base de datos está en la carpeta db, en el archivo solutionscars.db.
- Las copias de seguridad están en la carpeta backups.
- Los Excel que exportás desde Reportes están en la carpeta data.

## Clientes y Vehículos

El módulo **Clientes y Vehículos** tiene tres pestañas: **Clientes**, **Vehículos** y **Proveedores**. Cada una tiene su formulario para cargar (NUEVO CLIENTE, NUEVO VEHÍCULO, NUEVO PROVEEDOR) y su lista debajo (CLIENTES REGISTRADOS, VEHÍCULOS REGISTRADOS, PROVEEDORES REGISTRADOS). Las listas se recorren con **Página anterior** y **Página siguiente**.

### Cómo agrego un cliente en SolutionsCars
1. Entrá a **Clientes y Vehículos** y quedate en la pestaña **Clientes**.
2. Completá **Nombre** (es lo único obligatorio), **Teléfono**, **Email**, **Dirección** y **DNI / CUIL**.
3. Elegí la **Condición frente al IVA**: Responsable Inscripto, Consumidor Final, Monotributista, Exento o Sujeto No Alcanzado.
4. Tocá **Guardar cliente**.

El programa muestra "Cliente agregado". Si falta el nombre, dice "El nombre es obligatorio". Con **Limpiar** se vacía el formulario.

### Cómo corrijo los datos de un cliente en SolutionsCars
1. En la lista de clientes, tocá el ícono de editar de la fila. Los datos pasan al formulario.
2. Cambiá lo que necesites.
3. Tocá **Guardar cliente**. Dice "Cliente actualizado".

### Cómo busco un cliente en SolutionsCars
Escribí en el cuadro **Buscar** (dice "Escriba nombre o DNI"). La lista se filtra con lo que tipeás.

### Cómo veo los vehículos de un cliente
En la fila del cliente aparece la cantidad ("2 vehículo(s)") y el botón **Ver vehículos**. Al abrirlo se despliegan los vehículos asociados con sus datos. Desde ahí podés tocar **+ Agregar vehículo** (te lleva al formulario con ese cliente elegido), el ícono de editar vehículo o el de eliminar vehículo. Si no tiene vehículos, dice "Sin vehículos asociados".

### Cómo elimino un cliente en SolutionsCars
1. En la fila del cliente, tocá el ícono de eliminar.
2. El programa pregunta "¿Mover «nombre» a la papelera?". Confirmá.

El cliente no se borra: queda en la papelera y se puede restaurar. Si el cliente tiene vehículos o documentos, no se puede eliminar: el programa avisa "No se puede eliminar el cliente: tiene N vehículo(s) y N documento(s) asociados. Elimine o reasigne esos registros primero.".

### Cómo agrego un vehículo en SolutionsCars
1. Pasá a la pestaña **Vehículos** (o tocá **+ Agregar vehículo** en la fila de un cliente).
2. Elegí el **Cliente** (escribí el nombre o elegí una sugerencia).
3. Completá **Dominio** (por ejemplo AAA123 o AA123BB), **Marca**, **Modelo**, **Año** y **Kilometraje**.
4. En DATOS TÉCNICOS cargá **N° Cilindros**, **N° Motor**, **N° Regulador** y **N° Chasis** (sirven para los vehículos con GNC).
5. En VENCIMIENTOS cargá **Vto. Oblea** y **Vto. P.H.** con el formato dd/mm/aaaa.
6. Tocá **Guardar vehículo**.

Son obligatorios el dominio, el cliente, la marca y el kilometraje. Dice "Vehículo agregado" al guardar. El dominio no puede tener más de 10 caracteres, y año, kilometraje y cilindros tienen que ser números enteros. El kilometraje va de 0 a 9.999.999 y, al editar un vehículo, no puede ser menor al último registrado.

En la lista, un vehículo con cilindros, motor o regulador sin cargar muestra la leyenda "datos incompletos" debajo del dominio.

### Qué pasa si el dominio no tiene el formato argentino
Si el dominio no coincide con AAA123 ni con AA123BB, el programa pregunta "El dominio no coincide con el formato argentino (AAA123 o AA123BB). ¿Guardar igual? (motos, importados u otros casos)". Con **Guardar igual** se guarda como lo escribiste.

### Qué pasa si el dominio ya existe
Si ya hay un vehículo con ese dominio, dice "Ya existe un vehículo con dominio …". Si el vehículo existente está en la papelera, el programa pregunta "El dominio … pertenece a un vehículo eliminado. ¿Restaurarlo?" y ofrece **Restaurar**.

### Cómo corrijo o elimino un vehículo
- Para corregir, tocá el ícono de editar de la fila, cambiá los datos y tocá **Guardar vehículo** ("Vehículo actualizado").
- Para eliminar, tocá el ícono de eliminar y confirmá "¿Mover el vehículo … a la papelera?". Queda en la papelera ("Vehículo movido a la papelera").

### Cómo uso la papelera de clientes, vehículos y proveedores
Cada pestaña tiene un botón **Papelera** con un número que indica cuántos elementos hay. Al abrirla se ve la lista de lo eliminado con su fecha ("Eliminado"). Para recuperar uno, tocá **Restaurar** y confirmá.
- Un vehículo no se puede restaurar si su cliente está en la papelera: primero restaurá al cliente ("No se puede restaurar el vehículo: el cliente está en la papelera. Restaurá el cliente primero.").
- Un cliente no se puede restaurar si ya hay un cliente activo con el mismo DNI o CUIT: el programa avisa "Ya hay un cliente activo con el DNI/CUIT …".
- Un cliente que está en la papelera no se puede duplicar cargando de nuevo el mismo DNI.
- Si la papelera acumula muchos elementos viejos, el programa sugiere purgar los de más de 1 año para mantener la base liviana.

### Cómo agrego un proveedor en SolutionsCars
1. Pasá a la pestaña **Proveedores**.
2. Completá **Nombre** y **Alias** (los dos son obligatorios), y si querés **Teléfono**, **Email**, **Dirección** y **Horario de atención** (por ejemplo "Lun a Vie 8 a 17, Sáb 8 a 12").
3. Tocá **Guardar proveedor**.

Dice "Proveedor agregado". Si falta el nombre, "El nombre es obligatorio"; si falta el alias, "El alias es obligatorio".

### Cómo veo, edito o elimino un proveedor
Cada proveedor es una tarjeta con cuatro íconos: **Ver detalles** (muestra dirección, contacto y horario), **Planillas** (abre su planilla tipo Excel), **Editar** y **Eliminar**. Eliminar pregunta "¿Mover «nombre» a la papelera?" y lo manda a la papelera, de donde se restaura. Si el proveedor no tiene datos de contacto, la tarjeta dice "Sin datos de contacto".

## Planilla de un proveedor

### Cómo abro la planilla de un proveedor
1. En **Clientes y Vehículos** → **Proveedores**, tocá el ícono **Planillas** de la tarjeta del proveedor.
2. Se abre la planilla en pantalla completa. Si el proveedor todavía no tiene ninguna, dice "Este proveedor no tiene planillas".
3. Para salir, tocá **Volver**. Si hay cambios sin guardar, el programa pregunta qué querés hacer ("Cambios sin guardar. ¿Qué deseas hacer?") y podés descartarlos.

La planilla funciona como una hoja de Excel: se guarda dentro del programa, separada por pestañas, una por tema (por ejemplo, la lista de precios de ese proveedor).

### Cómo cargo datos y fórmulas en la planilla
1. Tocá una celda y escribí un valor, o una fórmula que empiece con =. Confirmá con **Enter** o con el botón de confirmar; con **Escape** o el botón de cancelar se descarta.
2. La barra de fórmulas muestra la referencia de la celda (por ejemplo B3) y su contenido ("Escribe un valor o fórmula...").
3. Tocá **Guardar** (o Ctrl + S). Dice "Planilla guardada".

Las fórmulas soportan 8 funciones, en español o en inglés: SUMA (SUM), PROMEDIO (AVERAGE), SI (IF), MAX, MIN, CONTAR (COUNT), REDONDEAR (ROUND) y ABS. Si el cálculo es demasiado grande, el programa lo corta y avisa "El cálculo tardó demasiado y se cortó".

### Cómo doy formato a las celdas de la planilla
La barra de herramientas tiene: Deshacer (Ctrl+Z), Rehacer (Ctrl+Y), Copiar (Ctrl+C), Pegar (Ctrl+V), Insertar fila arriba, Borrar fila(s), Negrita, Cursiva, Color de texto, Color de fondo, Alinear a la izquierda, Centrar, Alinear a la derecha, Bordes, Formato de número y Ancho de columna.
- El formato de número ofrece General, Entero, Número, Moneda y Porcentaje, con formato argentino.
- El ancho de columna va de 3 a 40; vacío usa el ancho por defecto.
- Borrar filas no pide confirmación, pero Ctrl+Z lo deshace.

### Cómo manejo las pestañas de una planilla
- **Nueva pestaña**: escribí el nombre y tocá **Crear**. Hay un máximo de 20 pestañas activas por proveedor y el nombre puede tener hasta 31 caracteres.
- **Renombrar**: cambia el nombre de la pestaña.
- **Enviar a la papelera**: pregunta "¿Enviar la pestaña «nombre» a la papelera?". Desde la papelera de pestañas se puede **Restaurar**.

### Cómo exporto e importo una planilla con Excel
- **Exportar** guarda todas las pestañas en un archivo .xlsx. **Exportar y abrir** lo guarda y lo abre.
- **Importar** lee las hojas de un archivo de Excel (.xlsx) como pestañas nuevas. Antes de crear nada, el programa muestra un resumen ("Se van a crear N pestañas") con los avisos y lo que queda afuera: **Aceptar** crea, **Cancelar** no toca nada. Si ya tenés 20 pestañas, no hay lugar para importar.

### Qué pasa si dos personas editan la misma planilla
Si la planilla se modificó desde otra ventana, al guardar aparece "Conflicto de versión: la planilla fue modificada en otra ventana. Podés recargar (se pierden los cambios locales) o cancelar".

## Inventario

### Cómo entro a Inventario
Tocá **Inventario** en el menú e ingresá tu código de acceso (PIN de Inventario). Arriba hay tres tarjetas: **Stock OK**, **Stock Medio** y **Stock Bajo**, cada una con la cantidad de productos en ese estado. Al tocar una tarjeta se abre su lista, con un buscador ("Buscar en este nivel (SKU / descripción)") y el botón **Ver en la tabla**.

### Cómo agrego un producto al inventario
1. En el formulario **NUEVO PRODUCTO**, completá **SKU** y **Descripción** (los dos son obligatorios).
2. Elegí la **Categoría** (Lubricantes, Filtros, Repuestos, Herramientas u Otros).
3. Completá **Cantidad**, **Stock Mín.** (si lo dejás vacío queda en 5), **P. Costo**, **Proveedor** y **Transporte**.
4. Tocá **Guardar producto**. Dice "Producto agregado".

**P. Venta** no se escribe acá: es de solo lectura y dice "Se edita en Lista de precios". El precio de venta se cambia en Lista de Precios (ver "Cómo vinculo un producto con Lista de Precios"). Si el SKU ya existe en otro producto, avisa "El SKU ya existe en otro producto". Cantidad, stock mínimo y costo no pueden ser negativos.

### Cómo genero un código interno (SC000001) para un producto sin código
1. Dejá vacío el campo **SKU**.
2. Tocá **Generar código**. El programa completa el SKU con el próximo código propio: SC000001, SC000002, etc.
3. Terminá de cargar el producto y tocá **Guardar producto**.

El código no se guarda hasta que guardás el producto. Si el SKU ya tiene un valor, avisa "El SKU ya tiene un valor. Borrálo si querés generar uno interno.".

### Cómo imprimo etiquetas con código de barras
1. En la lista de productos, marcá los productos con la casilla de la izquierda (o la casilla del encabezado para marcar todos).
2. Tocá **Imprimir seleccionados**, o **Imprimir todos** para todo el inventario.
3. En "Códigos de barras" elegí **Abrir** o **Imprimir**, y **Cerrar** al terminar.

Si no marcaste ninguno, dice "Seleccioná al menos un producto". El PDF lleva códigos de barras para leer con el escáner en Inventario.

### Cómo cargo un producto con escáner de código de barras
1. Hacé foco en el campo **SKU** y escaneá el código.
2. Si el SKU ya existe, el programa avisa "SKU existente. Escanear nuevamente para cargar." y, al escanear de nuevo, carga el producto para editarlo.
3. Si el SKU no existe, dice "SKU '…' no encontrado. Completá los datos para crear nuevo producto.".
4. Si el producto está en la papelera, avisa que se usa el formulario o se escanea de nuevo para restaurarlo.

### Cómo corrijo un producto
1. Tocá el ícono de editar en la fila. Los datos pasan al formulario y el botón pasa a **Guardar cambios**.
2. Cambiá lo necesario y guardá. Dice "Producto actualizado".

Si el stock cambió mientras editabas (por ejemplo por una venta), avisa "El stock cambió mientras editabas (ahora hay N). Revisá la cantidad.".

### Cómo elimino y restauro un producto
- Tocá el ícono de eliminar y confirmá "¿Mover «producto» a la papelera?". No se borra: queda en la papelera ("Producto movido a la papelera").
- El botón **Papelera** (con un número) abre la lista de eliminados. Con **Restaurar** vuelve al inventario; el programa avisa "Los precios pueden estar desactualizados. Revise y ajuste si es necesario después de restaurar.".

### Qué significan OK, MEDIO y BAJO en el stock
Cada producto muestra una etiqueta de color según su cantidad y su stock mínimo:
- **BAJO** (rojo): la cantidad es igual o menor al stock mínimo.
- **MEDIO** (naranja): la cantidad supera el mínimo pero no llega a una vez y media el mínimo (hasta 1,5 veces).
- **OK** (verde): la cantidad supera 1,5 veces el stock mínimo.

Por ejemplo, con stock mínimo 10: de 0 a 10 es BAJO, de 11 a 15 es MEDIO y desde 16 es OK.

### Cómo busco, filtro y oculto columnas en Inventario
- El cuadro **Buscar** filtra por SKU, descripción y otros datos del producto; **Limpiar búsqueda** y **Quitar filtro** vuelven a la lista completa.
- Los ojos de las columnas **P. Costo** y **P. Venta** muestran u ocultan esos precios.
- Un ícono de enlace cortado junto al precio de venta dice "Sin vínculo con Lista de precios".

## Lista de Precios

La Lista de Precios es la lista de trabajos y servicios del taller con sus precios, organizada en secciones. No es el stock: el stock de repuestos está en Inventario.

### Qué secciones trae la Lista de Precios
Trae 16 secciones ya creadas: Distribución, Embrague, Tapa de Cilindro, Motor Completo, Tren Delantero, Frenos, Otros, Chequeos Pre y Post Compra, Cilindros, Mezcladores, Electrónica AEB 5ta, Repuestos del AIV48 y del V10, Válvulas, Kit de Diafragmas, Varios y Cuñas Especiales VS Modelos. Casi todas tienen las columnas PRODUCTO, PUBLICO, SERVICIO PUBLICO y CONCESIONARIA; la de Cilindros tiene PRODUCTO, MTR, COMBO DE 3RA, COMBO DE 5TA y COMENTARIO. Se filtran con **Filtrar por sección** ("Todas las secciones") y se busca con **Buscar producto**.

### Cómo agrego un producto a una sección
1. En la sección, tocá **Agregar producto**. Se abre "Nuevo producto" con las columnas de esa sección.
2. Completá los datos.
3. Si querés, en "Producto de Inventario (opcional)" elegí el producto de Inventario con el que se vincula.
4. Tocá **Guardar**.

### Cómo cambio un producto de la lista
Tocá la celda de la fila ("Click para editar"). Se abre el formulario de esa fila; cambiá los valores y tocá **Guardar**.

### Cómo elimino un producto de la lista y lo recupero
1. Tocá el ícono de eliminar de la fila ("Eliminar producto").
2. Aparece un aviso con **DESHACER** por unos segundos.
3. Si lo cerraste, abrí **Papelera**, marcá los productos y tocá **Restaurar seleccionados**. El producto vuelve al final de su sección.

En la papelera también está **Vaciar papelera**, que pide confirmación ("¿Eliminar permanentemente N producto(s) de la papelera? No se podrán recuperar.") y borra para siempre.

### Cómo agrego o edito una sección
- **Agregar Sección**: escribí el **Nombre** (obligatorio) y las **Columnas** separadas por coma (por ejemplo PRODUCTO, PUBLICO, CONCESIONARIA; hace falta al menos una) y tocá guardar.
- **Editar sección**: cambia el nombre y las columnas.
- Las secciones no se pueden eliminar: dice "Las secciones no se pueden eliminar. Elimine productos individualmente.".

### Cómo cambio el orden de los productos
Tocá **Ordenar**, arrastrá las filas ("Arrastrar para ordenar"), y confirmá con **Aplicar orden** o descartá con **Cancelar orden**.

### Cómo imprimo o guardo en PDF una sección
Cada sección tiene **Imprimir** y **PDF**. **PDF** abre una vista previa y permite guardar el archivo; **Imprimir** la envía a la impresora o abre el PDF para imprimirlo con Ctrl+P.

### Cómo ajusto los precios de varios productos a la vez
1. Tocá **Ajustar precios**.
2. Elegí la **Sección**. Opcionalmente escribí en "Filtrar filas (opcional)" para limitar a ciertos productos (vacío = toda la sección).
3. Escribí el **Porcentaje**, elegí el **Tipo** (Aumentar o Disminuir) y marcá las **Columnas** de precio a ajustar.
4. Tocá la vista previa: dice cuántas filas y celdas cambian y cuántas celdas no numéricas se omiten.
5. Tocá **Aplicar**.

El porcentaje tiene que ser un número positivo, y para Disminuir tiene que ser menor a 100. Si el producto está vinculado a Inventario, su precio de venta se actualiza con la columna PUBLICO.

### Cómo vinculo un producto con Lista de Precios
El precio de venta de un producto de Inventario sale de la columna PUBLICO de la fila de la Lista de Precios con la que está vinculado.
- Para vincular uno: al agregar o editar una fila, elegí el producto en "Producto de Inventario (opcional)". Con "Sin vínculo (mano de obra / servicio)" se desvincula. Una fila vinculada muestra "Vinculado a Inventario".
- Para vincular varios: tocá **Vincular con Inventario**. El programa propone coincidencias exactas entre el nombre de la fila y la descripción o el SKU del producto; revisalas y tocá **Confirmar vínculos**.
- Si los precios de la fila y del producto son distintos, pregunta "¿Cuál queda?" con **Usar Inventario** o **Usar PUBLICO**.

### Cómo vacío toda la Lista de Precios
**Limpiar** mueve todos los productos de todas las secciones a la papelera, previa confirmación ("¿Mover todos los productos de todas las secciones a la papelera? Después se pueden restaurar."). No borra nada definitivamente.

## Recepción de vehículos

La Recepción registra el ingreso de un vehículo al taller y genera el comprobante de entrada en PDF. Tiene dos pestañas: **Nuevo Comprobante** y **Comprobantes Generados**.

### Cómo registro el ingreso de un vehículo
También se pregunta como: ¿Cómo recibo un auto? El auto entra por Recepción.

1. En **Nuevo Comprobante**, elegí el **Cliente** (escribí el nombre o elegí una sugerencia). Si es nuevo, completá su **Teléfono**, **Email** y **Dirección**.
2. Elegí el **Vehículo** del cliente, o tocá **+ Vehículo nuevo** y completá **Dominio**, **Marca**, **Modelo**, **Año**, **Cilindros**, **Nº motor** y **Nº regulador**.
3. Cargá el **Kilometraje**.
4. Revisá **Ingreso** (viene con la fecha y hora actuales, formato DD/MM/AAAA HH:MM). **Egreso** es opcional: se deja vacío mientras el vehículo sigue en el taller.
5. Indicá si usó **Grúa** (No o Sí) y el **Chasis**.
6. Escribí la **Descripción del trabajo** y las **Observaciones**.
7. Hacé la inspección visual y los niveles (ver las preguntas siguientes).
8. Tocá **Generar comprobante PDF**.

Muestra la vista previa y permite guardar el PDF (**Descargar**). Si falta el cliente o el vehículo, avisa "Indique cliente y vehículo (existente o nuevo)". Si el egreso es anterior al ingreso, dice "El egreso no puede ser anterior al ingreso".

### Qué avisa Recepción si el cliente o el dominio ya existen
- Si ya hay un cliente con el mismo teléfono, pregunta "Ya existe «nombre» con ese teléfono. ¿Usarlo?" con **Usar existente** o **Crear igual**.
- Si el dominio ya existe, pregunta "Ya hay un vehículo con dominio …. ¿Usarlo?". Si pertenece a otro cliente, ofrece **Reasignar y usar**. Si está en la papelera, ofrece **Restaurar y usar**.
- Si el dominio no tiene formato argentino, pregunta "¿Guardar igual? (motos, importados u otros casos)".
- Si los datos de contacto del cliente cambiaron, pregunta "¿Actualizar la ficha del cliente?" con **Solo esta vez** como alternativa.

### Cómo hago la inspección visual del vehículo
En INSPECCIÓN VISUAL tocá cada ítem para cambiar su estado. Cada toque rota entre tres: gris (sin revisar) → verde (OK) → rojo (requiere atención) → gris. Los ítems son:
- Aceite: Motor, Caja, Diferencial.
- Líquidos: Refrigerante, Freno, Hidráulico, Lava Vidrios.
- Luces: Interior, Intermitentes, Posición, Luz Baja, Luz Alta, Baliza, Stop.
- Neumáticos: Del. Izq., Del. Der., Tras. Izq., Tras. Der., Repuesto.
- Frenos: Delantero, Trasero, De Mano.
- Otros: Limpiavidrios, Bocina, Espejos, Cinturón, Llave, Tuerca Anti-robo.

En el comprobante, los ítems marcados en rojo aparecen como "REQUIERE ATENCIÓN".

### Cómo registro los niveles de líquidos y aceite
En NIVELES DE LÍQUIDOS Y ACEITE elegí **Lleno**, **Medio** o **Bajo** para Aceite Motor, Aceite Caja, Aceite Diferencial, Refrigerante, Líquido Freno, Líquido Hidráulico y Lava Vidrios.

### Cómo veo, busco y cambio el estado de un comprobante
1. Entrá a **Comprobantes Generados**. La lista (N° Orden, Cliente, Vehículo, Fecha, Estado, Acciones) se pagina de a poco.
2. Buscá por cliente, vehículo o fecha (DD/MM/YYYY) en el cuadro de búsqueda; **Actualizar** recarga la lista.
3. Tocá el estado de la fila ("Clic para cambiar estado") y elegí el nuevo.

Los estados y sus cambios posibles:
- **Pendiente** (naranja): puede pasar a En Proceso, Completado o Cancelado.
- **En Proceso** (azul): puede pasar a Completado o Cancelado.
- **Completado** (verde): es final, "Estado final - Sin cambios permitidos".
- **Cancelado** (rojo): solo puede volver a Pendiente.

Pasar a Cancelado pide confirmar ("Confirmar Cancelación").

### Cómo veo el detalle, edito, regenero el PDF o elimino un comprobante
- **Ver detalles** abre "Detalle Orden …" con los datos del cliente, el vehículo, ingreso y egreso, grúa, descripción del trabajo, inspección y observaciones. Desde ahí: **Editar** (carga la orden en el formulario de Nuevo Comprobante), **Regenerar PDF** (si perdiste el archivo) y **Cerrar**.
- **Eliminar comprobante** pide "Confirmar Eliminación" y avisa que no se puede deshacer.

## Facturación

### Cómo entro a Facturación
Tocá **Facturación** en el menú e ingresá tu PIN de Facturación. La pantalla tiene tres pestañas: **Documentos**, **Historial** y **Caja**. Arriba se ve el modo de AFIP: "PRODUCCIÓN — Emisión con CAE real" o "HOMOLOGACIÓN — Emisión de prueba".

### Qué tipos de documento puedo crear y para qué sirve cada uno
- **Factura A**: para clientes Responsable Inscripto. Exige DNI / CUIT del cliente; el IVA (21 %) se suma al total. Se emite con CAE de AFIP.
- **Factura B**: para consumidor final, exento, monotributista o sujeto no alcanzado. Los precios cargados son finales (IVA incluido). Se emite con CAE de AFIP. No se puede hacer una Factura B a un Responsable Inscripto: avisa que corresponde Factura A.
- **Remito**: documento de entrega. Descuenta stock y entra a Caja, pero no se envía a AFIP.
- **Presupuesto**: cotización. No descuenta stock ni entra a Caja, ni se envía a AFIP.

SolutionsCars no tiene un tipo de documento Nota de Crédito.

### Cómo creo un documento en SolutionsCars
1. En **Documentos**, en NUEVO DOCUMENTO → DATOS PRINCIPALES, elegí el **Tipo Documento**.
2. Elegí el **Cliente** (escribí el nombre o elegí una sugerencia). Se completan solos el **DNI / CUIT** y la **Condición frente al IVA**. Opcionalmente elegí el **Vehículo** del cliente.
3. Elegí el **Método de pago**: Efectivo, Transferencia, Débito, Crédito o QR.
4. Escribí **Atendido por** y, si hace falta, **Observaciones**.
5. En ITEMS DEL DOCUMENTO cargá cada ítem (ver la pregunta siguiente) y tocá **Agregar**.
6. Revisá el **Total** y tocá **Guardar**.

Si no elegiste el tipo, avisa "Seleccione tipo de documento"; si no agregaste ítems, "Agregue al menos un item". Si dejaste un producto escrito sin agregar, el programa pregunta "Hay un producto en el formulario que aún no se agregó a la lista. ¿Desea agregarlo antes de guardar?".

### Cómo agrego ítems a un documento
1. En **Producto (escriba SKU o descripción)**, elegí un producto del inventario, o escribí un texto libre para un ítem sin stock.
2. Elegí la **Categoría**: Repuestos (la que viene por defecto), GNC, Reparaciones, Lubricentro, P.H. u Oblea.
3. Completá **Cant.** y **P. Unit.**.
4. Tocá **Agregar**.

La cantidad tiene que ser mayor a 0 y el precio no puede ser negativo. Con precio 0 el programa pregunta "El precio del ítem es 0$" y ofrece **Cargar precio** o **Agregar con $0**. Antes de guardar valida que haya stock de cada producto.

### Qué hacen los botones Guardar, Imprimir y Limpiar
- **Guardar**: registra el documento. En una Factura A o B pide el CAE a AFIP; en cualquier documento que no sea Presupuesto descuenta el stock y registra la venta en Caja.
- **Imprimir**: arma el PDF de lo que está en el formulario para ver, guardar o imprimir, sin registrar el documento. Sirve para mostrar un presupuesto o probar.
- **Limpiar**: vacía el formulario.

### Cómo emito una factura electrónica (Factura A o B)
También se pregunta como: ¿Cómo hago una factura B? ¿Cómo hago una factura A? ¿Cómo facturo con AFIP en SolutionsCars?
1. Cargá el documento como se explicó y tocá **Guardar**.
2. En producción aparece "Facturar en AFIP Producción" con la pregunta "¿Confirma la emisión de …?". Avisa que el comprobante será registrado en AFIP y no podrá eliminarse. Tocá **Confirmar y Emitir** (con **Descargar borrador** podés bajar antes el PDF).
3. En modo homologación avisa "AFIP está configurado en MODO HOMOLOGACIÓN (pruebas)": el CAE es de prueba y la factura no tiene validez fiscal. Tocá **Continuar en homologación** si es lo que querés.
4. El programa se conecta con AFIP ("Conectando con AFIP...") y, si la autoriza, guarda el documento con su CAE.

El total tiene que ser mayor a cero. Si AFIP rechaza el comprobante, muestra "Factura rechazada por AFIP" con los errores que devolvió, para corregirlos y reintentar. Si el modo de emisión está desactivado por mantenimiento, dice "Emisión de facturas deshabilitada (modo mantenimiento)": no se emite ninguna factura electrónica, pero remitos y presupuestos se guardan normalmente.

### Qué es "PENDIENTE AFIP" y cómo lo resuelvo
También se pregunta como: ¿Qué pasa si se corta internet al facturar? ¿Qué pasa si se cae la conexión con AFIP?
Si no se pudo confirmar la autorización (por ejemplo, se cortó la conexión), el comprobante queda como **PENDIENTE AFIP**: reservado, sin contar como emitido, con el aviso "Use «Verificar en AFIP» en la lista de documentos antes de volver a emitir". Para resolverlo:
1. Tocá el estado de la fila y elegí **Verificar en AFIP**.
2. Si AFIP lo autorizó, el documento se completa con su CAE y pasa a Emitido.
3. Si AFIP no lo tiene autorizado, el programa ofrece **Anular pendiente**, que solo quita la reserva local (no se descontó stock ni caja).

No se puede cambiar a mano un pendiente a Aprobado o Finalizado, ni usar Eliminar para liberar su numeración. Mientras haya un pendiente, no se puede emitir otro igual.

### Qué significan Borrador, Aprobado, Finalizado y Emitido
En la lista **DOCUMENTOS GENERADOS**, cada documento tiene un estado ("Clic para cambiar estado"):
- **Borrador**: estado inicial; puede pasar a Aprobado.
- **Aprobado**: puede volver a Borrador o pasar a Finalizado.
- **Finalizado**: final; pide confirmación ("Esta acción no se puede deshacer") y ya no admite cambios.
- **Emitido**: factura autorizada por AFIP; puede pasar a Borrador, Aprobado o Finalizado.

### Cómo edito un presupuesto o un remito
Solo se pueden editar presupuestos y remitos sin CAE.
1. En la fila del documento, tocá el ícono **Editar documento**. Se carga en el formulario, con un aviso rojo arriba.
2. Cambiá lo necesario y tocá **Guardar cambios**.

Las facturas no se editan.

### Cómo genero o imprimo el PDF de un documento ya guardado
En cada fila hay dos íconos: **Generar PDF** (vista previa para guardar) e **Imprimir**. En una factura con CAE, el PDF incluye el CAE y el código QR.

### Cómo elimino un documento
1. Tocá el ícono **Eliminar documento** de la fila.
2. Leé la advertencia y confirmá "Confirmar Eliminación".

Al eliminar un remito o una factura sin CAE, el stock de los productos vuelve al inventario. Un comprobante ya autorizado por AFIP no se puede eliminar: el programa muestra "NO SE PUEDE ELIMINAR" porque, para anularlo legalmente, hay que emitir una Nota de Crédito (consultá con tu contador).

### Cómo uso el Historial de documentos
En la pestaña **Historial** podés filtrar por Cliente, Vehículo, Categoría (Todas, Repuestos, GNC, Reparaciones, Lubricentro, P.H., Oblea u Otros) y Período (Hoy, Últimos 7 días, Mes en curso o Personalizado, con fecha desde y hasta). Por defecto muestra los últimos 7 días. Abajo se ven RESULTADOS, con el detalle de cada documento y sus importes por categoría, y el **TOTAL GENERAL** del período, que suma solo los comprobantes emitidos.

## Caja diaria

### Cómo abro la planilla del día
1. Entrá a **Facturación** → pestaña **Caja** → **Planilla**, o tocá la tarjeta **Planilla Diaria** del Inicio.
2. Tocá **Abrir Planilla del Dia**.

Si ya hay una abierta, dice "Cierre la planilla actual antes de abrir otra"; si hay varias abiertas, se elige en el desplegable "Planillas abiertas". Si no hay ninguna, el programa muestra "Sin planilla abierta".

### Cómo agrego un movimiento a la planilla
1. En AGREGAR MOVIMIENTO elegí si es **Ingreso** o **Egreso**.
2. Completá **Entidad** (quién pagó o a quién se pagó), **Descripcion**, **Monto** y **Metodo de pago**.
3. Elegí la **Categoria**: Cobranza, Adelanto, Servicios, Proveedores, Impuestos o Varios.
4. Tocá para agregar.

El monto tiene que ser un número mayor a 0. Arriba se ven INGRESOS DEL DIA, EGRESOS DEL DIA y el Balance. Las ventas del día (facturas y remitos) ya registradas en Caja se ven en la planilla, pero no se cargan a mano.

### Cómo cierro la planilla del día
1. Tocá **Cerrar Planilla**.
2. Confirmá "¿Confirmar cierre de la planilla?". Se generan las transacciones en Caja, una por cada movimiento.
3. Dice "Planilla cerrada - Movimientos registrados en Caja".

Si la planilla está vacía, el programa ofrece **Descartar planilla vacía** en lugar de cerrarla. Si reabriste una planilla ya cerrada y la dejaste sin movimientos, pregunta "Cerrar sin movimientos": cerrarla así quita de Caja los movimientos de su cierre anterior.

### Cómo reabro, veo o elimino una planilla cerrada
En HISTORIAL DE PLANILLAS cada planilla cerrada tiene:
- **VER**: el detalle de sus movimientos.
- **REABRIR**: la vuelve a abrir si la cerraste por error; se puede editar y volver a cerrar. Si ya hay otra abierta para el mismo día, hay que cerrarla antes.
- **ELIMINAR**: borra la planilla y sus movimientos del historial, con doble confirmación. Las transacciones de Caja no se borran solas; si hay transacciones vinculadas, el sistema bloquea el borrado.

### Cómo veo y filtro los movimientos de Caja
En **Caja** → **Movimientos** (MOVIMIENTOS DE CAJA) se ven todas las transacciones, con la fecha, el tipo, la descripción, el monto, el método y el usuario. En FILTROS CAJA elegí el **Tipo** (Todos, Ingreso o Egreso), el **Método de pago**, las fechas **Desde** y **Hasta** y tocá **Aplicar**. Abajo se ven TOTAL INGRESOS, TOTAL EGRESOS y BALANCE. Se puede imprimir.

Para borrar una transacción, tocá **Eliminar transacción** y confirmá. Las que vienen de un comprobante no se borran a mano: hay que anular el comprobante.

## Vencimientos

### Cómo funciona Vencimientos
El módulo controla las obleas (anuales) y las pruebas hidráulicas (cada 5 años) de los vehículos, a partir de las fechas **Vto. Oblea** y **Vto. P.H.** cargadas en cada vehículo. Arriba hay cuatro tarjetas, y cada una abre su lista con un buscador ("Buscar (cliente / patente / tipo)"):
- **Vencidos**: requieren atención inmediata (sin aviso).
- **Vencidos avisados**: ya se envió o marcó el aviso.
- **Transcurso del mes**: vencimientos hasta fin de mes.
- **Próximos**: fuera del mes en curso.

Cada ítem muestra el tipo ("Oblea" o "P.H. (5 años)"), el dominio, el cliente y cuánto falta: "Vence en N días", "Vence HOY" o "Vencido hace N días". **Actualizar** recarga los datos. El Inicio avisa los vencimientos de los próximos 7 días y todo lo que ya venció.

### Cómo aviso a un cliente de un vencimiento
En cada ítem hay botones:
- **Enviar WhatsApp (Desktop/Web)**: abre WhatsApp con un mensaje listo para el cliente y pregunta "¿Enviaste el mensaje?"; al confirmar queda marcado como avisado. Si el cliente no tiene teléfono, dice "Cliente sin teléfono registrado".
- **Enviar Email**: muestra la vista previa del correo ("Preview del Email") y se envía desde ahí. Requiere que el correo esté configurado en esta instalación; si el cliente no tiene email, dice "Cliente sin email registrado".
- **Marcar avisado**: lo marca como avisado sin reenviar el mensaje.
- **Desmarcar**: lo quita de "Vencidos avisados".

### Cómo cambio con cuántos días de anticipación se avisa
Un administrador lo cambia en **Configuración** → **ALERTAS DE VENCIMIENTO**: **Días de alerta oblea** (por defecto 30), **Días de alerta PH** (por defecto 60) y **Días de alerta cert. AFIP** (por defecto 60). Tienen que ser números enteros. Tocá **Guardar alertas**.

### Cómo genero la constancia de vencimientos
Tocá **Constancia PDF**. El programa arma un PDF con los vencidos, los del mes y los próximos, y lo muestra en una vista previa.

## Reportes

### Cómo calculo el balance de un período
1. Entrá a **Reportes**.
2. En BALANCE elegí **Día**, **Mes** o **Año** y la fecha correspondiente.
3. Tocá **Calcular**. Se ven **Ingresos**, **Egresos** y el balance, el detalle de transacciones del período ("Detalle del período") y los totales por categoría.
4. **Exportar** genera un Excel del balance; **Imprimir** genera el PDF.

Más abajo, SERVICIOS DEL PERÍODO muestra GNC, Lubricentro y Obleas, y el RESUMEN cuenta Fact. A, Fact. B, Remitos y Presup. del período y en el histórico (las facturas electrónicas son las que tienen CAE).

### Qué estadísticas muestra Reportes
ESTADÍSTICAS muestra: **Clientes**, **Vehículos**, **Repuestos**, **Bajo Stock** y **Órdenes** (recepciones).

### Cómo exporto Inventario y Clientes a Excel
En EXPORTACIONES hay dos botones: **Inventario** (stock de repuestos) y **Clientes y Vehículos** (listado de clientes). Cada uno genera un archivo .xlsx en la carpeta data del programa, avisa "Exportado: ruta" y muestra una vista previa.

## Configuración (solo administradores)

### Cómo cargo los datos de la empresa
En **DATOS DE LA EMPRESA** completá **Nombre del taller**, **Dirección**, **Teléfono** y los datos que salen en los PDF fiscales: **Razón social**, **Ingresos brutos**, **Inicio de actividades** y **Lema pie de factura**. Tocá **Guardar empresa** ("Datos de empresa guardados").

### Cómo configuro AFIP
También se pregunta como: ¿SolutionsCars anda con AFIP? ¿Funciona con ARCA? ¿El sistema del taller factura electrónicamente?
En **AFIP — FACTURACIÓN ELECTRÓNICA**:
1. Escribí el **CUIT** (11 dígitos) y el **Punto de venta**.
2. Tocá **Importar .crt** e **Importar .key** y elegí los archivos del certificado y la clave privada. Hay que importar los dos para completar el par ("Certificado y clave AFIP importados correctamente").
3. Tocá **Guardar AFIP**.

El modo viene en **Homologación (prueba)**. Con **Cambiar a Producción** el programa pide confirmar, porque desde ahí las facturas se emiten con CAE real y hay que importar el certificado y la clave de producción antes de emitir. Con **Cambiar a Homologación** se vuelve al modo de prueba. El certificado importado se avisa en el Inicio cuando está por vencer.

### Cómo hago una copia de seguridad
En **BACKUP DE BASE DE DATOS** tocá **Hacer backup ahora**. Dice "Creando backup..." y después "Backup creado exitosamente". Abajo se ve el "Último backup" y la lista de "Backups guardados" con fecha y tamaño.

El backup automático viene desactivado: se activa con **Backup automático** y se elige la **Hora (HH:MM)** (por defecto 02:00) con **Guardar hora**. El programa conserva los últimos 7 backups automáticos, 10 manuales y 3 de seguridad; los más viejos se borran solos. También hace un backup antes de actualizar y antes de migrar la base.

### Cómo restauro una copia de seguridad
1. En la lista de backups, tocá **Restaurar este backup**.
2. Leé el aviso: reemplaza la base de datos actual, antes se guarda un backup de seguridad y al terminar la aplicación se reinicia. Confirmá con **Restaurar**.
3. Esperá "Restaurando…" y no cierres la aplicación. Dice "Backup restaurado".

Con **Eliminar backup** se borra una copia de la lista.

### Cómo uso la nube para los backups
En **NUBE**:
1. Tocá **Conectar a la Nube**. Se abre la autorización con tu cuenta de Google: abrí la URL, autorizá la app, pegá el código en "Código de autorización" y tocá **Conectar**. Dice "Nube conectada".
2. Para subir cada backup automáticamente, activá **Subir cada backup a la nube**.
3. Los backups de la nube se ven en "Backups en la nube" y se restauran con **Restaurar desde la nube**.
4. **Desconectar** quita la cuenta.

Los backups en la nube van cifrados. Si reinstalás Windows, necesitás la clave de recuperación para abrirlos: tocá **Exportar clave de recuperación** y guardala en un lugar seguro fuera de la computadora (pendrive, impresa o gestor de contraseñas). Quien tenga la clave puede descifrar los backups.

### Cómo actualizo SolutionsCars
1. En **ACTUALIZACIONES** tocá **Buscar actualizaciones**. Si estás al día, dice "Estás en la última versión (2.4.0)".
2. Si hay una nueva, dice "Actualización disponible: Se descargará e instalará automáticamente. ¿Continuar?". Tocá **Actualizar**.
3. El programa hace un backup previo (si falla, pregunta si querés actualizar igual), descarga el instalador y verifica su firma y su integridad (SHA-256). Si algo no se puede verificar, no instala nada.
4. SolutionsCars se cierra solo para reemplazar los archivos y se vuelve a abrir cuando termina; puede tardar uno o dos minutos. No lo abras vos.

Si el antivirus bloquea la descarga, agregá una excepción para SolutionsCars y probá de nuevo.

## Problemas comunes y preguntas frecuentes

### ¿Olvidé la contraseña o necesito otro usuario?
El programa no tiene pantalla para recuperar contraseñas ni para crear usuarios. Pedíselo a quien instaló o administra el sistema.

### ¿Cada cuánto conviene hacer una copia de seguridad?
Lo ideal es activar el backup automático y, además, hacer uno manual siempre antes de actualizar o de una tarea grande. Las copias se guardan en la carpeta backups.

### ¿Se puede usar en red con varias computadoras?
Por defecto el programa usa una base de datos SQLite local, en una sola computadora. El uso con base PostgreSQL es una configuración técnica que se hace en la instalación.

### ¿Qué hago si AFIP rechaza una factura?
El programa muestra "Factura rechazada por AFIP" con los errores devueltos. Los más comunes: CUIT del cliente incorrecto (la Factura A pide 11 dígitos), condición frente al IVA que no coincide con el tipo de factura, o problemas de conexión. Corregí el dato y reintentá; si persiste, anotá el mensaje y consultá con tu contador.

### ¿Por qué no me deja facturar en SolutionsCars?
También se pregunta como: No me deja facturar. No puedo emitir la factura.
Revisá, en este orden:
- Que hayas ingresado el PIN de Facturación.
- Que el total sea mayor a cero.
- Que no diga "Emisión de facturas deshabilitada (modo mantenimiento)".
- Que no haya un comprobante igual en **PENDIENTE AFIP**: primero usá **Verificar en AFIP**.
- Que el tipo corresponda: a un Responsable Inscripto se le hace Factura A, no B, y la Factura A exige el DNI / CUIT del cliente.
- Que el certificado de AFIP esté importado y vigente (en producción, el de producción).
Si AFIP rechaza el comprobante, el programa muestra "Factura rechazada por AFIP" con los errores para corregirlos y reintentar.

### ¿Qué es la homologación en SolutionsCars?
La homologación es el modo de prueba de la facturación electrónica. En ese modo el programa habla con los servidores de prueba de AFIP, y el CAE que se obtiene es de prueba: la factura no tiene validez fiscal. En producción, en cambio, las facturas se emiten con CAE real.
- Arriba de la pantalla de Facturación se ve el modo: "HOMOLOGACIÓN — Emisión de prueba" o "PRODUCCIÓN — Emisión con CAE real".
- Al guardar una Factura A o B en homologación, el programa avisa "AFIP está configurado en MODO HOMOLOGACIÓN (pruebas)" y hay que tocar **Continuar en homologación** para seguir.
- El programa viene en homologación por defecto.
- Solo un administrador cambia el modo, en **Configuración** → **AFIP — FACTURACIÓN ELECTRÓNICA**, con el botón **Cambiar a Producción** (o **Cambiar a Homologación** para volver). Pasar a producción pide confirmar y, antes hay que importar el certificado (.crt) y la clave (.key) de producción en esa misma pantalla. El modo no cambia solo.

### ¿Qué es el CAE?
También se pregunta como: ¿Qué es el CAE en SolutionsCars? ¿Para qué sirve el CAE de la factura?
Es el Código de Autorización Electrónico que AFIP asigna a cada factura electrónica. El programa lo obtiene al guardar una Factura A o B y lo imprime en el PDF.

### ¿Qué pasa si elimino una factura que ya tiene CAE?
No se puede: el programa no lo permite. Para anularla hay que emitir una Nota de Crédito; consultá con tu contador.

### ¿Puedo mostrar un presupuesto sin guardarlo?
Sí. Con **Imprimir** se arma el PDF sin registrar el documento. Un Presupuesto guardado tampoco descuenta stock ni entra a Caja.

### ¿Por qué mi factura A pide el CUIT?
La Factura A es para clientes Responsable Inscripto y AFIP exige el CUIT de 11 dígitos. En los demás documentos el DNI / CUIT no es obligatorio.

### ¿Qué hago si el programa dice "No se pudo verificar la base de datos" al abrir?
Revisá la conexión y la configuración de la base y volvé a abrir la aplicación. Si dice "No se actualizó la base de datos" por un backup previo fallido, la base quedó intacta: corregí el problema del backup y reabrí.

### ¿Qué pasa si se corta la luz en SolutionsCars?
Queda lo que ya se guardó en la computadora. Un formulario sin guardar (sin **Guardar cliente**, sin **Guardar** o sin **Generar comprobante PDF**) no quedó: revisá la lista al abrir de nuevo. Si se cortó internet mientras se guardaba una Factura A o B, el comprobante puede haber quedado como PENDIENTE AFIP: verificalo antes de emitir otro. La planilla del día, si no llegaste a cerrarla, sigue abierta. Si la base no abre, un administrador puede restaurar una copia de seguridad desde Configuración.

### ¿Se puede deshacer en SolutionsCars?
No hay un botón general de Deshacer (la planilla de proveedor sí tiene Deshacer y Rehacer). Los clientes, vehículos, proveedores y productos eliminados van a la papelera y se pueden restaurar. Un producto eliminado de la Lista de Precios muestra **DESHACER** por unos segundos. Para volver atrás del todo, un administrador restaura una copia de seguridad, y eso reemplaza los datos actuales.

### El kilometraje no me deja
El kilometraje tiene que ser un número entero, de 0 a 9.999.999.
- "El kilometraje debe ser un número entero válido": no uses letras ni decimales.
- "El kilometraje no puede ser negativo" o "El kilometraje debe estar entre 0 y 9.999.999".
- "El kilometraje no puede ser menor al último registrado (N km)": en Recepción y al editar un vehículo, el valor tiene que ser igual o mayor que el último registrado. Si el dato anterior estaba mal, corregilo en la ficha del vehículo.

### ¿Dónde veo lo que me deben en SolutionsCars?
SolutionsCars no tiene una pantalla de cuentas corrientes. Lo cobrado y lo pagado del día está en **Facturación** → **Caja**, con ingresos, egresos y balance. Los documentos guardados se buscan en **Historial**, por cliente, vehículo y período, y **Reportes** muestra el balance por día, mes o año.

### ¿Para qué sirve el inventario si ya tengo lista de precios?
El Inventario es la mercadería física y su stock (por ejemplo, un aceite). La Lista de Precios es lo que se cobra por cada trabajo o servicio (por ejemplo, "hacer frenos"), con columnas según el tipo de cliente.

### ¿Puedo abrir dos veces SolutionsCars?
No. Si ya hay una ventana abierta, el programa avisa "Ya hay una instancia de SolutionsCars abierta".

## Glosario

### Qué significan los términos de SolutionsCars
- **SKU**: código único de un producto de Inventario. Los códigos propios empiezan con SC (SC000001).
- **Stock mínimo**: cantidad por debajo de la cual el producto se considera en nivel bajo.
- **Oblea**: la oblea de habilitación del equipo de GNC, de vencimiento anual.
- **P.H.**: la prueba hidráulica del cilindro de GNC, cada 5 años.
- **Remito**: documento de entrega de mercadería; descuenta stock y entra a Caja.
- **Presupuesto**: cotización que no mueve stock ni Caja.
- **CAE**: Código de Autorización Electrónico de AFIP.
- **Homologación**: modo de prueba de AFIP, con CAE sin validez fiscal.
- **PIN**: código de acceso de cada usuario para entrar a Facturación e Inventario.
- **Planilla diaria**: registro de ingresos y egresos del día que, al cerrarse, pasa a Caja.
- **Papelera**: lugar donde quedan los elementos eliminados para poder restaurarlos.
