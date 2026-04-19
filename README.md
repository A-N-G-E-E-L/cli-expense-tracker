# 💰 CLI Expense Tracker

Registra y analiza tus gastos personales directamente desde la terminal. Los datos se guardan en CSV para fácil edición y respaldo.

## ✨ Características
- 📁 Almacenamiento en CSV (fácil de editar en Excel/Google Sheets)
- 🔍 Filtrar gastos por categoría o fecha
- 📊 Resumen automático por categoría
- 🛡️ Sin dependencias externas, 100% Python estándar

## 🚀 Uso
```bash
# Agregar un gasto
python expense_tracker.py add "Café" comida 3.50
python expense_tracker.py add "Uber" transporte 12.00 -d 2024-04-15

# Listar gastos
python expense_tracker.py list
python expense_tracker.py list -c comida
python expense_tracker.py list -n 5  # Últimos 5 gastos

# Ver resumen por categoría
python expense_tracker.py summary