import os
import sys

# Permite correr `python3 -m unittest` desde la raíz del repo sin instalar el paquete.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
