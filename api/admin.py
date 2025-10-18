from django.contrib import admin

from .models import ChatsHistory, Contact, CustomerContext, Lead, ModelSettings


@admin.register(ChatsHistory)
class ChatsHistoryAdmin(admin.ModelAdmin):
    pass


@admin.register(CustomerContext)
class CustomerContextAdmin(admin.ModelAdmin):
    search_fields = ['client_id', 'title', 'client_email_1', 'client_email_2', 'client_email_3', 'transcript']
    readonly_fields = ['client_id', 'id', 'title', 'date', 'client_email_1', 'client_email_2', 'client_email_3',
                       'transcript_url', 'context_recap', 'context_chunks',
                       'audio_url', 'video_url', 'transcript']


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    search_fields = ['contact_id', 'contact_name', 'email', 'mobile', 'secondary_email']
    readonly_fields = ["contact_id", "contact_name", "email", "drive_folder_id", "related_accounts", "related_deal",
                       "design_hourly_rate", "development_hourly_rate", "marketing", "client_satisfaction",
                       "client_activity", "client_type", "secondary_email", "mobile"]


@admin.register(ModelSettings)
class ModelSettingsAdmin(admin.ModelAdmin):
    search_fields = ['model_name']


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    search_fields = ['name', 'email', 'mobile', 'lead_id', 'secondary_email']
    readonly_fields = ['name', 'mobile', 'email', 'lead_id', 'created_at', 'secondary_email']
