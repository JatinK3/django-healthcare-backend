from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import PatientDoctorMapping
from .serializers import MappingSerializer


class MappingViewSet(viewsets.ModelViewSet):
    queryset = PatientDoctorMapping.objects.all().order_by('-assigned_at')
    serializer_class = MappingSerializer
    permission_classes = [IsAuthenticated]

    # Disable PUT/PATCH on mappings — assign or delete only
    http_method_names = ['get', 'post', 'delete', 'head', 'options']

    def retrieve(self, request, *args, **kwargs):
        """GET /api/mappings/<patient_id>/ — all doctors for a patient"""
        patient_id = kwargs.get('pk')
        mappings = PatientDoctorMapping.objects.filter(patient_id=patient_id).order_by('-assigned_at')
        if not mappings.exists():
            return Response(
                {"message": "No doctors assigned to this patient."},
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = self.get_serializer(mappings, many=True)
        return Response(serializer.data)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({"message": "Mapping removed successfully."}, status=status.HTTP_200_OK)
