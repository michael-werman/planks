"""Load ../near_pencil/rho_bb.py without writing __pycache__ anywhere (FLOATING POINT routine, see its docstring)."""
import sys, os, importlib.util
sys.dont_write_bytecode = True
_here = os.path.dirname(os.path.abspath(__file__))
_path = os.path.join(_here, '..', 'near_pencil', 'rho_bb.py')
_spec = importlib.util.spec_from_file_location('rho_bb_np', _path)
rho_bb_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rho_bb_mod)
rho_bb = rho_bb_mod.rho_bb
