from django.db import models
from django.conf import settings

class VitalRecord(models.Model):
    patient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='vitals')
    heart_rate = models.PositiveIntegerField()
    bp_systolic = models.PositiveIntegerField()
    bp_diastolic = models.PositiveIntegerField()
    temperature = models.FloatField()
    spo2 = models.PositiveIntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def get_status(self):
        if self.spo2 < 90: return 'Critical'
        if self.temperature > 38: return 'Fever'
        if self.bp_systolic > 140: return 'High BP'
        return 'Normal'

    def get_color(self):
        status = self.get_status()
        if status == 'Critical': return 'danger'
        if status == 'Normal': return 'success'
        return 'warning'