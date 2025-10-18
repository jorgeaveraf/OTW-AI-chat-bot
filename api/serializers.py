from rest_framework import serializers

from api.tools.main_tools import clean_text

from .models import ChatsHistory, Contact, CustomerContext, Lead


def get_contact_id_by_emails(emails):
    for email in emails:
        contact = Contact.objects.filter(email=email) | Contact.objects.filter(secondary_email=email)
        if contact.exists():
            return contact.first().contact_id

        lead = Lead.objects.filter(email=email) | Lead.objects.filter(secondary_email=email)
        if lead.exists():
            return lead.first().lead_id

    return None


class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatsHistory
        fields = ['chat_id', 'messages']


class QuestionSerializer(serializers.Serializer):
    chat_id = serializers.CharField(max_length=255)
    question = serializers.CharField(max_length=1024)
    customer_id = serializers.IntegerField(required=True)
    mobile = serializers.CharField(required=False)
    chanel_unique_name = serializers.CharField(required=True)


class AddDataSerializer(serializers.Serializer):
    class Meta:
        model = CustomerContext
        fields = '__all__'

    title = serializers.CharField(max_length=255, required=False)
    date = serializers.DateTimeField(required=False)
    client_email_1 = serializers.EmailField(required=False, allow_blank=True)
    client_email_2 = serializers.EmailField(required=False, allow_blank=True)
    client_email_3 = serializers.EmailField(required=False, allow_blank=True)
    transcript_url = serializers.CharField(required=False, allow_blank=True)
    audio_url = serializers.CharField(required=False, allow_blank=True)
    video_url = serializers.CharField(required=False, allow_blank=True)
    transcript = serializers.CharField(required=False, allow_blank=True)

    def create(self, validated_data):
        client_email_1 = self.validated_data.get('client_email_1', '').casefold()
        client_email_2 = self.validated_data.get('client_email_2', '').casefold()
        client_email_3 = self.validated_data.get('client_email_3', '').casefold()
        validated_data['client_id'] = get_contact_id_by_emails([client_email_1, client_email_2, client_email_3])
        validated_data['transcript'] = clean_text(validated_data.get('transcript', ''))
        return CustomerContext.objects.create(**validated_data)


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = [
            "contact_id", "contact_name", "email", "drive_folder_id", "secondary_email", "mobile",
            "related_accounts", "related_deal", "design_hourly_rate",
            "development_hourly_rate", "marketing", "client_satisfaction",
            "client_activity", "client_type"
        ]

    def create(self, validated_data):
        validated_data['email'] = validated_data.get('email', '').casefold()
        validated_data['secondary_email'] = validated_data.get('secondary_email', '').casefold()
        return Contact.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.contact_id = validated_data.get('contact_id', instance.contact_id)
        instance.contact_name = validated_data.get('contact_name', instance.contact_name)
        instance.email = validated_data.get('email', instance.email).casefold()
        instance.secondary_email = validated_data.get('secondary_email', instance.secondary_email).casefold()
        instance.mobile = validated_data.get('mobile', instance.mobile)
        instance.drive_folder_id = validated_data.get('drive_folder_id', instance.drive_folder_id)
        instance.related_accounts = validated_data.get('related_accounts', instance.related_accounts)
        instance.related_deal = validated_data.get('related_deal', instance.related_deal)
        instance.design_hourly_rate = validated_data.get('design_hourly_rate', instance.design_hourly_rate)
        instance.development_hourly_rate = validated_data.get('development_hourly_rate',
                                                              instance.development_hourly_rate)
        instance.marketing = validated_data.get('marketing', instance.marketing)
        instance.client_satisfaction = validated_data.get('client_satisfaction', instance.client_satisfaction)
        instance.client_activity = validated_data.get('client_activity', instance.client_activity)
        instance.client_type = validated_data.get('client_type', instance.client_type)
        instance.save()
        return instance


class LeadSerializer(serializers.ModelSerializer):
    lead_id = serializers.IntegerField(required=True)

    class Meta:
        model = Lead
        fields = '__all__'

    def create(self, validated_data):
        lead_id = validated_data.get('lead_id')
        try:
            lead = Lead.objects.get(lead_id=lead_id)
            lead.email = validated_data.get('email', lead.email)
            lead.secondary_email = validated_data.get('secondary_email', lead.secondary_email)

            lead.save()
            return lead
        except Lead.DoesNotExist:
            return super().create(validated_data)


class AskInfoSerializer(serializers.Serializer):
    customer_id = serializers.IntegerField()
