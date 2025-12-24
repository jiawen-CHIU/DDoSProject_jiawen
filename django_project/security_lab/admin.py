from django.contrib import admin
from .models import IDSLog

@admin.register(IDSLog)
class IDSLogAdmin(admin.ModelAdmin):
    list_display = ('created_at', 'pps', 'rps', 'pkt_size', 'result')
    list_filter = ('result',)
    ordering = ('-created_at',)
