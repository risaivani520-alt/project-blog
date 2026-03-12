from django.shortcuts import render,redirect,get_object_or_404
from .models import User,Post,Profile
from django.contrib.auth.hashers import make_password,check_password
from django.contrib.auth import logout

def signup(request):
    if request.method=='POST':
        name=request.POST.get('uname')
        email=request.POST.get('email')
        password=request.POST.get('password')

        if User.objects.filter(name=name).exists():
            return render(request,'signup.html',{'error':'Already Registered go to login 👈'})
        User.objects.create(
            name=name,
            email=email,
            password=make_password(password)

        )
        return render(request,'signup.html',{'success':'SignUp successfully'})
    return render(request,'signup.html')

def login(request):
    if request.method=='POST':
        name=request.POST.get('uname')
        password=request.POST.get('password')
        try:
           user=User.objects.get(name=name)
           if check_password(password,user.password):
              request.session['userId']=user.id
              request.session['userName']=user.name
              return redirect('home')
           else:
               error='Invalid !! Recheck'
               return render(request,'login.html',{'error':error})
        except User.DoesNotExist:
            error='User not found'
            return render(request,'login.html',{'error':error})
                
    return render(request,'login.html')

def home(request):
    posts=Post.objects.all()
    if not request.session.get('userId'):
        return redirect('login')
    user_id=request.session.get('userId')
    user=User.objects.get(id=user_id)

    profile=Profile.objects.filter(user_profile=user).first()

    return render(request,'home.html',{'post':posts,'profile':profile})

def add(request):
    username=request.session.get('userName')
    if not username:
        return redirect('login')
    user_id=request.session.get('userId')
    user=User.objects.get(id=user_id)

    profile=Profile.objects.filter(user_profile=user).first()

    
    
    if request.method=='POST':
        title=request.POST.get('title')
        content=request.POST.get('content')

        try:
            user=User.objects.get(name=username)
            Post.objects.create(
                title=title,
                content=content,
                author=user,
               
                
            )
            
            return redirect('home')
        
        except User.DoesNotExist:    
            return redirect('login')
    return render(request,'addpost.html',{'profile':profile})


def mypost(request):

    user_id=request.session.get('userId')
    user=User.objects.get(id=user_id)

    profile=Profile.objects.filter(user_profile=user).first()

    username=request.session.get('userName')

    user=User.objects.get(name=username)
    mypost=Post.objects.filter(author=user)
    return render(request,'mypost.html',{'mypost':mypost,'profile':profile})

def logoutuser(request):
    logout(request)
    return redirect('login')


def profile(request):
    if not request.session.get('userId'):
        return redirect('login')

    user_id=request.session.get('userId')
    user=User.objects.get(id=user_id)

    profile=Profile.objects.filter(user_profile=user).first()
    if request.method=='POST':
            name=request.POST.get('name')
            bio=request.POST.get('bio')
            image=request.FILES.get('img')
             
            if profile:
                profile.name=name
                profile.bio=bio
                if image:
                    profile.image=image
                profile.save()

            else:
                profile= Profile.objects.create(
                    user_profile=user,
                    name=name,
                    bio=bio,
                    image=image
                   
            )
            
            return render(request,'profile.html',{'success':'Profile is updated 👍'})
    return render(request,'profile.html',{'profile':profile})

def delete(request,id):
    remove=get_object_or_404(Post,id=id)
    remove.delete()
    return redirect('mypost')



    # Create your views here.
