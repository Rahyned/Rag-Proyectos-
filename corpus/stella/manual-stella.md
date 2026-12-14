# Manual de uso de STELLA

Versión de la aplicación descrita: 1.6.6. Diciembre de 2026. STELLA es un programa de escritorio para Windows que sirve para gestionar un laboratorio odontológico: clientes (odontólogos), proveedores, productos y precios, trabajos, cuentas corrientes, documentos impresos, dashboard e informe mensual. Esta guía se arma tarea por tarea: cada sección responde una pregunta concreta.

## Cómo está organizado STELLA

### ¿Qué es STELLA y qué puedo hacer con el programa?
STELLA guarda en la misma computadora los clientes, los proveedores, los productos con sus precios, los trabajos del laboratorio y las cuentas corrientes. Con esos datos imprime tickets, comandas y comprobantes de pago, muestra un dashboard con indicadores, arma el informe mensual, permite cerrar el mes y hace copias de seguridad.

STELLA no emite facturas electrónicas ni presupuestos: no tiene esas pantallas.

### ¿Qué hay en el menú lateral?
A la izquierda está el menú, con el rol y el usuario arriba (por ejemplo, "Admin [nombre de usuario]"). Los accesos son:
- Dashboard.
- Proveedores.
- Clientes.
- Productos.
- Trabajos.
- Cuentas Corrientes.
- Informe Mensual.
- Configuración.
- Cerrar Sesión, al final.

Los dos roles (Admin y Consultor) ven el mismo menú. Cambia lo que se puede hacer dentro de cada pantalla.

### ¿Qué puede hacer cada rol?
STELLA tiene dos tipos de cuenta:
- **Admin**: puede ver todo, agregar, editar, eliminar, importar, generar documentos, cerrar y reabrir meses y crear copias de seguridad.
- **Consultor**: solo lee. En las tablas no tiene los botones Agregar, Eliminar ni Importar, no puede editar celdas y no puede cerrar ni reabrir meses. Sí puede buscar, filtrar, imprimir y descargar a Excel.
- **Propietario**: es un Admin marcado como propietario del sistema. Es el único que ve la sección Mantenimiento del Sistema con Limpiar Base de Datos.

El rol lo define la cuenta, no la pestaña Admin o Consultor de la pantalla de ingreso.

En **Configuración**, el Admin ve Tema de la aplicación, Backups (con la parte de Nube), Atajos de Teclado y Actualizaciones, y el propietario suma además Mantenimiento del Sistema. El Consultor ve solo Tema de la aplicación, Atajos de Teclado y Actualizaciones: no tiene las secciones Backups ni Mantenimiento del Sistema.

## Primeros pasos

### Cómo entro a STELLA
1. Abrí STELLA. Aparece la pantalla de ingreso con las pestañas Admin y Consultor.
2. Escribí tu **Usuario** y tu **Contraseña**. El ícono del ojo en el campo muestra u oculta la clave.
3. Si querés quedarte con la sesión abierta en esa computadora, marcá **Recordarme**.
4. Tocá **Ingresar**. El botón pasa a "Validando…" y después aparece una pantalla de carga con el logo. Si el botón dice "Conectando…", el programa todavía está arrancando su servidor: esperá unos segundos.

Si dejás el usuario o la contraseña vacíos, el programa avisa "Ingresá tu nombre de usuario" o "Ingresá tu contraseña". No existe una contraseña genérica: las cuentas las entrega quien administra el sistema.

### Qué hago en el primer arranque de STELLA
La primera vez que se abre STELLA con una base de datos nueva, el programa crea las cuentas iniciales y muestra una ventana "Guardá tus claves de acceso" con el usuario y la contraseña de cada una.

1. Anotá o copiá las claves con el botón **Copiar claves**.
2. Tocá **Ya las guardé**.

Esa ventana se muestra una sola vez. El texto de la ventana recomienda cambiar la clave apenas se entra, pero STELLA no tiene hoy una pantalla para cambiar la contraseña ni para crear usuarios: ningún menú ni botón del programa lo permite. Por eso conviene guardar bien las claves de esa ventana.

### Cómo funciona Recordarme
Con **Recordarme** marcado, STELLA guarda la sesión en la computadora y la próxima vez entra directo, sin pedir usuario y contraseña. La sesión recordada dura 14 días desde el momento en que ingresaste; pasado ese plazo, STELLA vuelve a pedir usuario y contraseña. (Hasta la versión 1.6.6 el plazo era de 30 días.)

La sesión recordada se borra si cerrás sesión con **Cambiar de usuario** y también cuando el programa detecta claves iniciales pendientes (primer arranque).

### Cómo cierro sesión o salgo de STELLA
1. Tocá **Cerrar Sesión**, al final del menú lateral.
2. Elegí una de las opciones:
   - **Cerrar STELLA**: cierra el programa y conserva la sesión recordada.
   - **Cambiar de usuario**: borra la sesión y vuelve a la pantalla de ingreso.
   - **Cancelar**: sigue trabajando.

### Cómo cambio el tema claro u oscuro
En la pantalla de ingreso hay un botón para alternar entre "Tema oscuro" y "Tema claro". Adentro del programa, el cambio está en Configuración, sección **Tema de la aplicación**: elegí **Oscuro** o **Claro**. El tema se aplica en toda la interfaz y se recuerda.

### Cuáles son los atajos de teclado y cómo los cambio
Atajos por defecto:
- **Ctrl+N**: nuevo registro (solo Admin).
- **Ctrl+F**: buscar.
- **Ctrl+S**: guardar cambios.
- **F5**: recargar datos.
- **Esc**: cierra la ventana secundaria, en las pantallas que lo admiten.

Para cambiarlos: Configuración → **Atajos de Teclado**, elegí el atajo, presioná la nueva combinación y confirmá. **Esc** cancela la captura. Si la combinación ya está en uso, el programa avisa "Conflicto" y hay que elegir otra. **Restablecer valores por defecto** vuelve a los originales. Los cambios se aplican al recargar las secciones.

### Cómo sé qué versión de STELLA tengo
Entrá a Configuración → **Actualizaciones**. La línea "Versión actual" muestra el número.

## Clientes

### Cómo agrego un cliente en STELLA
1. Entrá a **Clientes** y tocá **➕ Agregar Cliente**. Se abre "Nuevo Cliente".
2. Completá **Nombre Completo**, **Domicilio**, **Celular** y **Mail**. Los cuatro son obligatorios; si falta alguno, avisa "Completa todos los campos".
3. Tocá **Guardar**.

Aparece el aviso "Cliente agregado" y el cliente queda en la tabla con **Tipo Lista Precio** "General". Para cargar trabajos, el cliente tiene que existir antes.

### Cómo corrijo los datos de un cliente en STELLA
1. Hacé doble clic en la celda que querés cambiar (nombre, domicilio, celular, mail o tipo de lista).
2. Escribí el valor nuevo y confirmá con Enter.
3. STELLA pregunta "¿Cambiar de 'valor anterior' a 'valor nuevo'?". Aceptá para guardar.

Solo el Admin puede editar. Mientras se guarda, la tabla queda bloqueada unos instantes; si tocás otra vez aparece "Hay un guardado en curso, esperá un momento".

### Cómo busco un cliente en STELLA
Escribí en el cuadro **🔍 Buscar cliente…**. La lista se filtra mientras tipeás y arriba de la tabla dice "Hay un total de N clientes". Con muchas filas, usá **Anterior** y **Siguiente** al pie de la tabla.

### Cómo desactivo, reactivo o elimino un cliente en STELLA
- **Desactivar**: elegí la fila y tocá **🗑️ Eliminar**. STELLA pregunta "¿Desactivar este cliente?". El cliente se oculta de la lista pero conserva su historial.
- **Reactivar**: **⚙️ Acciones** → **♻️ Reactivar cliente**, y elegí el cliente desactivado.
- **Eliminar definitivo**: **⚙️ Acciones** → **❌ Eliminar definitivo**. Borra el cliente y todo su historial (trabajos, pagos y cuenta corriente). Pide escribir ELIMINAR para confirmar y crea antes una copia de seguridad.

El borrado definitivo no se puede deshacer; si te equivocás, hay que restaurar una copia.

### Cómo importo clientes desde una planilla en STELLA
1. En **Clientes**, tocá **⚙️ Acciones** → **📤 Importar** (solo Admin).
2. Paso 1: **Abrir Archivo**. Acepta TXT, CSV, Excel y PDF con tablas.
3. Revisá la **Vista Previa de Datos** y indicá la **fila con encabezados**.
4. Paso 2: asigná cada columna a un campo (Nombre Completo, Domicilio, Celular, Mail, Tipo Lista Precio) o dejá "No asignar". Tenés que asignar al menos un campo.
5. Tocá **Importar Clientes**. Al final aparece "Importación Completada" con los errores, si los hubo.

Conviene crear una copia de seguridad antes de importar muchos datos.

### Cómo exporto o imprimo la lista de clientes en STELLA
Entrá a **⚙️ Acciones** y elegí **📥 Descargar Excel**, **📄 Exportar CSV/JSON** o **🖨️ Imprimir**. Imprimir abre una vista previa con el total de registros y la fecha de generación.

## Productos y precios

### Cómo veo el precio de un producto según el cliente en STELLA
En **Productos**, la tabla muestra Artículo/Tarea, Rubro y el precio. Dos botones cambian qué precio se ve:
- **👤 Cliente** o **🏢 No Cliente**: el precio para clientes es el de no cliente menos 15 % (el sistema lo calcula como 85 %).
- **📅 Noviembre** o **📅 N. Noviembre**: elige la lista de precios (Noviembre o N. Noviembre).

El precio se calcula según la combinación elegida. Solo se editan las listas Noviembre y N. Noviembre; el precio de cliente se recalcula solo. Los nombres "Noviembre" y "N. Noviembre" son fijos: el programa tiene exactamente esas dos listas de precios y no permite renombrarlas ni agregar otras.

### Cómo cargo un producto en STELLA
1. En **Productos**, tocá **➕ Agregar** (solo Admin). Se abre "Nuevo Producto".
2. Escribí el **Artículo/Tarea** (por ejemplo, "Corona metal cerámica").
3. Elegí o escribí el **Rubro**.
4. Cargá **Precio Noviembre** y **Precio N. Noviembre**. Tienen que ser números válidos.
5. Tocá **Guardar**.

Avisos posibles: "Completa el campo Artículo/Tarea", "Debes seleccionar un rubro" y "Los precios deben ser números válidos".

### Cómo creo un rubro en STELLA
1. En **Productos**, tocá **➕ Rubro**.
2. Escribí el nombre del rubro (por ejemplo, CERAMAGE).
3. Tocá **✅ Guardar**.

El menú **📂 Rubros** filtra la tabla por rubro. Si no escribís el nombre aparece "Ingresá el nombre del rubro".

### Cómo cambio el precio de un producto en STELLA
Hacé doble clic en el precio de las columnas Noviembre o N. Noviembre, escribí el valor y confirmá. STELLA pregunta si querés cambiar el valor y guarda. Si el precio no es un número, avisa "Precio inválido". Los trabajos ya cargados no se modifican.

### Cómo elimino un producto en STELLA
Elegí la fila y tocá **🗑️ Eliminar**. STELLA pregunta "¿Eliminar: nombre?" y, al confirmar, avisa "Producto eliminado".

### Cómo importo o exporto productos en STELLA
**⚙️ Acciones** → **📤 Importar Excel** (solo Admin) abre el importador de productos con el mismo proceso de dos pasos que usan clientes y proveedores. También están **📥 Descargar Excel**, **📄 Exportar CSV/JSON** e **🖨️ Imprimir**.

## Proveedores

### Cómo agrego un proveedor en STELLA
1. Entrá a **Proveedores** y tocá **➕ Agregar Proveedor**.
2. Completá **Nombre Completo**, **Domicilio**, **Celular** y **Mail**. Son obligatorios.
3. Tocá **Guardar**. Aparece "Proveedor agregado".

La tabla de proveedores muestra Nombre Completo, Domicilio, Celular y Mail, y se edita con doble clic en cada celda.

### Cómo desactivo, reactivo o elimino un proveedor en STELLA
Funciona igual que con los clientes. **🗑️ Eliminar** desactiva al proveedor: se oculta de la lista pero conserva su historial. **⚙️ Acciones** → **♻️ Reactivar proveedor** lo recupera. **❌ Eliminar definitivo** pide escribir ELIMINAR y crea antes una copia de seguridad.

### Cómo importo proveedores desde una planilla en STELLA
**⚙️ Acciones** → **📤 Importar Excel**. Elegí el archivo (TXT, CSV, Excel o PDF), indicá la fila de encabezados y asigná las columnas: Nombre Completo, Domicilio, Celular, Mail y Rubro. Tocá **Importar Proveedores**.

## Trabajos

### Cómo doy de alta un trabajo en STELLA
1. Verificá que el cliente exista. Si no hay ningún cliente, STELLA avisa "Creá primero un cliente en la sección Clientes".
2. En **Trabajos**, tocá **➕ Agregar** (solo Admin). Se abre "Nuevo Trabajo".
3. Elegí el **Cliente / Odontólogo**.
4. Completá **N° Orden**, **Paciente**, **Artículo**, **Color**, **Pieza** y **Precio**. Color y Pieza pueden quedar vacíos.
5. Elegí el **Estado** (por defecto en_proceso).
6. Escribí la **Fecha de Salida** con el formato dd/mm/aaaa (por ejemplo, 25/12/2026). Es obligatoria.
7. Tocá **Guardar**.

La fecha de entrada se completa sola con el momento del alta. En el Precio podés escribir 1500 o 1.500,50; al salir del campo se muestra como 1.500$. Si falta algún dato obligatorio aparece "Completa todos los campos, incluida la Fecha de Salida".

### Qué estados tiene un trabajo en STELLA
Hay tres estados:
- **En Proceso**: el trabajo se está haciendo.
- **Terminado**: el trabajo está listo.
- **Cancelado**: el trabajo se anuló. Un trabajo cancelado no suma a lo facturado ni genera cargo en la cuenta corriente.

STELLA no tiene un estado "Nuevo" ni "Entregado".

### Cómo cambio el estado de un trabajo en STELLA
1. En **Trabajos**, hacé doble clic en la fila. Se abre la pestaña **Detalle**.
2. Cambiá el **Estado** (En Proceso, Terminado o Cancelado).
3. Tocá **💾 Guardar cambios**. Aparece "Cambios guardados correctamente".

También podés abrir la ficha de cada artículo con **⚙️ Acciones** → **📑 Editar**. Si el mes del trabajo está cerrado, el cambio se rechaza.

### Cómo cargo o corrijo los datos de un artículo de una orden en STELLA
En la pestaña **Detalle** de un trabajo se ve la lista de artículos de la orden con Artículo, Precio y Estado. Al elegir un artículo se editan **Color**, **N° Pieza**, **Estado**, **Precio $** y las fechas de entrada y salida. Tocá **Guardar** para confirmar o **Eliminar** para sacar ese artículo.

Si ponés el precio en 0, STELLA avisa "Poner el precio en 0 eliminará el cargo en cuenta corriente" y pide confirmar.

### Cómo busco y filtro trabajos en STELLA
En **Trabajos**, pestaña **Listado**, escribí en **🔍 Buscar trabajo…** el número de orden, el odontólogo o el paciente. El botón de estado a su lado filtra por **Todos**, **En Proceso**, **Terminado** o **Cancelado**. La tabla muestra N° Orden, Odontólogo, Paciente y Estado, y se pagina con **Anterior** y **Siguiente**.

### Cómo se genera el cargo en la cuenta corriente al cargar un trabajo
Si el trabajo no está cancelado y el precio es mayor que cero, STELLA crea solo un movimiento en la cuenta corriente del cliente por ese importe. Si después cambiás el precio, el cargo se ajusta; si ponés el precio en 0, el cargo se elimina. Si eliminás el trabajo, se borran también sus movimientos.

### Cómo elimino un trabajo en STELLA
Elegí la fila en el Listado y tocá **🗑️ Eliminar** (solo Admin). STELLA pregunta "¿Eliminar el trabajo: número?". Al confirmar se borra el trabajo y sus movimientos en la cuenta corriente. Si el mes está cerrado, no se puede eliminar.

### Cómo importo trabajos desde una planilla en STELLA
**📤 Importar/Exportar** → **📤 Importar Excel** (solo Admin). En el paso 2 asigná las columnas: N° Orden, Cliente, Paciente, Odontólogo, Artículo, Rubro, Color, Pieza, Precio, Cantidad, Estado y Fecha Entrada. Las filas sin número de orden o con precio inválido se informan al final como errores.

### Cómo exporto trabajos a Excel en STELLA
**📤 Importar/Exportar** → **📥 Descargar Excel** o **📄 Exportar CSV/JSON**. En el Detalle de una orden, **📥 Exportar Excel** guarda la "Ficha Detallada" con los artículos y notas de esa orden.

## Documentos impresos

### Cómo imprimo un ticket en STELLA
1. En **Trabajos**, elegí la fila.
2. Tocá **⚙️ Acciones** → **🎫 Generar Ticket** (o **🎫 Generar Ticket** en el Detalle).
3. Si el programa abre "Seleccionar Artículo", elegí el artículo para el ticket y tocá **✅ Seleccionar**.
4. En "Ticket de Trabajo" tocá **👁️ Preview / Imprimir** para ver la vista previa e imprimir, o **📄 Exportar PDF** para guardar un archivo.

El ticket lleva el nombre del laboratorio, el odontólogo, el paciente, el trabajo, el color, el número de pieza, el total y un código de barras. Dice "DOCUMENTO NO VÁLIDO COMO COMPROBANTE". El ticket está armado para un papel de 105 × 148 mm (tamaño A6) con márgenes de 8 mm. STELLA no exige un modelo de impresora ni tiene una configuración propia de impresora: al tocar Imprimir en la vista previa se abre el cuadro de impresión de Windows y se usa la impresora que elijas ahí (la predeterminada, si no cambiás nada). Con **📄 Exportar PDF** se guarda el mismo ticket como archivo.

### Cómo imprimo una comanda en STELLA
1. En **Trabajos**, elegí la fila.
2. Tocá **⚙️ Acciones** → **📋 Generar Comanda**.
3. En "Generar Comandas" marcá los artículos. Podés buscar por odontólogo, OT, paciente o artículo, y elegir "Mostrar últimos".
4. Indicá **Copias**, **Comandas por hoja** y **Cantidad**. Si querés, escribí **Observaciones**; se aplican a todas las comandas.
5. Tocá **✅ Generar Comandas**. En "Comanda de Trabajo", **👁️ Preview / Imprimir** o **📄 Exportar PDF**.

Si no marcás ningún artículo, avisa "Seleccioná al menos un artículo".

### Cómo saco un comprobante de pago en STELLA
1. Entrá a **Cuentas Corrientes** y elegí el movimiento.
2. Tocá **⚙️ Acciones** → **🎫 Generar Comprobante de Pago**.
3. En "Comprobante de Pago" tocá **👁️ Preview / Imprimir** o **📄 Exportar PDF**.

El comprobante indica el cliente, el domicilio (si el cliente lo tiene cargado), el método de pago, el importe, el debe, el haber y el saldo, con un código de barras y la leyenda "Comprobante válido". Se puede generar de cualquier movimiento de la lista de Cuentas Corrientes que tengas seleccionado, pero solo con una cuenta Admin: el Consultor no ve la opción. Sale en el mismo papel de 105 × 148 mm que el ticket y, como el ticket, se imprime por la impresora que elijas en Windows.

### Cómo reabro un documento ya generado en STELLA
STELLA guarda una copia en PDF de cada ticket, comanda y comprobante cuando abrís la vista previa.
1. En **Trabajos**, elegí el trabajo y tocá **📚 Ver historial**. Se abre "Historial de Documentos".
2. Elegí el documento (la lista muestra Tipo, Archivo, Fecha y N° Ficha).
3. Tocá **👁️ Abrir** para verlo, **💾 Descargar** para guardarlo como PDF o **🗑️ Eliminar** para sacarlo del historial.

Si el trabajo no tiene documentos aparece "Sin documentos guardados para este trabajo".

## Cuentas corrientes

### Cómo registro un cobro en STELLA
1. Entrá a **Cuentas Corrientes** y tocá **➕ Agregar Movimiento** (solo Admin).
2. Elegí el **Tipo**: Cliente o Proveedor.
3. En **Seleccionar**, elegí la persona.
4. En **Haber (pago del cliente)** escribí lo que pagó. Dejá **Importe** en 0 si solo es un cobro.
5. Elegí el **Método de Pago**: Efectivo, Tarjeta, Cheque, Transferencia u Otro.
6. Tocá **Guardar**.

El aviso muestra el monto registrado. El **Debe** no se escribe: se calcula solo.

### Cómo se calculan el debe, el haber y el saldo en STELLA
En cada movimiento:
- **Debe** = saldo anterior de esa persona + **Importe** del movimiento.
- **Saldo** = **Debe** − **Haber**.

El saldo final de una persona es el de su último movimiento. Cada movimiento tiene un número de ficha correlativo (**N° Ficha**). Si corregís un importe, STELLA recalcula todos los saldos siguientes de esa persona; si esa corrección afecta un mes cerrado, la rechaza.

### Cómo veo lo que me debe un cliente en STELLA
1. Entrá a **Cuentas Corrientes**, pestaña **Resumen**: una fila por persona con su saldo.
2. Escribí en **🔍 Buscar por cliente, proveedor o número de ficha…** para encontrarla.
3. Hacé clic en la fila y abrí la pestaña **Detalle** para ver todos sus movimientos (Ficha, Importe, Debe, Haber, Saldo, Método de Pago, N° Comprobante y Fecha).

Podés filtrar por método de pago: Todos, Efectivo, Tarjeta, Cheque, Transferencia u Otro. En el Dashboard, la tarjeta **Pendiente** muestra el saldo que falta cobrar a los clientes.

### Cómo corrijo un movimiento de la cuenta corriente en STELLA
1. Elegí el movimiento y tocá **⚙️ Acciones** → **📑 Editar**, o hacé doble clic en la celda.
2. Cambiá el valor. El **Debe** y el saldo no se editan a mano: se recalculan.
3. Confirmá "¿Cambiar de … a …?".

Si el importe no es válido, avisa "Importe inválido. El cambio no se guardó." Si el mes está cerrado, el cambio se rechaza.

### Cómo elimino un movimiento de la cuenta corriente en STELLA
1. Elegí la fila y tocá **🗑️ Eliminar**.
2. En "Eliminar cuenta corriente" elegí **Solo este movimiento** o **Todos los movimientos** de esa persona.
3. Para borrar todo, escribí el nombre del titular para confirmar.

No hay deshacer. Si te equivocás, restaurá una copia de seguridad.

### Cómo importo movimientos desde Excel en STELLA
1. **⚙️ Acciones** → **📤 Importar Excel** y elegí el archivo.
2. El archivo necesita las columnas **Nombre** e **Importe**. Si faltan, STELLA muestra "Columnas Requeridas No Encontradas".
3. Revisá la vista previa: filas válidas, filas con errores y nombres que no existen en el sistema.
4. Elegí si querés **Crear clientes/proveedores que no existen** y si querés **Omitir filas con nombres no identificados**.
5. Tocá **Importar**.

## Dashboard

### Cómo miro el dashboard de STELLA
El Dashboard abre con cuatro tarjetas:
- **Ingresos**: total de cobros del período (incluye todos los pagos registrados en cuenta corriente).
- **Pendiente**: saldo que falta cobrar a los clientes.
- **Tiempo Entrega**: promedio de días entre la fecha de entrada y la entrega de los trabajos terminados.
- **Trabajos**: cantidad de órdenes registradas en el período.

Debajo hay gráficos y listas: Evolución de Ingresos, Estado de Trabajos, Top Clientes, Top Odontólogos, Top Productos, Trabajos Urgentes, Distribución por Rubro y Trabajos por Mes.

**Trabajos Urgentes** lista los trabajos que están En proceso y entraron hace más de 5 días. Cada uno muestra un cartelito con los días que lleva (por ejemplo "8d"), el N° de orden, el cliente y el artículo. Esta lista no depende del período elegido arriba: siempre muestra todos los trabajos En proceso con más de 5 días. Si no hay ninguno, dice "Sin trabajos urgentes".

### Cómo cambio el período del dashboard y lo comparo en STELLA
1. En **Período**, elegí Hoy, Ayer, Última semana, Último mes, Últimos 3 meses, Último año o Personalizado.
2. Con **Personalizado**, completá **Desde** y **Hasta** y tocá **Aplicar**.
3. En **Comparar**, elegí Sin comparación, Período anterior o Mismo período año pasado. Las tarjetas muestran la variación.

### Cómo hago que el dashboard se actualice en STELLA
En **Refrescar** elegí Manual, 1 min, 5 min, 10 min o 30 min. El encabezado indica "Actualizado: hora". Si los datos vienen de memoria, agrega "(caché)". Si el dashboard no cambia, probá el refresco manual.

## Informe mensual y cierre de mes

### Cómo veo el informe mensual en STELLA
1. Entrá a **Informe Mensual** (lo ven Admin y Consultor).
2. Elegí el **Período** (mes y año) y tocá **Actualizar**.
3. Leé el Resumen del Período: Trabajos Creados, Terminados, Cancelados, Saldo Pendiente, Odontólogos Activos e Ingresos.
4. En "Movimientos por Odontólogo" elegí uno para ver sus trabajos (N° Orden, Paciente, Artículo, Precio, Estado) y los movimientos de su cuenta corriente.

El panel indica si el mes está **Abierto** ("Los datos de este periodo pueden modificarse") o **Cerrado** ("Los datos de este periodo estan protegidos").

### Cómo descargo los Excel del informe mensual en STELLA
En **Informe Mensual**:
- **Generar Informe General**: un Excel con todos los odontólogos, los trabajos y los movimientos de cuenta corriente del período.
- **Excel por Odontólogo**: un Excel de un odontólogo, con la fecha en la primera columna, los trabajos ordenados por fecha, los cancelados en gris con "(no suma)" y la fila SALDO destacada.
- **Excel Detalle**: el detalle del período.

Los montos salen con el formato 1.500$.

### Cómo cierro el mes en STELLA
1. Entrá a **Informe Mensual** y elegí el período.
2. Tocá **Cerrar Mes** (solo Admin). También está en Cuentas Corrientes, pestaña **Cierre de mes** (**🔒 Cerrar Mes**).
3. Leé el aviso y confirmá "¿Confirmás el cierre?".

Con el mes cerrado, STELLA no deja crear, editar ni eliminar trabajos, pagos ni movimientos de ese mes. Cualquier intento avisa "El período AAAA-MM está cerrado". La pestaña **Cierre de mes** además lista las personas con movimiento y permite **📥 Descargar Informe de Mes**.

### Cómo reabro un mes cerrado en STELLA
Entrá a **Informe Mensual** (o a la pestaña **Cierre de mes**), elegí el período y tocá **Reabrir Mes** (solo Admin). Confirmá. Los datos del mes vuelven a poder modificarse. El cierre y la reapertura quedan registrados en la auditoría.

## Configuración y copias de seguridad

### Cómo hago una copia de seguridad en STELLA
1. Entrá a **Configuración** → **Backups**.
2. Tocá **Crear Backup Ahora**.

Conviene hacerlo antes de importar muchos datos, de cerrar el mes o de restaurar otra copia.

### Cada cuánto se respalda STELLA solo y cuántas copias guarda
STELLA hace una copia automática al abrirse, una sola por día, y la repite cada 24 horas si el programa queda abierto. Conserva todas las copias diarias de los últimos 14 días y una copia por semana de las últimas 8 semanas. Las demás se borran solas.

### Dónde se guardan las copias de seguridad en STELLA
En la carpeta de datos de STELLA en la computadora: %APPDATA%\STELLA\backups. Las copias que se hacen antes de restaurar o de un borrado definitivo van a una carpeta aparte llamada seguridad, donde se conservan las últimas 10.

### Cómo restauro una copia de seguridad en STELLA
1. Entrá a **Configuración** → **📂 Ver Backups**.
2. Elegí la copia de la lista "Backups Disponibles".
3. Tocá **↩️ Restaurar seleccionado** y confirmá "¿Está seguro de restaurar este backup?".
4. Cuando termine, cerrá y volvé a abrir STELLA ("Reinicie la aplicación para aplicar los cambios").

Restaurar reemplaza todos los datos actuales por los de la copia. Todo lo cargado después de esa copia se pierde. Si dudás, creá primero una copia nueva del estado actual.

### Cómo subo la copia a la nube en STELLA
La nube es opcional y usa Google Drive.
1. En **Configuración** → **Nube**, tocá **🔗 Conectar a la nube**. Se abre el navegador para autorizar.
2. Cuando termina aparece "Conectado a la nube correctamente".
3. Tocá **☁️ Subir ahora** para subir la última copia.
4. Con **Subir automáticamente** marcado, cada copia diaria nueva se sube sola.
5. Para recuperar una copia, tocá **📂 Restaurar desde la nube** y elegí la de la lista "Backups en la nube".

Si dice "No configurado", falta el archivo google_oauth.json: no viene en el instalador y quien administra el sistema tiene que copiarlo en %APPDATA%\STELLA\config\.

### Cómo abro la carpeta de logs de STELLA
En **Configuración** → **Backups**, tocá **📄 Abrir carpeta de logs**. Si algo falla, el archivo de registro más reciente ayuda a diagnosticar el problema.

### Cómo actualizo STELLA
1. Entrá a **Configuración** → **Actualizaciones** y tocá **🔍 Buscar actualizaciones**. STELLA también avisa al abrirse si hay una versión nueva.
2. Si hay una, aparece "Actualización disponible" con la versión nueva. Elegí si querés **descargar e instalar ahora**.
3. STELLA descarga el instalador y verifica su firma y su huella antes de usarlo. Si algo no coincide, no instala nada.
4. En "Instalar actualización" confirmá. STELLA se cierra, instala y se vuelve a abrir solo.

La base de datos y la configuración no se tocan. Si no hay una versión nueva dice "Ya tenés la última versión de STELLA". Si no se puede verificar, aparece "No se pudo verificar actualizaciones": revisá la conexión a internet y probá más tarde.

### Cómo limpio la base de datos de STELLA
Solo el propietario del sistema ve **Mantenimiento del Sistema** (zona peligrosa) con **🧹 Limpiar Base de Datos**. Borra clientes, proveedores, trabajos, tickets, pagos, cuentas corrientes y usuarios (salvo admin y consultor). Conserva rubros y productos. Antes crea una copia de seguridad automática. No se puede deshacer.

## Problemas comunes y soluciones

### No me deja entrar a STELLA
- "Usuario o contraseña incorrectos": revisá mayúsculas y la contraseña. Tras 5 intentos fallidos el ingreso se bloquea 5 minutos ("Demasiados intentos de login").
- "Usuario desactivado": la cuenta fue dada de baja; consultá a quien administra el sistema.
- "Servidor no disponible" o "Sin conexión": el programa no pudo conectar con el servidor de STELLA. Cerrá y volvé a abrir STELLA; si sigue igual, abrí la carpeta de logs y avisá a quien administra el sistema.

### No me aparecen Agregar ni Eliminar en STELLA
Ingresaste con una cuenta de Consultor, que solo lee. Pedí una cuenta de Admin. En una tabla de Consultor tampoco se puede editar con doble clic.

### No me deja cargar un trabajo en STELLA
- "No hay clientes cargados": creá primero el cliente.
- "Completa todos los campos, incluida la Fecha de Salida": faltan N° Orden, Paciente, Artículo, Precio o Fecha de Salida.
- "Formato de fecha inválido. Usa dd/mm/yyyy".
- "El precio debe ser un número válido".
- "El período AAAA-MM está cerrado": reabrí el mes (Admin).

### La lista no se actualiza en STELLA
Si aparece "No se pudo actualizar. Verificá la conexión.", tocá F5 o volvé a entrar a la sección. Si el dashboard no cambia, cambiá el período o usá el refresco manual.

### No se actualiza el programa STELLA
Revisá la conexión. Si el mensaje habla de firma o de huella, el programa se niega a instalar por seguridad: descargá el instalador solo desde el canal oficial. Si dice que el canal todavía no tiene una versión publicada, probá más tarde.

### La nube no conecta en STELLA
Si ves "No conectado", tocá **Conectar a la nube** y autorizá en el navegador. Si ves "No configurado", falta el archivo google_oauth.json en %APPDATA%\STELLA\config\. Si dice "Tiempo de espera agotado", repetí el proceso.

### La importación de Excel falla en STELLA
Revisá que asignaste al menos un campo y que indicaste bien la fila de encabezados. Las filas con errores se listan al final de "Importación Completada". En movimientos de cuenta corriente, el archivo necesita las columnas Nombre e Importe.

### Me dice que seleccione una fila en STELLA
Hacé clic en la fila de la tabla antes de usar Eliminar, Editar, Generar Ticket o Generar Comanda. Los avisos son "Seleccione un cliente de la lista", "Selecciona una fila" o "Selecciona una fila primero".

### La aplicación muestra un error, ¿qué hago?
Si STELLA muestra un error o un aviso inesperado:
1. Anotá o copiá el mensaje exacto que aparece en pantalla.
2. Si el error ocurre al guardar, revisá los datos que pide el aviso. Por ejemplo: "Completa todos los campos", "Formato de fecha inválido. Usa dd/mm/yyyy", "El precio debe ser un número válido" o "El período AAAA-MM está cerrado". Corregí el dato y volvé a guardar.
3. Si el aviso habla de conexión o del servidor ("Servidor no disponible", "Sin conexión", "No se pudo actualizar. Verificá la conexión."), cerrá STELLA y volvé a abrirla, porque el programa levanta su propio servicio al arrancar. Después reintentá.
4. Si sigue, como Admin abrí **Configuración** → **Backups** → **📄 Abrir carpeta de logs**. Ahí están `stella.log` y, ante un error inesperado, `stella_error.log`. Solo un Admin ve Backups.
5. No borres archivos a mano ni restaures una copia sin necesidad: restaurar reemplaza todos los datos actuales.
6. Si no se resuelve, avisá a quien administra STELLA y pasale el mensaje exacto y los archivos de registro.

### ¿Qué pasa si se corta la luz con STELLA abierto?
Queda guardado lo último que STELLA llegó a guardar en la computadora. Lo que estabas escribiendo en un formulario sin tocar Guardar se pierde. Al volver a abrir STELLA, revisá el trabajo o el movimiento y, si no está, cargalo de nuevo. Al iniciar, STELLA hace su copia automática del día. Si la base de datos no abre o quedó dañada, restaurá una copia anterior desde **Configuración** → **Ver Backups**. STELLA no emite facturas electrónicas, así que un corte no deja un trámite fiscal a medias.

### ¿Qué hago si STELLA dice "Demasiados intentos de login"?
El ingreso se bloquea durante 5 minutos después de 5 intentos fallidos con el mismo usuario. Esperá ese tiempo y volvé a probar, revisando antes mayúsculas y la contraseña. Cambiar de pestaña Admin o Consultor en la pantalla de ingreso no reinicia el bloqueo.

### ¿Qué miro si dos personas cargan a la vez en STELLA?
STELLA guarda todo en la base de datos de la misma computadora. Si una lista no muestra lo que se acaba de cargar, tocá F5 o volvé a entrar a la sección. Otra computadora no ve estos datos salvo que se le restaure una copia.

### Borré algo y no hay deshacer en STELLA
STELLA no tiene deshacer. Si borraste datos por error, restaurá la última copia de seguridad (Configuración → Ver Backups). Perdés lo cargado después de esa copia.

## Preguntas frecuentes

### ¿STELLA hace facturas de AFIP o presupuestos?
No. STELLA no tiene pantallas de facturación electrónica ni de presupuestos. Genera tickets, comandas y comprobantes de pago.

### ¿Cómo se calcula el precio de cliente?
El precio de cliente es el precio de no cliente menos 15 %. Se ve en Productos con el botón **👤 Cliente**.

### ¿Qué es el N° Ficha?
Es el número correlativo de cada movimiento de la cuenta corriente. Se asigna solo.

### ¿El precio con coma funciona?
Sí. STELLA acepta la coma o el punto como separador decimal: "1500,50" y "1500.50" valen lo mismo (1500,50). Esto vale en el precio de un trabajo, en los precios de Productos, en los importes de Cuentas Corrientes y en las importaciones desde Excel, porque todos usan la misma lectura de montos.
- Si el separador tiene exactamente tres dígitos detrás y no hay otro separador, se toma como separador de miles: "1.500" y "1,500" son 1500.
- Si hay punto y coma juntos, el que está más a la derecha es el decimal: "1.500,50" y "1,500.50" son 1500,50. También se puede escribir el signo $ o espacios.
- Si el valor no es un número, aparece "El precio debe ser un número válido" o "Los precios deben ser números válidos".
- Al salir del campo, el precio se muestra con el formato 1.500$.

### ¿Puedo usar STELLA en otra computadora del laboratorio?
Cada instalación de STELLA guarda su base de datos en esa computadora (%APPDATA%\STELLA\). No hay en el menú una opción para elegir otra máquina, y el programa no tiene un modo de varias computadoras trabajando juntas sobre los mismos datos.
Para pasar a otra computadora:
1. Instalá STELLA en la otra computadora con el instalador. En el primer arranque crea su propia base, vacía, y muestra las claves iniciales una sola vez.
2. En la computadora original, creá una copia de seguridad (**Configuración** → **Backups** → **Crear Backup Ahora**).
3. Llevá el archivo de la copia a la otra computadora (por pendrive o carpeta compartida) o, si la nube está conectada, subilo con **☁️ Subir ahora**.
4. En la otra computadora, restaurá la copia con **📂 Ver Backups** → **↩️ Restaurar seleccionado**, o con **📂 Restaurar desde la nube**. Restaurar reemplaza los datos de esa instalación.
Después de pasar los datos, las dos computadoras no se sincronizan solas: lo que se cargue en una no aparece en la otra. Conviene usar una sola como principal.

### ¿STELLA funciona sin internet?
Sí para el trabajo diario: el programa usa su base de datos local. Hace falta internet para buscar actualizaciones y para usar la nube de Google Drive.

### ¿Qué pasa con la sesión si cierro el programa?
Con **Recordarme** marcado y la opción **Cerrar STELLA**, la sesión se conserva. Con **Cambiar de usuario** se borra.

## Glosario

### Qué significan los términos de STELLA
- **Cliente**: el odontólogo o la clínica que encarga trabajos.
- **Rubro**: grupo de productos (por ejemplo, metales o cerámica).
- **Orden / OT**: el pedido de un cliente; puede tener varios artículos.
- **Ticket**: comprobante interno del trabajo con código de barras.
- **Comanda**: hoja de producción del trabajo.
- **Comprobante de pago**: constancia de un movimiento de cuenta corriente.
- **Debe, Haber, Saldo**: lo facturado hasta el momento, lo pagado y la diferencia.
- **Cierre de mes**: protege los datos de un mes para que no se modifiquen.
