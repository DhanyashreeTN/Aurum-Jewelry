"""Paths and settings."""
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE, 'database', 'store.db')
SCHEMA_FILE = os.path.join(BASE, 'database', 'schema.sql')
UPLOAD_DIR = os.path.join(BASE, 'uploads')
FRONTEND_DIR = os.path.join(BASE, 'frontend')
TEST_CARD = '4242424242424242'  # test-mode payment gateway card
