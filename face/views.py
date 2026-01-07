from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User, auth
import joblib
import numpy as np
from keras.models import load_model
from face.models import *
from django.urls import reverse
from . import forms
from .models import Photo
import cv2
from urllib.request import urlopen


# Create your views here.

def home(request):
    form = forms.PhotoForm()
    if request.method == 'POST':
        form = forms.PhotoForm(request.POST, request.FILES)
        #if form.is_valid():
        #    photo = form.save(commit=False)
        #    # set the uploader to the user before saving the model
        #    photo.uploader = request.user
            # now we can save
        #    photo.save()
        image = request.FILES.get('image')
        photo = Photo.objects.create(face = image, uploader = request.user)
        # Tout d'abord, on charge le modèle de détection de visages pré-entraîné, qui se trouve dans le fichier 'haarcascade_frontalface_default.xml'.
        face_detection_model = cv2.CascadeClassifier('/home/nahomie/Bureau/Nahomie Fs/Master 1/S2/INF4248/Projet/App/face/haarcascade_frontalface_default.xml')
        image = cv2.imdecode(np.fromstring(photo.face.read(), np.uint8), cv2.IMREAD_COLOR)
    
        # on convertit l'image en niveaux de gris car cest plus facile a traiter pour la detection de visage
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
        # Ensuite on détect les visages dans l'image
        faces = face_detection_model.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

        results = []
        for (x, y, w, h) in faces:
            face_dict = {
                'x': int(x),
                'y': int(y),
                'width': int(w),
                'height': int(h)
            }
            results.append(face_dict)
    
        # ca retourne true s'il y a des visages, false sinon
        d = len(faces) > 0
        if d:
            for face_dict in results:
                face = FaceDetection(
                photo=photo,
                x=face_dict['x'],
                y=face_dict['y'],
                width=face_dict['width'],
                height=face_dict['height']
                )               
            face.save()
            photo.save()
            return render(request, 'face/resultat.html')
        else:
            message = 'Cette image ne contient pas de visage'
            return render(request, 'face/acceuil.html', {'message': message, 'form': form})
    return render(request,'face/acceuil.html',  context={'form': form})


    
    



def register(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password==confirm_password:
            if User.objects.filter(username=username).exists():
                messages.info(request, 'Username is already taken')
                return redirect(register)
            elif User.objects.filter(email=email).exists():
                messages.info(request, 'Email is already taken')
                return redirect(register)
            else:
                user = User.objects.create_user(username=username, password=password, 
                                        email=email, first_name=first_name, last_name=last_name)
                user.save()
                return redirect('login_user')


        else:
            messages.info(request, 'Both passwords are not matching')
            return redirect(register)
            

    else:
        return render(request, 'face/registration.html')


def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username=username, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('home')
        else:
            messages.info(request, 'Invalid Username or Password')
            return redirect('login_user')



    else:
        return render(request, 'face/login.html')


def logout_user(request):
    auth.logout(request)
    return redirect('home')


