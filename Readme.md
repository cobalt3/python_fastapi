Python

1. Create a virtual environment
> python -m venv xxx    # where xxx is the name of the folder for virtual env

2. Fastapi and Uvicorn (web proxy) library for Python
> pip list              # to check for the libraries in the virtual env
> pip install fastapi uvicorn

3. start uvicorn server
> source myenv/bin/activate
> deactivate                # to deactivate
> uvicorn main:app --reload # run the code in the virtual env

4. Pydantic framework to help with the data validation 