from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from django.template.defaultfilters import date as date_filter
from .models import Mensaje


class PruebasMensaje(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.mensaje = Mensaje.objects.create(
            texto="Esta es una prueba.",
            autor="Erick",
        )

    def test_contenido_modelo(self):
        self.assertEqual(self.mensaje.texto, "Esta es una prueba.")
        self.assertEqual(self.mensaje.autor, "Erick")

    def test_str_modelo(self):
        self.assertEqual(str(self.mensaje), "Esta es una prueba.")

    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get("/")
        self.assertEqual(respuesta.status_code, 200)

    def test_url_disponible_por_nombre(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertEqual(respuesta.status_code, 200)

    def test_plantilla_correcta(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertTemplateUsed(respuesta, "inicio.html")

    def test_pagina_inicio_muestra_mensaje(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertContains(respuesta, "Esta es una prueba.")
        self.assertContains(respuesta, "Erick")
        fecha_local = timezone.localtime(self.mensaje.fecha)
        fecha_formateada = date_filter(fecha_local, "j \\d\\e F, H:i")
        self.assertContains(respuesta, fecha_formateada)

    def test_contador_mensajes_con_elementos(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertContains(respuesta, "Total de mensajes: <strong>1</strong>")


class PruebasTableroVacio(TestCase):
    def test_tablero_vacio_muestra_mensaje_por_defecto(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, "inicio.html")
        self.assertContains(respuesta, "Todavía no hay mensajes.")
        self.assertContains(respuesta, "Total de mensajes: <strong>0</strong>")
