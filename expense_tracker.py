#!/usr/bin/env python3
"""
💰 CLI Expense Tracker
Registra, lista y resume tus gastos personales desde la terminal.
Datos guardados en CSV para fácil edición y respaldo.
"""

import csv
import os
import argparse
from datetime import datetime

# Nombre del archivo donde se guardarán los gastos
DATA_FILE = "expenses.csv"

def initialize_csv():
    """Crea el archivo CSV con encabezados si no existe."""
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["date", "description", "category", "amount"])
        print(f"📁 Archivo '{DATA_FILE}' creado exitosamente.")

def add_expense(description: str, category: str, amount: float, date: str = None):
    """Agrega un nuevo gasto al archivo CSV."""
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")
    
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([date, description, category, amount])
    
    print(f"✅ Gasto agregado: ${amount:.2f} - {description} ({category}) - {date}")

def list_expenses(category: str = None, limit: int = None):
    """Muestra los gastos registrados, con filtros opcionales."""
    if not os.path.exists(DATA_FILE):
        print("⚠️  No hay gastos registrados aún. Usa 'add' para agregar uno.")
        return
    
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        expenses = list(reader)
    
    if not expenses:
        print("📭 No hay gastos registrados.")
        return
    
    # Filtrar por categoría si se especifica
    if category:
        expenses = [e for e in expenses if e["category"].lower() == category.lower()]
    
    # Limitar resultados si se especifica
    if limit:
        expenses = expenses[-limit:]
    
    # Mostrar encabezado
    print(f"\n{'Fecha':<12} {'Descripción':<25} {'Categoría':<15} {'Monto':>10}")
    print("-" * 65)
    
    total = 0
    for e in expenses:
        amount = float(e["amount"])
        total += amount
        print(f"{e['date']:<12} {e['description']:<25} {e['category']:<15} ${amount:>9.2f}")
    
    print("-" * 65)
    print(f"{'TOTAL':<52} ${total:>9.2f}\n")

def summary():
    """Muestra un resumen de gastos por categoría."""
    if not os.path.exists(DATA_FILE):
        print("⚠️  No hay gastos registrados aún.")
        return
    
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        expenses = list(reader)
    
    if not expenses:
        print("📭 No hay gastos registrados.")
        return
    
    # Agrupar por categoría
    by_category = {}
    for e in expenses:
        cat = e["category"]
        amount = float(e["amount"])
        by_category[cat] = by_category.get(cat, 0) + amount
    
    # Mostrar resumen
    print(f"\n{'Categoría':<20} {'Total':>15}")
    print("-" * 35)
    grand_total = 0
    for cat, total in sorted(by_category.items()):
        grand_total += total
        print(f"{cat:<20} ${total:>14.2f}")
    print("-" * 35)
    print(f"{'GRAN TOTAL':<20} ${grand_total:>14.2f}\n")

def main() -> None:
    """Función principal: parsea argumentos y ejecuta la acción."""
    parser = argparse.ArgumentParser(
        description="💰 Tracker de gastos personal desde la terminal."
    )
    
    # Subcomandos
    subparsers = parser.add_subparsers(dest="command", help="Comandos disponibles")
    
    # Comando: add
    add_parser = subparsers.add_parser("add", help="Agregar un nuevo gasto")
    add_parser.add_argument("description", help="Descripción del gasto")
    add_parser.add_argument("category", help="Categoría (ej: comida, transporte, ocio)")
    add_parser.add_argument("amount", type=float, help="Monto en números (ej: 15.50)")
    add_parser.add_argument("-d", "--date", help="Fecha (YYYY-MM-DD). Default: hoy")
    
    # Comando: list
    list_parser = subparsers.add_parser("list", help="Listar gastos")
    list_parser.add_argument("-c", "--category", help="Filtrar por categoría")
    list_parser.add_argument("-n", "--limit", type=int, help="Mostrar últimos N gastos")
    
    # Comando: summary
    subparsers.add_parser("summary", help="Mostrar resumen por categoría")
    
    args = parser.parse_args()
    
    # Inicializar archivo CSV la primera vez
    initialize_csv()
    
    # Ejecutar comando
    if args.command == "add":
        add_expense(args.description, args.category, args.amount, args.date)
    elif args.command == "list":
        list_expenses(args.category, args.limit)
    elif args.command == "summary":
        summary()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()