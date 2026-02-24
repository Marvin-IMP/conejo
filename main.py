from entidades.publicacion import Publicacion
from datetime import datetime
from entidades.usuario import Usuario
from entidades.comentario import Comentario

user = Usuario("Brayan",
               "brayancito777",
               "brayan@gmail.com")


user2 = Usuario("Gael Rdz", "gael001", "gael@correo.com")
user3 = Usuario("Silman", "silllll", "silll@gnail.com")

comentario1 = Comentario("Qué bueno jaja",
                         2,
                         30,
                         user2,
                         datetime.now())
comentario2 = Comentario("¿Por qué no me invitaste?",
                         100,
                         200,
                         user3,
                         datetime.now(),)

Comentarios = [comentario1, comentario2]

publi1 = Publicacion("Aqui en la playa", 
                     "Estoy en la playa del Carmen tomando el sol xd",
                     datetime.now(),
                     user,Comentarios)

print("hola")