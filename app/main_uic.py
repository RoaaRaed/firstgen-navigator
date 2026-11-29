"""Entry point for the University of Illinois Chicago (UIC) deployment.

Streamlit Community Cloud will not deploy the same repository, branch and main file twice, so a
second institution needs its own main file. This one only chooses the institution and then runs
the normal app (app/main.py). Nothing else differs: same code, different institution folder.

Use it as the "Main file path" of the second app:  app/main_uic.py
(A third institution: copy this file, change the slug, point a new app at the copy.)
"""
import os
import runpy
from pathlib import Path

INSTITUTION = "uic"

# setdefault: a value the person already set (for example in Secrets) is left alone.
os.environ.setdefault("INSTITUTION", INSTITUTION)

runpy.run_path(str(Path(__file__).with_name("main.py")), run_name="__main__")
