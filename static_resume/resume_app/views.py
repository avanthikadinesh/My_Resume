from django.shortcuts import render

def resume_view(request):
    resume = {
        'name': 'Avanthika Dinesh',
        'email': 'avanthika@example.com',
        'gender': 'female',
        'age': 21,

        'education': [
            {
                'course': 'Diploma in Computer Engineering',
                'institution': 'Government Polytechnic College, Mananthavady',
                'year': '2022 - 2025'
            }
        ],

        'skills': [
            'Python',
            'Django',
            'HTML',
            'CSS',
            'Bootstrap'
        ],

        'projects': [
            {
                'title': 'Online Travel Planning and Booking System',
                'description': 'A web-based system for planning and booking travel services.'
            }
        ],

        'hobbies': [
            'Reading',
            'Drawing'
        ],

        'languages': [
            'English',
            'Malayalam',
            'Hindi'
        ]
    }

    return render(request, 'resume.html', {'resume': resume})
