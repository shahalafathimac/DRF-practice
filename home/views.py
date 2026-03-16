from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Human
from .serializer import HumanSerializer
from rest_framework.views import APIView


class ClassHuman(APIView):
    def get(self, request):
        objhuman = Human.objects.filter(team__isnull=False)
        serializer = HumanSerializer(objhuman, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        return Response({"this is a post method from APIView"})


@api_view(['GET','POST','PUT'])
def index(request):

    if request.method == 'GET':
        person = {
            "name": "shahala",
            "age": 22,
            "job": "IT Field"
        }
        return Response(person)

    elif request.method == 'POST':
        return Response({"message": "its a post method"})

    elif request.method == 'PUT':
        return Response({"message": "its a put method"})


@api_view(['GET','POST','PUT','PATCH','DELETE'])
def human(request):

    # GET
    if request.method == 'GET':
        objhuman = Human.objects.filter(team__isnull=False)
        serializer = HumanSerializer(objhuman, many=True)
        return Response(serializer.data)

    # POST
    elif request.method == 'POST':
        serializer = HumanSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    # PUT
    elif request.method == 'PUT':
        data = request.data
        obj = Human.objects.get(id=data['id'])

        serializer = HumanSerializer(obj, data=data, partial=False)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    # PATCH
    elif request.method == 'PATCH':
        data = request.data
        obj = Human.objects.get(id=data['id'])

        serializer = HumanSerializer(obj, data=data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    else:
        data = request.data
        obj = Human.objects.get(id=data['id'])
        obj.delete()

        return Response({"message": "Deleted Successfully"})
    