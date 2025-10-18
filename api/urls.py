from django.urls import path

from .views import (AskInfo, ChatbotView, ContactViewSet, CustomerDataView,
                    LeadCreateView)

urlpatterns = [
    path('ask/', ChatbotView.as_view(), name='ask'),
    path('askinfo/', AskInfo.as_view(), name='ask_info'),
    path('add-context-data/', CustomerDataView.as_view(), name='add_data'),
    path('delete-context-data/', CustomerDataView.as_view(), name='delete-data'),
    path('update-contacts/', ContactViewSet.as_view(), name='contact-list-create'),
    path('delete-contact/', ContactViewSet.as_view(), name='contact-list-delete'),
    path('add-lead/', LeadCreateView.as_view(), name='add-lead'),
]
