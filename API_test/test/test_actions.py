import pytest
from API_test.metodos_http import (
    obtener_publicaciones,
    crear_publicacion,
    eliminar_publicacion,
    obtener_endpoint_inexistente,
    update_publicacion,
)
from API_test.validaciones import validacion
from utils.helpers import logger


def test_obtener_publicaciones():
    logger.info("Iniciando la peticion GET")
    respuesta = obtener_publicaciones()

    #validar http
    # assert respuesta.status_code == 200
    validacion(respuesta,200)

    # validar estructura

    datos = respuesta.json()
    # print(type(datos))
    assert isinstance(datos,dict)

    assert "id" in datos
    logger.info("Validando que el id sea 1")
    assert "title" in datos
    logger.info("Validando que el title exista")
    assert "body" in datos
    logger.info("Validando que el body exista")


    assert datos["id"] == 1
    logger.info("Finalizando la peticion GET")

def test_update_publicacion():
    logger.info("Iniciando la peticion PUT")
    respuesta = update_publicacion()
    logger.info("se actualizó la publicacion")
    assert respuesta.status_code == 200
    logger.info("Valido que el status code sea 200")
    datos = respuesta.json()
    assert datos["title"] == "Título actualizado"
    logger.info("Valido que el title sea 'Título actualizado'")
    assert datos["body"] == "Contenido actualizado"
    logger.info("Valido que el body sea 'Contenido actualizado'")
    


def test_crear_publicacion():
    logger.info("Iniciando la peticion POST")
    respuesta =  crear_publicacion()
    logger.info("se creó la publicacion")

    validacion(respuesta,201)
    logger.info("Valido que el status code sea 201")
    datos = respuesta.json()
    logger.info("Validando la estructura de los datos")

    assert datos["title"] == "Mi primera vez creando una publicacion"
    logger.info("Valido que el title sea 'Mi primera vez creando una publicacion'")
    assert datos["body"] == "estoy aprendiendo APIS CON PYTHON Y REQUESTS"
    logger.info("Valido que el body sea 'estoy aprendiendo APIS CON PYTHON Y REQUESTS'")
    assert datos["userId"] == 1
    logger.info("Valido que el userId sea 1")


def test_eliminar_publicacion():
    logger.info("Iniciando la peticion DELETE")
    respuesta = eliminar_publicacion()
    logger.info("se eliminó la publicacion")

    validacion(respuesta, 200)
    logger.info("Valido que el status code sea 200")
    datos = respuesta.json()

    assert isinstance(datos,dict)
    logger.info("Validando que los datos sean un diccionario")


def test_obtener_endpoint_inexistente():
    respuesta = obtener_endpoint_inexistente()

    validacion(respuesta,404)