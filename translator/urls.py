from django.urls import path

from . import views

urlpatterns = [
    path('client_document/', views.TranslateClientDocumentView.as_view(), name='client_document'),
    path('internal_document/', views.TranslateInternalDocumentView.as_view(), name='internal_document'),
    path('crm_document/', views.TranslateCrmDocumentView.as_view(), name='crm_document'),
    path('telephony_document/', views.TranslateTelephonyDocumentView.as_view(), name='telephony_document'),
    path('inventory_document/', views.TranslateInventoryDocumentView.as_view(), name='inventory_document'),
    path('books_payment_document/', views.TranslateBooksPaymentDocumentView.as_view(), name='books_payment_document'),
    path('projects_document/', views.TranslateProjectsDocumentView.as_view(), name='projects_document'),
    path('vault_document/', views.TranslateVaultDocumentView.as_view(), name='vault_document'),
    path('desk_document/', views.TranslateDeskDocumentView.as_view(), name='desk_document'),
    path('cliq_document/', views.TranslateCliqDocumentView.as_view(), name='cliq_document'),
    path('people_hr_document/', views.TranslatePeopleHrDocumentView.as_view(), name='people_hr_document'),
    path('flow_document/', views.TranslateFlowDocumentView.as_view(), name='flow_document'),
    path('sales_process_document/', views.TranslateSalesProcessDocumentView.as_view(), name='sales_process_document'),
    path('crm_dashboard_document/', views.TranslateCrmDashboardDocumentView.as_view(), name='crm_dashboard_document'),
    path('zoho_users_document/', views.TranslateZohoUsersDocumentView.as_view(), name='zoho_users_document'),
    path('marketing_document/', views.TranslateMarketingDocumentView.as_view(), name='marketing_document'),
    path('bookings_document/', views.TranslateBookingsDocumentView.as_view(), name='bookings_document'),
]
