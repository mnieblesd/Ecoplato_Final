import flet as ft
from datetime import datetime, timedelta

# --- DATOS INICIALES (Base de datos simulada en memoria) ---
hoy = datetime.now()

def fecha_str(dias_offset):
    return (hoy + timedelta(days=dias_offset)).strftime("%d/%m/%Y")

CATEGORIAS = [
    "Lácteos",
    "Frutas",
    "Verduras",
    "Carnes",
    "Proteína",
    "Panadería",
    "Granos y Cereales",
    "Bebidas",
    "Congelados",
    "Otros",
]

inventario = [
    {"nombre": "Leche", "fecha": fecha_str(1), "cantidad": "1 lt", "categoria": "Lácteos", "emoji": "🥛"},
    {"nombre": "Manzanas", "fecha": fecha_str(2), "cantidad": "4 u", "categoria": "Frutas", "emoji": "🍎"},
    {"nombre": "Brócoli", "fecha": fecha_str(1), "cantidad": "2 u", "categoria": "Verduras", "emoji": "🥦"},
    {"nombre": "Fresas", "fecha": fecha_str(2), "cantidad": "500 g", "categoria": "Frutas", "emoji": "🍓"},
    {"nombre": "Queso", "fecha": fecha_str(4), "cantidad": "200 g", "categoria": "Lácteos", "emoji": "🧀"},
    {"nombre": "Huevos", "fecha": fecha_str(5), "cantidad": "12 u", "categoria": "Proteína", "emoji": "🥚"},
    {"nombre": "Pollo", "fecha": fecha_str(3), "cantidad": "1 kg", "categoria": "Carnes", "emoji": "🍗"},
    {"nombre": "Papas", "fecha": fecha_str(12), "cantidad": "3 kg", "categoria": "Verduras", "emoji": "🥔"},
    {"nombre": "Tomates", "fecha": fecha_str(15), "cantidad": "6 u", "categoria": "Verduras", "emoji": "🍅"},
    {"nombre": "Pan", "fecha": fecha_str(-2), "cantidad": "1 paquete", "categoria": "Panadería", "emoji": "🍞"},
]

# --- UTILIDADES ---
def obtener_emoji(nombre, categoria=""):
    texto = (nombre + " " + categoria).lower()
    mapa = {
        "leche": "🥛", "yogur": "🥛", "queso": "🧀", "lácteo": "🧀",
        "manzana": "🍎", "fresa": "🍓", "banano": "🍌", "plátano": "🍌", "uva": "🍇", "fruta": "🍎",
        "brócoli": "🥦", "brocoli": "🥦", "papa": "🥔", "tomate": "🍅", "cebolla": "🧅",
        "lechuga": "🥬", "zanahoria": "🥕", "verdura": "🥦",
        "pollo": "🍗", "carne": "🥩", "pescado": "🐟", "tocino": "🥓", "huevo": "🥚", "proteína": "🥚",
        "pan": "🍞", "panadería": "🍞", "yuca": "🍠",
        "arroz": "🌾", "grano": "🌾", "jugo": "🧃", "agua": "💧", "bebida": "🧃", "congelado": "🧊"
    }
    for clave, icono in mapa.items():
        if clave in texto:
            return icono
    return "🛒"

def calcular_urgencia(fecha_texto):
    try:
        f_venc = datetime.strptime(fecha_texto.strip(), "%d/%m/%Y")
        dias = (f_venc.date() - datetime.now().date()).days
        if dias < 0:
            return "caducado"
        elif dias <= 2:
            return "alta"
        elif dias <= 5:
            return "media"
        else:
            return "sin_urgencia"
    except ValueError:
        return "sin_urgencia"

def extraer_nombre_usuario(correo):
    correo = correo.strip()
    if not correo:
        return "Usuario"
    parte_local = correo.split("@")[0]
    nombre_limpio = parte_local.replace(".", " ").replace("_", " ").replace("-", " ")
    return nombre_limpio.title() if nombre_limpio else "Usuario"

# --- ESTILOS Y TIPOGRAFÍAS ---
COLOR_MENTA = "#82E8CD"
COLOR_BORDE = "#22C59B"
GRADIENTE_VERDE = ft.LinearGradient(
    begin=ft.Alignment(-1, 0),
    end=ft.Alignment(1, 0),
    colors=["#156654", "#17B890"],
)
GRADIENTE_GRIS = ft.LinearGradient(
    begin=ft.Alignment(-1, 0),
    end=ft.Alignment(1, 0),
    colors=["#576360", "#222927"],
)

TIPOGRAFIAS = [
    "Segoe UI",
    "Century Gothic",
    "Verdana",
    "Trebuchet MS",
    "Georgia",
]

def main(page: ft.Page):
    estado = {
        "usuario": "Usuario",
        "indice_fuente": 0,
    }

    page.title = "EcoPlato"
    page.window.width = 375
    page.window.height = 680
    page.window.resizable = True
    page.padding = 0
    page.bgcolor = "#FFFFFF"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.theme = ft.Theme(font_family=TIPOGRAFIAS[0])

    def mostrar_mensaje(texto, color="#156654"):
        snack = ft.SnackBar(ft.Text(texto, color="white"), bgcolor=color)
        page.overlay.append(snack)
        snack.open = True
        page.update()

    def boton_degradado(texto, on_click, es_gris=False, icono_derecho=None):
        contenido = [
            ft.Text(texto, color="white", weight=ft.FontWeight.BOLD, size=14)
        ]
        if icono_derecho:
            contenido.append(icono_derecho)

        return ft.Container(
            content=ft.Row(
                contenido,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=8,
            ),
            gradient=GRADIENTE_GRIS if es_gris else GRADIENTE_VERDE,
            border_radius=10,
            height=42,
            width=310,
            alignment=ft.Alignment(0, 0),
            on_click=on_click,
            ink=True,
        )

    def campo_texto(label, hint, password=False, valor=""):
        return ft.Column(
            spacing=4,
            controls=[
                ft.Text(label, weight=ft.FontWeight.BOLD, size=13, color="#111111"),
                ft.TextField(
                    value=valor,
                    hint_text=hint,
                    hint_style=ft.TextStyle(color="#777777", size=13),
                    password=password,
                    can_reveal_password=password,
                    border_color=COLOR_BORDE,
                    focused_border_color="#156654",
                    border_width=2,
                    border_radius=10,
                    height=42,
                    content_padding=ft.Padding(12, 8, 12, 8),
                    text_size=13,
                ),
            ],
        )

    def campo_desplegable(label, hint, opciones, on_change=None, ancho=319):
        dd = ft.Dropdown(
            hint_text=hint,
            options=[ft.dropdown.Option(key=k, text=t) for k, t in opciones],
            border_color=COLOR_BORDE,
            focused_border_color="#156654",
            border_width=2,
            border_radius=10,
            width=ancho,
            text_size=13,
            content_padding=ft.Padding(12, 8, 12, 8),
            on_select=on_change,
        )
        return ft.Column(
            spacing=4,
            controls=[
                ft.Text(label, weight=ft.FontWeight.BOLD, size=13, color="#111111"),
                dd,
            ],
        )

    def cabecera(contenido_columna, alto=115):
        return ft.Container(
            bgcolor=COLOR_MENTA,
            width=375,
            height=alto,
            padding=ft.Padding(24, 18, 24, 14),
            content=ft.Column(
                contenido_columna,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=4,
            ),
        )

    # ==========================================
    # 1. PANTALLA LOGIN
    # ==========================================
    def ir_login(e=None):
        page.clean()
        txt_correo = campo_texto("Correo", "ejemplo@gmail.com")
        txt_pass = campo_texto("Contraseña", "Introduce aqui tu contraseña", password=True)

        def cambiar_tipografia(e):
            estado["indice_fuente"] = (estado["indice_fuente"] + 1) % len(TIPOGRAFIAS)
            fuente_actual = TIPOGRAFIAS[estado["indice_fuente"]]
            page.theme = ft.Theme(font_family=fuente_actual)
            mostrar_mensaje(f"Tipografía actual: {fuente_actual}")
            ir_login()

        def procesar_login(e):
            correo_ingresado = txt_correo.controls[1].value
            estado["usuario"] = extraer_nombre_usuario(correo_ingresado)
            ir_home()

        header = cabecera(
            [
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Container(width=36),
                        ft.Text("EcoPlato", size=24, weight=ft.FontWeight.BOLD, color="#000000"),
                        ft.IconButton(
                            icon=ft.Icons.FONT_DOWNLOAD_OUTLINED,
                            icon_size=20,
                            icon_color="#156654",
                            tooltip="Probar otra tipografía",
                            on_click=cambiar_tipografia,
                        ),
                    ],
                ),
                ft.Text(
                    '"Tu aliado para reducir el\ndesperdicio alimentario en casa"',
                    size=14,
                    color="#111111",
                ),
            ],
            alto=155,
        )

        cuerpo = ft.Container(
            padding=ft.Padding(28, 18, 28, 18),
            content=ft.Column(
                spacing=12,
                controls=[
                    ft.Text("Inicio de sesión", size=21, weight=ft.FontWeight.BOLD, color="#000000"),
                    ft.Row(
                        spacing=4,
                        controls=[
                            ft.Text("Inicia sesión con tu cuenta", size=12, color="#222222"),
                            ft.Text("EcoPlato", size=12, weight=ft.FontWeight.BOLD, color="#000000"),
                        ],
                    ),
                    txt_correo,
                    txt_pass,
                    ft.Container(height=4),
                    boton_degradado("Iniciar sesión", procesar_login),
                    ft.Container(
                        alignment=ft.Alignment(0, 0),
                        content=ft.TextButton(
                            content=ft.Text(
                                "¿Has olvidado la contraseña?",
                                color="#0D25B9",
                                weight=ft.FontWeight.BOLD,
                                size=12,
                            ),
                            on_click=lambda _: mostrar_mensaje("Enlace de recuperación enviado al correo."),
                        ),
                    ),
                ],
            ),
        )

        page.add(ft.Column([header, cuerpo], spacing=0, scroll=ft.ScrollMode.AUTO, expand=True))

    # ==========================================
    # 2. PANTALLA HOME (MENÚ PRINCIPAL)
    # ==========================================
    def ir_home(e=None):
        page.clean()
        header = cabecera(
            [
                ft.Text(
                    spans=[
                        ft.TextSpan('"¡Bienvenido ', ft.TextStyle(size=19, color="#000000")),
                        ft.TextSpan(estado["usuario"], ft.TextStyle(size=19, weight=ft.FontWeight.BOLD, color="#000000")),
                        ft.TextSpan(' Nos alegra verte."', ft.TextStyle(size=19, color="#000000")),
                    ]
                )
            ],
            alto=115,
        )

        cuerpo = ft.Container(
            padding=ft.Padding(28, 16, 28, 16),
            content=ft.Column(
                spacing=12,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        '“Registra nuevos productos,\nconsulta los próximos a vencer y\nmantén todo en orden."',
                        size=13,
                        color="#111111",
                    ),
                    boton_degradado("Registrar Producto", ir_registrar),
                    boton_degradado("Ver Productos", ir_ver_productos),
                    boton_degradado(
                        "Productos por Vencer",
                        ir_por_vencer,
                        icono_derecho=ft.Icon(ft.Icons.NOTIFICATIONS_NONE, color="#B91C1C", size=22),
                    ),
                    boton_degradado("Editar Producto", ir_editar),
                    boton_degradado("Eliminar Producto", ir_eliminar),
                    ft.Container(height=6),
                    boton_degradado("Cerrar sesión", ir_login, es_gris=True),
                ],
            ),
        )

        page.add(ft.Column([header, cuerpo], spacing=0, scroll=ft.ScrollMode.AUTO, expand=True))

    # ==========================================
    # 3. PANTALLA REGISTRAR PRODUCTO
    # ==========================================
    def ir_registrar(e=None):
        page.clean()
        f_nombre = campo_texto("Nombre del Producto:", "Introduce aqui nombre")
        f_fecha = campo_texto("Fecha de Vencimiento:", "DD/MM/AAAA (ej. 12/12/2026)")
        f_cantidad = campo_texto("Cantidad:", "Introduce aqui cantidad (ej. 2 u)")
        f_categoria = campo_desplegable(
            "Categoría:",
            "Selecciona una categoría",
            [(c, c) for c in CATEGORIAS],
        )

        def guardar_producto(e):
            nombre = f_nombre.controls[1].value.strip()
            fecha = f_fecha.controls[1].value.strip()
            cantidad = f_cantidad.controls[1].value.strip()
            categoria = f_categoria.controls[1].value

            if not nombre or not fecha or not cantidad or not categoria:
                mostrar_mensaje("Por favor completa todos los campos y elige categoría.", "#B91C1C")
                return

            inventario.append({
                "nombre": nombre,
                "fecha": fecha,
                "cantidad": cantidad,
                "categoria": categoria,
                "emoji": obtener_emoji(nombre, categoria),
            })
            mostrar_mensaje(f"'{nombre}' agregado al inventario.")
            ir_ver_productos()

        header = cabecera(
            [
                ft.Text("Registrar Producto", size=21, weight=ft.FontWeight.BOLD, color="#000000"),
                ft.Text("Añade un alimento a tu despensa", size=13, color="#111111"),
            ],
            alto=100,
        )

        cuerpo = ft.Container(
            padding=ft.Padding(28, 14, 28, 16),
            content=ft.Column(
                spacing=10,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    f_nombre,
                    f_fecha,
                    f_cantidad,
                    f_categoria,
                    ft.Container(height=4),
                    boton_degradado("Guardar", guardar_producto),
                    boton_degradado("Regresar", ir_home, es_gris=True),
                ],
            ),
        )

        page.add(ft.Column([header, cuerpo], spacing=0, scroll=ft.ScrollMode.AUTO, expand=True))

    # ==========================================
    # 4. PANTALLA VER PRODUCTOS
    # ==========================================
    def ir_ver_productos(e=None):
        page.clean()
        header = cabecera(
            [
                ft.Text("Ver Productos", size=21, weight=ft.FontWeight.BOLD, color="#000000"),
                ft.Text("Estado actual de tu inventario", size=13, color="#111111"),
            ],
            alto=100,
        )

        filas_productos = []
        for prod in inventario:
            urg = calcular_urgencia(prod["fecha"])
            if urg in ("alta", "caducado"):
                color_punto = "#E11D48"
            elif urg == "media":
                color_punto = "#F97316"
            else:
                color_punto = "#F3F4F6"

            punto = ft.Container(
                width=12,
                height=12,
                border_radius=6,
                bgcolor=color_punto,
                border=ft.Border.all(1.5, "#333333"),
            )

            filas_productos.append(
                ft.Row(
                    spacing=8,
                    controls=[
                        punto,
                        ft.Text(
                            spans=[
                                ft.TextSpan(f"{prod['emoji']} "),
                                ft.TextSpan(prod["nombre"], ft.TextStyle(weight=ft.FontWeight.BOLD)),
                                ft.TextSpan(f" – {prod['cantidad']} – Vence: {prod['fecha']}"),
                            ],
                            size=12,
                            color="#111111",
                        ),
                    ],
                )
            )

        def item_leyenda(color, texto):
            return ft.Row(
                spacing=8,
                controls=[
                    ft.Container(
                        width=12,
                        height=12,
                        border_radius=6,
                        bgcolor=color,
                        border=ft.Border.all(1.5, "#333333"),
                    ),
                    ft.Text(texto, size=12, color="#111111"),
                ],
            )

        cuerpo = ft.Container(
            padding=ft.Padding(24, 14, 24, 16),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Text("Productos en el inventario:", size=14, weight=ft.FontWeight.BOLD, color="#000000"),
                    ft.Container(
                        height=280,
                        content=ft.Column(filas_productos, spacing=6, scroll=ft.ScrollMode.AUTO),
                    ),
                    ft.Text("Urgencias de Productos:", size=14, weight=ft.FontWeight.BOLD, color="#000000"),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            item_leyenda("#E11D48", "Alta"),
                            item_leyenda("#F97316", "Media"),
                            item_leyenda("#F3F4F6", "Sin urgencia"),
                        ],
                    ),
                    ft.Container(height=4),
                    ft.Row([boton_degradado("Regresar", ir_home, es_gris=True)], alignment=ft.MainAxisAlignment.CENTER),
                ],
            ),
        )

        page.add(ft.Column([header, cuerpo], spacing=0, scroll=ft.ScrollMode.AUTO, expand=True))

    # ==========================================
    # 5. PANTALLA PRODUCTOS POR VENCER
    # ==========================================
    def ir_por_vencer(e=None):
        page.clean()
        header = cabecera(
            [
                ft.Text("Productos por Vencer", size=21, weight=ft.FontWeight.BOLD, color="#000000"),
                ft.Text("Prioriza su consumo para evitar desperdicios", size=12, color="#111111"),
            ],
            alto=100,
        )

        alta, media, caducados = [], [], []
        for p in inventario:
            u = calcular_urgencia(p["fecha"])
            if u == "alta":
                alta.append(p)
            elif u == "media":
                media.append(p)
            elif u == "caducado":
                caducados.append(p)

        def crear_lista_urgencia(lista, tipo):
            if not lista:
                return [ft.Text("Ningún producto en esta categoría.", size=11, italic=True, color="#666666")]
            items = []
            for p in lista:
                if tipo == "caducado":
                    indicador = ft.Icon(ft.Icons.CLOSE, color="#DC2626", size=16)
                    detalle = f" – Vencido: {p['fecha']}"
                else:
                    color = "#E11D48" if tipo == "alta" else "#F97316"
                    indicador = ft.Container(
                        width=12, height=12, border_radius=6, bgcolor=color, border=ft.Border.all(1.5, "#333333")
                    )
                    detalle = f" – {p['cantidad']} – Vence: {p['fecha']}"

                items.append(
                    ft.Row(
                        spacing=8,
                        controls=[
                            indicador,
                            ft.Text(
                                spans=[
                                    ft.TextSpan(f"{p['emoji']} "),
                                    ft.TextSpan(p["nombre"], ft.TextStyle(weight=ft.FontWeight.BOLD)),
                                    ft.TextSpan(detalle, ft.TextStyle(italic=True)),
                                ],
                                size=12,
                                color="#111111",
                            ),
                        ],
                    )
                )
            return items

        cuerpo = ft.Container(
            padding=ft.Padding(24, 14, 24, 16),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Container(
                        height=430,
                        content=ft.Column(
                            scroll=ft.ScrollMode.AUTO,
                            spacing=10,
                            controls=[
                                ft.Text("Productos con Urgencia Alta (Próximos 2 días):", size=14, weight=ft.FontWeight.BOLD),
                                ft.Column(crear_lista_urgencia(alta, "alta"), spacing=5),
                                ft.Text("Productos con Urgencia Media (Próximos 5 días):", size=14, weight=ft.FontWeight.BOLD),
                                ft.Column(crear_lista_urgencia(media, "media"), spacing=5),
                                ft.Text("Productos Caducados:", size=14, weight=ft.FontWeight.BOLD),
                                ft.Column(crear_lista_urgencia(caducados, "caducado"), spacing=5),
                            ],
                        ),
                    ),
                    ft.Row([boton_degradado("Regresar", ir_home, es_gris=True)], alignment=ft.MainAxisAlignment.CENTER),
                ],
            ),
        )

        page.add(ft.Column([header, cuerpo], spacing=0, scroll=ft.ScrollMode.AUTO, expand=True))

    # ==========================================
    # 6. PANTALLA EDITAR PRODUCTO
    # ==========================================
    def ir_editar(e=None):
        page.clean()
        indice_seleccionado = {"idx": None}

        f_fecha = campo_texto("Fecha de Vencimiento:", "Introduce aqui fecha")
        f_cantidad = campo_texto("Cantidad:", "Introduce aqui cantidad")
        f_categoria = campo_desplegable(
            "Categoría:",
            "Selecciona una categoría",
            [(c, c) for c in CATEGORIAS],
        )

        def al_seleccionar_producto(e):
            if e.control.value is None:
                return
            idx = int(e.control.value)
            indice_seleccionado["idx"] = idx
            prod = inventario[idx]
            f_fecha.controls[1].value = prod["fecha"]
            f_cantidad.controls[1].value = prod["cantidad"]
            f_categoria.controls[1].value = prod["categoria"] if prod["categoria"] in CATEGORIAS else "Otros"
            page.update()

        opciones_inventario = [
            (str(i), f"{p['emoji']} {p['nombre']} – {p['cantidad']} ({p['fecha']})")
            for i, p in enumerate(inventario)
        ]

        selector_producto = campo_desplegable(
            "Seleccionar producto:",
            "Elige un producto del inventario",
            opciones_inventario,
            on_change=al_seleccionar_producto,
        )

        def guardar_edicion(e):
            idx = indice_seleccionado["idx"]
            if idx is None:
                mostrar_mensaje("Primero selecciona un producto de la lista.", "#B91C1C")
                return

            prod = inventario[idx]
            prod["fecha"] = f_fecha.controls[1].value.strip() or prod["fecha"]
            prod["cantidad"] = f_cantidad.controls[1].value.strip() or prod["cantidad"]
            prod["categoria"] = f_categoria.controls[1].value or prod["categoria"]
            prod["emoji"] = obtener_emoji(prod["nombre"], prod["categoria"])
            mostrar_mensaje(f"'{prod['nombre']}' actualizado correctamente.")
            ir_ver_productos()

        header = cabecera(
            [
                ft.Text("Editar Producto", size=21, weight=ft.FontWeight.BOLD, color="#000000"),
                ft.Text("Elige el producto y actualiza sus datos", size=13, color="#111111"),
            ],
            alto=100,
        )

        cuerpo = ft.Container(
            padding=ft.Padding(28, 14, 28, 16),
            content=ft.Column(
                spacing=10,
                controls=[
                    selector_producto,
                    ft.Text("Datos del producto:", size=14, weight=ft.FontWeight.BOLD, color="#000000"),
                    f_fecha,
                    f_cantidad,
                    f_categoria,
                    ft.Container(height=4),
                    ft.Column(
                        spacing=10,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            boton_degradado("Editar", guardar_edicion),
                            boton_degradado("Regresar", ir_home, es_gris=True),
                        ],
                    ),
                ],
            ),
        )

        page.add(ft.Column([header, cuerpo], spacing=0, scroll=ft.ScrollMode.AUTO, expand=True))

    # ==========================================
    # 7. PANTALLA ELIMINAR PRODUCTO
    # ==========================================
    def ir_eliminar(e=None):
        page.clean()
        header = cabecera(
            [
                ft.Text("Eliminar Producto", size=21, weight=ft.FontWeight.BOLD, color="#000000"),
                ft.Text("Selecciona los productos a retirar", size=13, color="#111111"),
            ],
            alto=100,
        )

        checks = []
        for idx, prod in enumerate(inventario):
            cb = ft.Checkbox(
                value=False,
                active_color="#16A34A",
                check_color="white",
            )
            checks.append((cb, idx))

        lista_ui = [
            ft.Row(
                spacing=4,
                controls=[
                    cb,
                    ft.Text(
                        spans=[
                            ft.TextSpan(f"{inventario[idx]['emoji']} "),
                            ft.TextSpan(inventario[idx]["nombre"], ft.TextStyle(weight=ft.FontWeight.BOLD)),
                            ft.TextSpan(f" – {inventario[idx]['cantidad']} – Vence: {inventario[idx]['fecha']}"),
                        ],
                        size=12,
                        color="#111111",
                    ),
                ],
            )
            for cb, idx in checks
        ]

        def confirmar_eliminacion(e):
            indices_a_borrar = [idx for cb, idx in checks if cb.value]
            if not indices_a_borrar:
                mostrar_mensaje("Selecciona al menos un producto para eliminar.", "#B91C1C")
                return

            for idx in sorted(indices_a_borrar, reverse=True):
                inventario.pop(idx)

            mostrar_mensaje(f"Se eliminaron {len(indices_a_borrar)} producto(s).")
            ir_ver_productos()

        cuerpo = ft.Container(
            padding=ft.Padding(24, 14, 24, 16),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Text("Inventario actual:", size=14, weight=ft.FontWeight.BOLD, color="#000000"),
                    ft.Container(
                        height=330,
                        content=ft.Column(lista_ui, spacing=2, scroll=ft.ScrollMode.AUTO),
                    ),
                    ft.Column(
                        spacing=10,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            boton_degradado("Eliminar", confirmar_eliminacion),
                            boton_degradado("Regresar", ir_home, es_gris=True),
                        ],
                    ),
                ],
            ),
        )

        page.add(ft.Column([header, cuerpo], spacing=0, scroll=ft.ScrollMode.AUTO, expand=True))

    # Iniciar en Login
    ir_login()

ft.run(main)