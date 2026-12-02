# 2P_SQLAIchemy

# Criar um ambiente virtual
Codespace -> python -m venv nome_ambiente_virtual
VS CODE -> py -m venv nome_ambiente_virtual

# Ativar um ambiente virtual
Codespace -> . nome_ambiente_virtual/bin/activate
VS CODE -> nome_ambiente_virtual/Scripts/activate

# Instalador de módulo no Python -> pip
pip install sqlalchemy alembic

## Atualizar
--upgrade

# SQL ALCHEMY -> ORM
# ALEMBIC -> Migrar os dados para a base de dados


# Criar ficheiro com listagem dos módulos do projeto
pip freeze > requirements.txt

# Instalar os módulos a partir dos requirements.txt
pip install -r requirements.txt

## Ativar chaves estrangeiras no sqlite
@event.listens_for(db,"connect")
def enable_foreign_keys(dbapi_connection,connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")
    cursor.close()

# Iniciar o alembic
alembic init alembic
    # Cria a pasta alembic
    # Cria o ficheiro alembic.ini

# Criar o alembic.ini vom a base de dados que vai ficar associada
# Configurar env.py
 #Por baixo das instrucoes
    import sys,os
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))

# Criar o ficheiro de configuracao
alembic revision --autogenerate -m "Create tables"

# Migarar para base de dados
alembic upgrade head

