# EXACT: for d=3 seed {0,1,2,3} in Z_4, check X_{j1}+X_{j2}+X_{j3}=Z_M for each chosen J_r (key claim of App. A)
import importlib.util,sys
spec=importlib.util.spec_from_file_location("cb",__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"check_blowup.py"))
