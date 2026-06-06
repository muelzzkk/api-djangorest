from rest_framework import serializers

from .models import Consulta, Paciente, Prescricao


class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = [
            'id',
            'created_at',
            'updated_at',
            'version',
            'deleted_at',
            'nome',
            'cpf',
            'data_nascimento',
            'telefone',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'version', 'deleted_at']

    def update(self, instance, validated_data):
        # versionamento simples: exige versão atual
        request_version = self.context['request'].query_params.get('version')
        if request_version is not None:
            request_version = int(request_version)
            if instance.version != request_version:
                raise serializers.ValidationError(
                    {'version': f'Conflito de versão. Atual={instance.version}, Enviada={request_version}'}
                )
        return super().update(instance, validated_data)


class ConsultaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consulta
        fields = [
            'id',
            'created_at',
            'updated_at',
            'version',
            'deleted_at',
            'paciente',
            'data_consulta',
            'motivo',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'version', 'deleted_at']

    def update(self, instance, validated_data):
        request_version = self.context['request'].query_params.get('version')
        if request_version is not None:
            request_version = int(request_version)
            if instance.version != request_version:
                raise serializers.ValidationError(
                    {'version': f'Conflito de versão. Atual={instance.version}, Enviada={request_version}'}
                )
        return super().update(instance, validated_data)


class PrescricaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prescricao
        fields = [
            'id',
            'created_at',
            'updated_at',
            'version',
            'deleted_at',
            'consulta',
            'medicamento',
            'dosagem',
            'orientacoes',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'version', 'deleted_at']

    def update(self, instance, validated_data):
        request_version = self.context['request'].query_params.get('version')
        if request_version is not None:
            request_version = int(request_version)
            if instance.version != request_version:
                raise serializers.ValidationError(
                    {'version': f'Conflito de versão. Atual={instance.version}, Enviada={request_version}'}
                )
        return super().update(instance, validated_data)

