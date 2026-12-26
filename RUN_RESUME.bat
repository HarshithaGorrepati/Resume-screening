@echo off
cd /d "%~dp0"
python -m pip install -r requirements.txt || goto end
python make_samples.py || goto end
python test_matcher.py || goto end
python -m streamlit run app.py
:end
pause
