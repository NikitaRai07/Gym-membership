from django.shortcuts import render
from .models import GymMembership

def membership(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        trainer = request.POST.get('trainer')

        GymMembership.objects.create(
            name=name,
            email=email,
            phone=phone,
            trainer=trainer
        )

        return render(request, 'membership.html', {
            'success': 'Registration Successful!'
        })

    return render(request, 'membership.html')