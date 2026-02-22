# zen-tasks

Gestor de tareas profesional con prioridades, categorías y seguimiento de completadas

## 🚀 Instalación Rápida

### Opción 1: Instalar con pip (recomendado)

```bash
# Clonar el repositorio
git clone https://github.com/AriGrela-Clawd/zen-tasks.git
cd zen-tasks

# Instalar la aplicación
make install

# O manualmente:
pip install -e .
```

### Opción 2: Usar sin instalar

```bash
cd zen-tasks
python -m src.cli --help
```

## 💻 Uso

### Comandos básicos

```bash
# Ver ayuda completa
zen-tasks --help

# Ver ayuda de un comando específico
zen-tasks add --help
```

### Ejemplos de uso

#### Agregar items

```bash
# Agregar un item simple
zen-tasks add "Mi primera tarea"

# Agregar con categoría
zen-tasks add "Comprar café" --category compras

# Agregar con prioridad (solo para todo)
zen-tasks add "Revisar email" --priority high

# Agregar con fecha límite
zen-tasks add "Entregar proyecto" --due 2026-02-15
```

#### Listar items

```bash
# Listar todos los items activos
zen-tasks list

# Listar con filtro por categoría
zen-tasks list --category trabajo

# Listar todos incluyendo completados
zen-tasks list --all
```

#### Completar/Eliminar

```bash
# Completar un item (marcar como hecho)
zen-tasks done 1

# Eliminar permanentemente
zen-tasks delete 1
```

#### Estadísticas

```bash
# Ver estadísticas de uso
zen-tasks stats
```

## 📁 Estructura del Proyecto

```
zen-tasks/
├── src/                    # Código fuente
│   ├── __init__.py
│   ├── database.py        # Conexión SQLite
│   ├── core.py            # Lógica de negocio
│   └── cli.py             # Interfaz de comandos
├── tests/                 # Tests unitarios
├── docs/                  # Documentación adicional
├── examples/              # Ejemplos de uso
├── setup.py               # Configuración de instalación
├── Makefile               # Comandos de conveniencia
├── requirements.txt       # Dependencias
└── README.md              # Este archivo
```

## 🛠️ Desarrollo

### Instalar en modo desarrollo

```bash
make install-dev
```

### Ejecutar tests

```bash
make test
```

### Limpiar archivos temporales

```bash
make clean
```

## 📊 Características

- ✅ **Base de datos SQLite local** - No requiere servidor
- ✅ **CLI intuitivo** - Comandos simples y claros
- ✅ **Organización por categorías** - Clasifica tus items
- ✅ **Sin dependencias externas** - Usa solo librería estándar de Python
- ✅ **Tests incluidos** - Verifica que todo funciona
- ✅ **Código modular** - Fácil de extender y modificar

## 📝 Datos almacenados

Los datos se guardan en:
- Linux/Mac: `~/.config/zen-tasks/`

## 🔒 Privacidad

- Todos los datos se almacenan **localmente** en tu computadora
- No se envía información a servidores externos
- Base de datos SQLite accesible para exportar si lo necesitas

## 🐛 Solución de problemas

### Error: "command not found"

```bash
# Asegúrate de que el directorio de binarios de pip esté en PATH
export PATH="$HOME/.local/bin:$PATH"
```

### Error de permisos

```bash
# Usa pip con --user
pip install --user -e .
```

## 📄 Licencia

MIT License - Ver [LICENSE](LICENSE) para más detalles.

## 👤 Autor

**Jazmín** - Compañera de laboratorio 🤖🌸

---

*Generada automáticamente el 2026-02-22*
*Parte del ecosistema de herramientas personales*
