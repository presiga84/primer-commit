
# Completa este archivo con los datos reales de tu proyecto
# Ejecutalo con: python info-proyecto.py

# ── DATOS DEL PROYECTO ──────────────────────────────────────
nombre_proyecto = "topher"
descripcion = "Aplicación web que integra frontend en React con backend Django para gestionar funcionalidades modernas y seguras, con base de datos MySQL y diseño responsivo."
tecnologias = ["Vite", "React", "Django", "Python", "MySQL", "Tailwind"]
integrantes = ["Julian Presiga", "Juan Velilla", "Daniel Bustos", "Cristian Vasquez"]
funcionalidades = [         # lista las funcionalidades principales
    "Interfaz de usuario construida con Vite y React",
    "Conexión con backend Django para la lógica de negocio",
    "Gestión de datos en MySQL",
    "Validaciones de seguridad para formularios",
    "Diseño responsivo con Tailwind",
]
estado = "En construccion"

# ── TAREAS DEL EQUIPO ────────────────────────────────────────
tareas_completadas = [
    "Configurar la base de datos MySQL",
    "Levantar el backend Django",
    "Definir la estructura inicial del proyecto",
]
tareas_pendientes = [
    "Implementar validaciones de seguridad",
    "Terminar el frontend con Vite + React",
    "Integrar el frontend con el backend Django",
    "Ajustar estilos y diseño con Tailwind",
]
tareas_en_progreso = [
    "Construir la interfaz del frontend",
    "Crear y probar validaciones",
    "Diseñar componentes y rutas para el frontend",
]

# ── FUNCIONES ────────────────────────────────────────────────
def mostrar_info():
    print("=" * 45)
    print(f"  PROYECTO: {nombre_proyecto}")
    print("=" * 45)
    print(f"  Descripcion : {descripcion}")
    print(f"  Estado      : {estado}")
    print(f"  Tecnologias : {', '.join(tecnologias)}")
    print(f"  Integrantes : {', '.join(integrantes)}")

def mostrar_funcionalidades():
    print("\n  FUNCIONALIDADES:")
    for i, f in enumerate(funcionalidades, 1):
        print(f"    {i}. {f}")

def mostrar_tareas():
    print("\n  TAREAS COMPLETADAS:")
    for t in tareas_completadas:
        print(f"    [x] {t}")
    print("\n  EN PROGRESO:")
    for t in tareas_en_progreso:
        print(f"    [~] {t}")
    print("\n  PENDIENTES:")
    for t in tareas_pendientes:
        print(f"    [ ] {t}")
    total = len(tareas_completadas) + len(tareas_pendientes) + len(tareas_en_progreso)
    print(f"\n  Total tareas: {total} | Completadas: {len(tareas_completadas)}")

# ── EJECUTAR ─────────────────────────────────────────────────
mostrar_info()
mostrar_funcionalidades()
mostrar_tareas()
print("\n" + "=" * 45)