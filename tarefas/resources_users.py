from sqlalchemy.orm import sessionmaker
from tarefas.models import User, db


def register_user(u: User):
    Session = sessionmaker() # Variavel que permite criar uma conexão


    # Context Manager
    with Session(bind=db) as session:
        user_found = session.query(User).filter(User.username==u.sername).first()
        # SELECT * FROM users WHERE username = u.username LIMIT 1
        if user_found:
            raise ValueError("Already exists an user with this username")
        else:
            try:
                session.add(u) #Adiciona o usuário na sessão
                session.commit() #Salva as alterações no bando de dados 
                print("User created with sucess")
            except Exception as e:
                session.rollback() # Desfaz as alterações caso ocorra algum erro
                print (f"Error:{e}")


nu = User("admin","Administrador",True,True)
register_user(nu)