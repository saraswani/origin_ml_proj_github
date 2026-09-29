import sys
import os

# Add root, backend, and ml to sys.path for Vercel serverless runtime
root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
backend_dir = os.path.join(root_dir, "backend")
ml_dir = os.path.join(root_dir, "ml")

for p in [root_dir, backend_dir, ml_dir]:
    if p not in sys.path:
        sys.path.insert(0, p)

from backend.main import app
