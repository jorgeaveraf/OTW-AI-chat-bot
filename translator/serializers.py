from rest_framework import serializers


class TranslateSerializer(serializers.Serializer):
    document = serializers.CharField()
    system_prompt = serializers.CharField()
    pb_id = serializers.CharField()


class CrmTranslateSerializer(serializers.Serializer):
    document = serializers.CharField()
    system_prompt = serializers.CharField()
    contact_id = serializers.CharField()
