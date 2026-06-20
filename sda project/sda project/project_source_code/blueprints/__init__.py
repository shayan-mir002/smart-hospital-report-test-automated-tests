from . import lab_assistant
from . import admin
from . import doctor
from . import patient
from . import core

lab_bp = lab_assistant.blueprint
admin_bp = admin.blueprint
doctor_bp = doctor.blueprint
patient_bp = patient.blueprint
core_bp = core.blueprint
