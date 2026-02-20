#!/usr/bin/env bash
# start.sh — One-shot startup: create DB, migrate, and run the dev server
# Usage: bash start.sh [port]

set -e  # Exit immediately on error

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_DIR="$PROJECT_ROOT/healthcare_backend"
PORT="${1:-8000}"

echo ""
echo "╔═══════════════════════════════════════════════╗"
echo "║       Healthcare Backend — Startup Script      ║"
echo "╚═══════════════════════════════════════════════╝"
echo ""

# Activate virtual environment if it exists
if [ -f "$PROJECT_ROOT/.venv/bin/activate" ]; then
    echo "🐍 Activating virtual environment..."
    source "$PROJECT_ROOT/.venv/bin/activate"
else
    echo "⚠️  No .venv found, using system Python..."
fi

# Step 1: Ensure dependencies are installed
echo ""
echo "📦 Checking dependencies..."
pip install -r "$PROJECT_ROOT/requirements.txt" -q

# Step 2: Create database if it doesn't exist
echo ""
echo "🗄️  Initialising database..."
python "$PROJECT_ROOT/db_init.py"

# Step 3: Run Django migrations (creates all tables)
echo ""
echo "🔄 Running migrations..."
cd "$BACKEND_DIR"
python manage.py makemigrations --no-input
python manage.py migrate --no-input

echo ""
echo "✅ All migrations applied successfully."

# Step 4: Start the development server
echo ""
echo "🚀 Starting Django development server on port $PORT..."
echo "   → API base URL: http://127.0.0.1:$PORT/api/"
echo ""
python manage.py runserver "0.0.0.0:$PORT"
