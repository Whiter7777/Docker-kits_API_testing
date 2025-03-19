### Supported Python Versions
* Python 3.12

### Quick start:
* Run the command to create the project virtual environment: python -m venv .venv
* Initiate a virtual environment: .venv\Scripts\activate.bat
* Install packages from requirements.txt: pip install -r requirements.txt
* Running tests from the command line in a module: pytest test_docker_kits.py
* Running tests from the command line in a directory: pytest tests/
* Running tests from the terminal: pytest -sv

In the file integration_template\utilities\config.ini enter data in string format:
* login, password - login and password for authorization on docker test bench (http://localhost:8080/web)