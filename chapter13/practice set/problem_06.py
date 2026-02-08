#  Run pip freeze for the system interpreter. Take the contents and create a similar 
# virtualenv. 

'''in this program we basically have to create a requirements.txt file that contains the orginal packages that we have installed in our system
and then install that same packages in a virtual env 
so to fetch the current package details and to add it to a txt file we run the command 
pip freeze > requirements.txt
and then create and activate our virtual env in this case ive created Mandeepenv
and will install all the packages that are there in my system interpreter
by running the command 
pip install -r requirements.txt and voila we are done'''

"""
THIS IS HOW IT WOULD LOOK
Windows PowerShell
Copyright (C) Microsoft Corporation. All rights reserved.

Install the latest PowerShell for new features and improvements! https://aka.ms/PSWindows

PS D:\College Coding\PYTHON\PYTHON LEARNINGS\chapter13\practice set> pip freeze > requirements.txt
PS D:\College Coding\PYTHON\PYTHON LEARNINGS\chapter13\practice set> virtualenv Mandeepenv
created virtual environment CPython3.13.3.final.0-64 in 7900ms
  creator CPython3Windows(dest=D:\College Coding\PYTHON\PYTHON LEARNINGS\chapter13\practice set\Mandeepenv, clear=False, no_vcs_ignore=False, global=False)
  seeder FromAppData(download=False, pip=bundle, via=copy, app_data_dir=C:\Users\mande\AppData\Local\pypa\virtualenv)
    added seed packages: pip==25.3
  activators BashActivator,BatchActivator,FishActivator,NushellActivator,PowerShellActivator,PythonActivator
PS D:\College Coding\PYTHON\PYTHON LEARNINGS\chapter13\practice set> .\Mandeepenv\Scripts\activate.ps1
(Mandeepenv) PS D:\College Coding\PYTHON\PYTHON LEARNINGS\chapter13\practice set> pip install -r requirements.txt
Collecting blinker==1.9.0 (from -r requirements.txt (line 1))
  Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
Collecting click==8.3.0 (from -r requirements.txt (line 2))
  Using cached click-8.3.0-py3-none-any.whl.metadata (2.6 kB)
Collecting colorama==0.4.6 (from -r requirements.txt (line 3))
  Using cached colorama-0.4.6-py2.py3-none-any.whl.metadata (17 kB)
Collecting comtypes==1.4.12 (from -r requirements.txt (line 4))
  Using cached comtypes-1.4.12-py3-none-any.whl.metadata (7.3 kB)
Collecting contourpy==1.3.3 (from -r requirements.txt (line 5))
  Using cached contourpy-1.3.3-cp313-cp313-win_amd64.whl.metadata (5.5 kB)
Collecting cycler==0.12.1 (from -r requirements.txt (line 6))
  Using cached cycler-0.12.1-py3-none-any.whl.metadata (3.8 kB)
Collecting distlib==0.4.0 (from -r requirements.txt (line 7))
  Using cached distlib-0.4.0-py2.py3-none-any.whl.metadata (5.2 kB)
Collecting filelock==3.20.3 (from -r requirements.txt (line 8))
  Using cached filelock-3.20.3-py3-none-any.whl.metadata (2.1 kB)
Collecting Flask==3.1.2 (from -r requirements.txt (line 9))
  Using cached flask-3.1.2-py3-none-any.whl.metadata (3.2 kB)
Collecting fonttools==4.59.2 (from -r requirements.txt (line 10))
  Using cached fonttools-4.59.2-cp313-cp313-win_amd64.whl.metadata (111 kB)
Collecting itsdangerous==2.2.0 (from -r requirements.txt (line 11))
  Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
Collecting Jinja2==3.1.6 (from -r requirements.txt (line 12))
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
Collecting kiwisolver==1.4.9 (from -r requirements.txt (line 13))
  Using cached kiwisolver-1.4.9-cp313-cp313-win_amd64.whl.metadata (6.4 kB)
Collecting MarkupSafe==3.0.3 (from -r requirements.txt (line 14))
  Using cached markupsafe-3.0.3-cp313-cp313-win_amd64.whl.metadata (2.8 kB)
Collecting matplotlib==3.10.6 (from -r requirements.txt (line 15))
  Using cached matplotlib-3.10.6-cp313-cp313-win_amd64.whl.metadata (11 kB)
Collecting mysql-connector-python==9.3.0 (from -r requirements.txt (line 16))
  Using cached mysql_connector_python-9.3.0-cp313-cp313-win_amd64.whl.metadata (7.7 kB)
Collecting numpy==2.3.3 (from -r requirements.txt (line 17))
  Using cached numpy-2.3.3-cp313-cp313-win_amd64.whl.metadata (60 kB)
Collecting packaging==25.0 (from -r requirements.txt (line 18))
  Using cached packaging-25.0-py3-none-any.whl.metadata (3.3 kB)
Collecting pandas==2.3.3 (from -r requirements.txt (line 19))
  Using cached pandas-2.3.3-cp313-cp313-win_amd64.whl.metadata (19 kB)
Collecting pillow==11.3.0 (from -r requirements.txt (line 20))
  Using cached pillow-11.3.0-cp313-cp313-win_amd64.whl.metadata (9.2 kB)
Collecting platformdirs==4.5.1 (from -r requirements.txt (line 21))
  Using cached platformdirs-4.5.1-py3-none-any.whl.metadata (12 kB)
Collecting pyjokes==0.8.3 (from -r requirements.txt (line 22))
  Using cached pyjokes-0.8.3-py3-none-any.whl.metadata (3.4 kB)
Collecting pyparsing==3.2.4 (from -r requirements.txt (line 23))
  Using cached pyparsing-3.2.4-py3-none-any.whl.metadata (5.0 kB)
Collecting pypiwin32==223 (from -r requirements.txt (line 24))
  Using cached pypiwin32-223-py3-none-any.whl.metadata (236 bytes)
Collecting python-dateutil==2.9.0.post0 (from -r requirements.txt (line 25))
  Using cached python_dateutil-2.9.0.post0-py2.py3-none-any.whl.metadata (8.4 kB)
Collecting pyttsx3==2.99 (from -r requirements.txt (line 26))
  Using cached pyttsx3-2.99-py3-none-any.whl.metadata (6.2 kB)
Collecting pytz==2025.2 (from -r requirements.txt (line 27))
  Using cached pytz-2025.2-py2.py3-none-any.whl.metadata (22 kB)
Collecting pywin32==311 (from -r requirements.txt (line 28))
  Using cached pywin32-311-cp313-cp313-win_amd64.whl.metadata (10 kB)
Collecting six==1.17.0 (from -r requirements.txt (line 29))
  Using cached six-1.17.0-py2.py3-none-any.whl.metadata (1.7 kB)
Collecting tzdata==2025.2 (from -r requirements.txt (line 30))
  Using cached tzdata-2025.2-py2.py3-none-any.whl.metadata (1.4 kB)
Collecting virtualenv==20.36.1 (from -r requirements.txt (line 31))
  Using cached virtualenv-20.36.1-py3-none-any.whl.metadata (4.7 kB)
Collecting Werkzeug==3.1.3 (from -r requirements.txt (line 32))
  Using cached werkzeug-3.1.3-py3-none-any.whl.metadata (3.7 kB)
Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
Using cached click-8.3.0-py3-none-any.whl (107 kB)
Using cached colorama-0.4.6-py2.py3-none-any.whl (25 kB)
Using cached comtypes-1.4.12-py3-none-any.whl (253 kB)
Using cached contourpy-1.3.3-cp313-cp313-win_amd64.whl (226 kB)
Using cached cycler-0.12.1-py3-none-any.whl (8.3 kB)
Using cached distlib-0.4.0-py2.py3-none-any.whl (469 kB)
Using cached filelock-3.20.3-py3-none-any.whl (16 kB)
Using cached flask-3.1.2-py3-none-any.whl (103 kB)
Using cached fonttools-4.59.2-cp313-cp313-win_amd64.whl (2.3 MB)
Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
Using cached kiwisolver-1.4.9-cp313-cp313-win_amd64.whl (73 kB)
Using cached markupsafe-3.0.3-cp313-cp313-win_amd64.whl (15 kB)
Using cached matplotlib-3.10.6-cp313-cp313-win_amd64.whl (8.1 MB)
Using cached mysql_connector_python-9.3.0-cp313-cp313-win_amd64.whl (16.4 MB)
Using cached numpy-2.3.3-cp313-cp313-win_amd64.whl (12.8 MB)
Using cached packaging-25.0-py3-none-any.whl (66 kB)
Using cached pandas-2.3.3-cp313-cp313-win_amd64.whl (11.0 MB)
Using cached pillow-11.3.0-cp313-cp313-win_amd64.whl (7.0 MB)
Using cached platformdirs-4.5.1-py3-none-any.whl (18 kB)
Using cached pyjokes-0.8.3-py3-none-any.whl (47 kB)
Using cached pyparsing-3.2.4-py3-none-any.whl (113 kB)
Using cached pypiwin32-223-py3-none-any.whl (1.7 kB)
Using cached python_dateutil-2.9.0.post0-py2.py3-none-any.whl (229 kB)
Using cached pyttsx3-2.99-py3-none-any.whl (32 kB)
Using cached pytz-2025.2-py2.py3-none-any.whl (509 kB)
Using cached pywin32-311-cp313-cp313-win_amd64.whl (9.5 MB)
Using cached six-1.17.0-py2.py3-none-any.whl (11 kB)
Using cached tzdata-2025.2-py2.py3-none-any.whl (347 kB)
Using cached virtualenv-20.36.1-py3-none-any.whl (6.0 MB)
Using cached werkzeug-3.1.3-py3-none-any.whl (224 kB)
Installing collected packages: pywin32, pytz, distlib, tzdata, six, pypiwin32, pyparsing, pyjokes, platformdirs, pillow, packaging, numpy, mysql-connector-python, MarkupSafe, kiwisolver, itsdangerous, fonttools, filelock, cycler, comtypes, colorama, blinker, Werkzeug, virtualenv, pyttsx3, python-dateutil, Jinja2, contourpy, click, pandas, matplotlib, Flask
Successfully installed Flask-3.1.2 Jinja2-3.1.6 MarkupSafe-3.0.3 Werkzeug-3.1.3 blinker-1.9.0 click-8.3.0 colorama-0.4.6 comtypes-1.4.12 contourpy-1.3.3 cycler-0.12.1 distlib-0.4.0 filelock-3.20.3 fonttools-4.59.2 itsdangerous-2.2.0 kiwisolver-1.4.9 matplotlib-3.10.6 mysql-connector-python-9.3.0 numpy-2.3.3 packaging-25.0 pandas-2.3.3 pillow-11.3.0 platformdirs-4.5.1 pyjokes-0.8.3 pyparsing-3.2.4 pypiwin32-223 python-dateutil-2.9.0.post0 pyttsx3-2.99 pytz-2025.2 pywin32-311 six-1.17.0 tzdata-2025.2 virtualenv-20.36.1

[notice] A new release of pip is available: 25.3 -> 26.0.1
[notice] To update, run: python.exe -m pip install --upgrade pip
(Mandeepenv) PS D:\College Coding\PYTHON\PYTHON LEARNINGS\chapter13\practice set> python.exe -m pip install --upgrade pip
Requirement already satisfied: pip in d:\college coding\python\python learnings\chapter13\practice set\mandeepenv\lib\site-packages (25.3)
Collecting pip
  Using cached pip-26.0.1-py3-none-any.whl.metadata (4.7 kB)
Using cached pip-26.0.1-py3-none-any.whl (1.8 MB)
Installing collected packages: pip
  Attempting uninstall: pip
    Found existing installation: pip 25.3
    Uninstalling pip-25.3:
      Successfully uninstalled pip-25.3
Successfully installed pip-26.0.1
(Mandeepenv) PS D:\College Coding\PYTHON\PYTHON LEARNINGS\chapter13\practice set> pip install -r requirements.txt
Requirement already satisfied: blinker==1.9.0 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 1)) (1.9.0)
Requirement already satisfied: click==8.3.0 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 2)) (8.3.0)
Requirement already satisfied: colorama==0.4.6 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 3)) (0.4.6)
Requirement already satisfied: comtypes==1.4.12 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 4)) (1.4.12)
Requirement already satisfied: contourpy==1.3.3 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 5)) (1.3.3)
Requirement already satisfied: cycler==0.12.1 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 6)) (0.12.1)
Requirement already satisfied: distlib==0.4.0 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 7)) (0.4.0)
Requirement already satisfied: filelock==3.20.3 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 8)) (3.20.3)
Requirement already satisfied: Flask==3.1.2 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 9)) (3.1.2)
Requirement already satisfied: fonttools==4.59.2 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 10)) (4.59.2)
Requirement already satisfied: itsdangerous==2.2.0 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 11)) (2.2.0)
Requirement already satisfied: Jinja2==3.1.6 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 12)) (3.1.6)
Requirement already satisfied: kiwisolver==1.4.9 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 13)) (1.4.9)
Requirement already satisfied: MarkupSafe==3.0.3 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 14)) (3.0.3)
Requirement already satisfied: matplotlib==3.10.6 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 15)) (3.10.6)
Requirement already satisfied: mysql-connector-python==9.3.0 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 16)) (9.3.0)
Requirement already satisfied: numpy==2.3.3 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 17)) (2.3.3)
Requirement already satisfied: packaging==25.0 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 18)) (25.0)
Requirement already satisfied: pandas==2.3.3 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 19)) (2.3.3)
Requirement already satisfied: pillow==11.3.0 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 20)) (11.3.0)
Requirement already satisfied: platformdirs==4.5.1 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 21)) (4.5.1)
Requirement already satisfied: pyjokes==0.8.3 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 22)) (0.8.3)
Requirement already satisfied: pyparsing==3.2.4 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 23)) (3.2.4)
Requirement already satisfied: pypiwin32==223 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 24)) (223)
Requirement already satisfied: python-dateutil==2.9.0.post0 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 25)) (2.9.0.post0)
Requirement already satisfied: pyttsx3==2.99 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 26)) (2.99)
Requirement already satisfied: pytz==2025.2 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 27)) (2025.2)
Requirement already satisfied: pywin32==311 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 28)) (311)
Requirement already satisfied: six==1.17.0 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 29)) (1.17.0)
Requirement already satisfied: tzdata==2025.2 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 30)) (2025.2)
Requirement already satisfied: virtualenv==20.36.1 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 31)) (20.36.1)
Requirement already satisfied: Werkzeug==3.1.3 in .\Mandeepenv\Lib\site-packages (from -r requirements.txt (line 32)) (3.1.3)
(Mandeepenv) PS D:\College Coding\PYTHON\PYTHON LEARNINGS\chapter13\practice set>"""