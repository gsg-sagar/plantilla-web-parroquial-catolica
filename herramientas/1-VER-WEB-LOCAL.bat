@echo off
cd /d "%~dp0.."
title Web local - Plantilla parroquial (puerto 8051)
where py >nul 2>nul && (py -3 herramientas\servidor_local.py 8051 & goto fin)
where python >nul 2>nul && (python herramientas\servidor_local.py 8051 & goto fin)
echo No se ha encontrado Python. Instalelo desde python.org y vuelva a intentarlo.
:fin
pause
