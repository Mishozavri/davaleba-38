from rest_framework import generics, mixins, viewsets
from .models import Student, Professor, Skill, RecommendationRequest, RecommendationLetter
from .serializers import (
    StudentSerializer, ProfessorSerializer, SkillSerializer, 
    RecommendationRequestSerializer, RecommendationLetterSerializer
)

# 4.1 StudentListCreateAPIView (GenericAPIView + Mixins)
class StudentListCreateAPIView(mixins.ListModelMixin, 
                               mixins.CreateModelMixin, 
                               generics.GenericAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

# 4.2 RecommendationRequestDetailAPIView (GenericAPIView + Mixins)
class RecommendationRequestDetailAPIView(mixins.RetrieveModelMixin,
                                         mixins.UpdateModelMixin,
                                         mixins.DestroyModelMixin,
                                         generics.GenericAPIView):
    queryset = RecommendationRequest.objects.all()
    serializer_class = RecommendationRequestSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)

# 4.3 SkillViewSet (Custom ViewSet with Mixins)
class SkillViewSet(mixins.ListModelMixin,
                   mixins.CreateModelMixin,
                   mixins.DestroyModelMixin,
                   viewsets.GenericViewSet):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer

# 4.4 RecommendationLetterViewSet (Full CRUD with ModelViewSet)
class RecommendationLetterViewSet(viewsets.ModelViewSet):
    queryset = RecommendationLetter.objects.all()
    serializer_class = RecommendationLetterSerializer