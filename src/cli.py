#!/usr/bin/env python3
"""
zen-tasks - Gestor de tareas profesional con prioridades, categorías y seguimiento de completadas

Uso:
    zen-tasks add "Comprar leche" --priority high --category compras
    zen-tasks list
    zen-tasks done 1
    zen-tasks stats
"""
import argparse
import sys
from .database import init_db
from .core import add_task, list_tasks, complete_task, delete_task, get_stats

def main():
    init_db()
    
    parser = argparse.ArgumentParser(
        description='✅ zen-tasks - Gestor de tareas profesional con prioridades, categorías y seguimiento de completadas',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  # Agregar tarea simple
  %(prog)s add "Revisar email"
  
  # Agregar tarea prioritaria con fecha límite
  %(prog)s add "Entregar reporte" --priority high --due 2026-02-10
  
  # Agregar tarea con categoría
  %(prog)s add "Comprar café" --category compras --priority medium
  
  # Listar tareas pendientes
  %(prog)s list
  
  # Listar todas las tareas
  %(prog)s list --all
  
  # Completar tarea #1
  %(prog)s done 1
  
  # Ver estadísticas
  %(prog)s stats
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Comandos disponibles')
    
    # Comando: add
    add_parser = subparsers.add_parser('add', help='Agregar nueva tarea')
    add_parser.add_argument('title', help='Título de la tarea')
    add_parser.add_argument('--description', help='Descripción detallada')
    add_parser.add_argument('--priority', choices=['low', 'medium', 'high', 'urgent'],
                           default='medium', help='Prioridad (default: medium)')
    add_parser.add_argument('--category', default='general',
                           help='Categoría (default: general)')
    add_parser.add_argument('--due', help='Fecha límite (YYYY-MM-DD)')
    
    # Comando: list
    list_parser = subparsers.add_parser('list', help='Listar tareas')
    list_parser.add_argument('--all', action='store_true',
                            help='Mostrar todas las tareas incluyendo completadas')
    list_parser.add_argument('--category', help='Filtrar por categoría')
    
    # Comando: done
    done_parser = subparsers.add_parser('done', help='Marcar tarea como completada')
    done_parser.add_argument('id', type=int, help='ID de la tarea')
    
    # Comando: delete
    delete_parser = subparsers.add_parser('delete', help='Eliminar tarea permanentemente')
    delete_parser.add_argument('id', type=int, help='ID de la tarea')
    
    # Comando: stats
    stats_parser = subparsers.add_parser('stats', help='Ver estadísticas')
    
    args = parser.parse_args()
    
    if args.command == 'add':
        task_id = add_task(args.title, args.priority, args.category, args.due, args.description)
        emoji = {'urgent': '🚨', 'high': '🔴', 'medium': '🟡', 'low': '🟢'}.get(args.priority, '⚪')
        print(f"{emoji} Tarea #{task_id} agregada: {args.title}")
        if args.due:
            print(f"   📅 Vence: {args.due}")
    
    elif args.command == 'list':
        status = 'all' if args.all else 'pending'
        tasks = list_tasks('pending' if status == 'pending' else 'pending', args.category)
        if args.all:
            # Mostrar todas
            conn = __import__('src.database', fromlist=['get_connection']).get_connection()
            cursor = conn.cursor()
            query = "SELECT * FROM tasks"
            params = []
            if args.category:
                query += " WHERE category = ?"
                params.append(args.category)
            query += " ORDER BY status, priority DESC"
            cursor.execute(query, params)
            tasks = cursor.fetchall()
            conn.close()
        
        if not tasks:
            print("📭 No hay tareas")
            return
        
        print(f"\n📋 TAREAS ({len(tasks)}):\n")
        for task in tasks:
            emoji = {'urgent': '🚨', 'high': '🔴', 'medium': '🟡', 'low': '🟢'}.get(task[3], '⚪')
            status_emoji = '✅' if task[6] == 'completed' else '⏳'
            due = f" (📅 {task[5]})" if task[5] else ""
            print(f"{status_emoji} {emoji} #{task[0]} [{task[4]}] {task[1]}{due}")
    
    elif args.command == 'done':
        complete_task(args.id)
        print(f"✅ Tarea #{args.id} completada")
    
    elif args.command == 'delete':
        delete_task(args.id)
        print(f"🗑️  Tarea #{args.id} eliminada")
    
    elif args.command == 'stats':
        stats = get_stats()
        total = sum(stats.values())
        print(f"\n📊 ESTADÍSTICAS:")
        print(f"   Total: {total}")
        print(f"   ✅ Completadas: {stats.get('completed', 0)}")
        print(f"   ⏳ Pendientes: {stats.get('pending', 0)}")
        if total > 0:
            pct = (stats.get('completed', 0) / total) * 100
            print(f"   📈 Productividad: {pct:.1f}%")
    
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
