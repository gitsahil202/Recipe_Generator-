from rest_framework import status, generics
from rest_framework.views import APIView
from rest_framework.response import Response
from .utils import ingredient, recipe
import json
from .serializers import RecipeSerializer
from .models import RecipeModel

# Create your views here.

class ChatView(APIView):
    def post(self,request):
        user_query=request.data.get('query',None)

        if not user_query:
            return Response({'error':'Invalid query'},status=400)
        
        answer=ingredient(user_query)
        recipe1=recipe(answer)
        final=json.loads(recipe1)
        serializer=RecipeSerializer(data=final)
        if serializer.is_valid():
            serializer.save()
        else:
            print(serializer.errors)
        return Response(recipe1)
    
class RecipeView(generics.ListAPIView):
    queryset=RecipeModel.objects.all()
    serializer_class=RecipeSerializer

class SingleView(generics.RetrieveAPIView):
    queryset=RecipeModel.objects.all()
    serializer_class=RecipeSerializer
    lookup_field='pk'


