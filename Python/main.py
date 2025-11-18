from modelo import Departamento, Empleado
from dbtest import engine, ModeloBase, session

def guardar_datos():
    contabilidad = Departamento("Contabilidad")
    session.add(contabilidad)

    tecnologia = Departamento("Tecnologia")
    session.add(tecnologia)

    session commit()

    emilio = Empleado("Emilio","Tafur","123",contabilidad.id)
    session.add(emilio)
    javier = Empleado("Javier","Quinones","1234",tecnologia.id)
    session.add(javier)

    session.commit()


def hacer_consulatar():
    departamento_1 = session.get(Departamento, 1)
    print(departamento_1)

    cantidad_departamentos = session.query(Departamento).count()
    print(cantidad_departamentos)

    empleado_contabilidad = sessino.query(empleado).filter_by(id_departamento = departamento_1.id).all()
    print(empleados_contabilidad)

    for empleado in empleados_contabilidad:
        prin(empleado)


if __name__ == "__main__":
    ModeloBase.metadata.create_all(engine)
    guardar_datos()