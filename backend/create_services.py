import os
import django
import sys

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'healthcare_system.settings')
django.setup()

from appointments.models import Service

def create_initial_services():
    services = [
        {
            'name': 'Consulta Veterinaria General',
            'description': 'Revisión física completa, toma de signos vitales, peso y diagnóstico preventivo para tu mascota',
            'duration': 30,
            'price': 450.00
        },
        {
            'name': 'Vacunación y Refuerzos',
            'description': 'Aplicación de vacunas esenciales (Múltiple, Rabia, Bordetella, Triple Felina) con cartilla digital',
            'duration': 20,
            'price': 550.00
        },
        {
            'name': 'Desparasitación Interna y Externa',
            'description': 'Control integral contra parásitos intestinales, pulgas, garrapatas y ácaros',
            'duration': 20,
            'price': 350.00
        },
        {
            'name': 'Estética Canina y Felina (Baño y Corte)',
            'description': 'Baño medicado o cosmético, corte de pelo según raza, limpieza de oídos y corte de uñas',
            'duration': 60,
            'price': 500.00
        },
        {
            'name': 'Profilaxis Dental Veterinaria',
            'description': 'Limpieza dental ultrasónica para eliminación de sarro y prevención de enfermedad periodontal',
            'duration': 50,
            'price': 1200.00
        },
        {
            'name': 'Dermatología y Alergias',
            'description': 'Diagnóstico y tratamiento de problemas de piel, caída de pelo, hongos y alergias alimentarias',
            'duration': 40,
            'price': 650.00
        },
        {
            'name': 'Cardiología Veterinaria',
            'description': 'Evaluación cardiovascular, auscultación especializada y seguimiento geriátrico',
            'duration': 45,
            'price': 850.00
        },
        {
            'name': 'Ortopedia y Traumatología',
            'description': 'Valoración de cojeras, fracturas, displasia y rehabilitación física animal',
            'duration': 45,
            'price': 800.00
        },
        {
            'name': 'Oftalmología Veterinaria',
            'description': 'Diagnóstico y tratamiento de úlceras corneales, cataratas e infecciones oculares',
            'duration': 35,
            'price': 700.00
        },
        {
            'name': 'Cirugía y Esterilización',
            'description': 'Valoración prequirúrgica y procedimientos de esterilización segura con monitoreo',
            'duration': 90,
            'price': 1800.00
        }
    ]

    for service_data in services:
        service, created = Service.objects.get_or_create(
            name=service_data['name'],
            defaults=service_data
        )
        if created:
            print(f"Servicio veterinario creado: {service.name}")
        else:
            print(f"Servicio veterinario ya existe: {service.name}")

if __name__ == '__main__':
    print("Iniciando carga de servicios veterinarios...")
    create_initial_services()
    print("Carga completada.")
