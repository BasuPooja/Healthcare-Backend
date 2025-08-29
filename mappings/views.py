from rest_framework import generics, permissions
from rest_framework.exceptions import PermissionDenied
from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer
from patients.models import Patient

class PatientDoctorMappingListCreateView(generics.ListCreateAPIView):
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return PatientDoctorMapping.objects.all()
    
    def perform_create(self, serializer):
        serializer.save(assigned_by=self.request.user)

class PatientDoctorMappingDetailView(generics.RetrieveDestroyAPIView):
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = PatientDoctorMapping.objects.all()

class PatientDoctorsListView(generics.ListAPIView):
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        patient_id = self.kwargs['patient_id']
        
        # Check if the patient belongs to the current user
        try:
            patient = Patient.objects.get(id=patient_id)
            if patient.created_by != self.request.user:
                raise PermissionDenied("You do not have permission to access this patient's doctors.")
        except Patient.DoesNotExist:
            raise PermissionDenied("Patient not found.")
        
        return PatientDoctorMapping.objects.filter(patient_id=patient_id)