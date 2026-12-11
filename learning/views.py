from django.shortcuts import render, redirect
from django.shortcuts import render
from django.db.models import Avg
from .models import Bookmark, Comment, Rating

def save_resource(request, resource_id):

    resource = Resource.objects.get(
        id=resource_id
    )

    bookmark_exists = Bookmark.objects.filter(
        user_name=request.session.get('user_name'),
        resource=resource
    ).exists()

    if not bookmark_exists:

        Bookmark.objects.create(
            user_name=request.session.get('user_name'),
            resource=resource
        )

    return redirect('/resources/')
def saved_resources(request):

    bookmarks = Bookmark.objects.filter(
        user_name=request.session.get('user_name')
    )

    return render(
        request,
        'learning/saved_resources.html',
        {
            'bookmarks': bookmarks
        }
    )
    
def dashboard(request):

    if not request.session.get('user_id'):
        return redirect('/login/')

    name = request.session.get('user_name')
    role = request.session.get('role')
    saved_count = Bookmark.objects.filter(
    user_name=name
).count()

    uploaded_count = 0
    approved_count = 0
    pending_count = 0
    rejected_count = 0

    if role == "Teacher":

        uploaded_count = Resource.objects.filter(
            uploaded_by=name
        ).count()

        approved_count = Resource.objects.filter(
            uploaded_by=name,
            status='approved'
        ).count()

        pending_count = Resource.objects.filter(
            uploaded_by=name,
            status='pending'
        ).count()

        rejected_count = Resource.objects.filter(
            uploaded_by=name,
            status='rejected'
        ).count()

    context = {
        'name': name,
        'role': role,
        'uploaded_count': uploaded_count,
        'approved_count': approved_count,
        'pending_count': pending_count,
        'saved_count': saved_count,
        'rejected_count': rejected_count
    }

    return render(
        request,
        'learning/dashboard.html',
        context
    )

def home(request):
    return render(request, 'learning/home.html')
def login_page(request):

    if request.method == "POST":

        email = request.POST.get('email')
        password = request.POST.get('password')

        user = User.objects.filter(
            email=email,
            password=password
        ).first()

        if user:

            request.session['user_id'] = user.id
            request.session['user_name'] = user.full_name
            request.session['role'] = user.role

            return redirect('/dashboard/')

        return render(
            request,
            'learning/login.html',
            {'error': 'Invalid Email or Password'}
        )

    return render(request, 'learning/login.html')
def register_page(request):

    if request.method == "POST":

        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        role = request.POST.get('role')
        password = request.POST.get('password')

        if User.objects.filter(email=email).exists():
            return render(
                request,
                'learning/register.html',
                {'error': 'Email already registered'}
            )

        User.objects.create(
            full_name=full_name,
            email=email,
            role=role,
            password=password
        )

        return redirect('/login/')

    return render(request, 'learning/register.html')

def logout_page(request):

    request.session.flush()

    return redirect('/')

def upload_resource(request):

    if not request.session.get('user_id'):
        return redirect('/login/')
    if request.session.get('role') != 'Teacher':
        return redirect('/dashboard/')

    if request.method == "POST":

        title = request.POST.get('title')
        subject = request.POST.get('subject')
        category = request.POST.get('category')
        description = request.POST.get('description')
        resource_file = request.FILES.get('resource_file')

        Resource.objects.create(
    title=title,
    subject=subject,
    category=category,
    description=description,
    resource_file=resource_file,
    uploaded_by=request.session.get('user_name')
)

        return redirect('/dashboard/')

    return render(
        request,
        'learning/upload_resource.html'
    )
def my_resources(request):

    if not request.session.get('user_id'):
        return redirect('/login/')

    resources = Resource.objects.filter(
        uploaded_by=request.session.get('user_name')
    )

    return render(
        request,
        'learning/my_resources.html',
        {
            'resources': resources
        }
    )
def resources(request):

    search = request.GET.get('search')

    category = request.GET.get('category')

    resources = Resource.objects.filter(
        status='approved'
    )

    if search:
        resources = resources.filter(
            title__icontains=search
        )

    if category:
        resources = resources.filter(
            category=category
        )

    return render(
        request,
        'learning/resources.html',
        {
            'resources': resources
        }
    )
def admin_resources(request):

    resources = Resource.objects.all()

    return render(
        request,
        'learning/admin_resources.html',
        {
            'resources': resources
        }
    )
def approve_resource(request, resource_id):

    resource = Resource.objects.get(id=resource_id)

    resource.status = 'approved'

    resource.save()

    return redirect('/admin-resources/')
def reject_resource(request, resource_id):

    resource = Resource.objects.get(id=resource_id)

    resource.status = 'rejected'

    resource.save()

    return redirect('/admin-resources/')

def edit_resource(request, resource_id):

    resource = Resource.objects.get(id=resource_id)

    if request.method == "POST":

        resource.title = request.POST.get('title')

        resource.subject = request.POST.get('subject')

        resource.description = request.POST.get('description')

        resource.save()

        return redirect('/my-resources/')

    return render(
        request,
        'learning/edit_resource.html',
        {
            'resource': resource
        }
    )
def delete_resource(request, resource_id):

    resource = Resource.objects.get(id=resource_id)

    resource.delete()

    return redirect('/my-resources/')

def remove_bookmark(request, bookmark_id):

    bookmark = Bookmark.objects.get(
        id=bookmark_id
    )

    if bookmark.user_name != request.session.get('user_name'):
        return redirect('/saved-resources/')

    bookmark.delete()

    return redirect('/saved-resources/')
def profile(request):

    if not request.session.get('user_id'):
        return redirect('/login/')

    user = User.objects.get(
        id=request.session.get('user_id')
    )

    return render(
        request,
        'learning/profile.html',
        {
            'user': user
        }
    )
def rate_resource(request, resource_id, score):

    resource = Resource.objects.get(
        id=resource_id
    )

    existing_rating = Rating.objects.filter(
        user_name=request.session.get('user_name'),
        resource=resource
    ).first()

    if existing_rating:

        existing_rating.rating = score
        existing_rating.save()

    else:

        Rating.objects.create(
            user_name=request.session.get('user_name'),
            resource=resource,
            rating=score
        )

    return redirect(
        f'/resource/{resource_id}/'
    )
def top_rated_resources(request):

    resources = Resource.objects.filter(
        status='approved'
    )

    top_resources = []

    for resource in resources:

        average = Rating.objects.filter(
            resource=resource
        ).aggregate(
            Avg('rating')
        )['rating__avg']

        if average:

            top_resources.append({
                'resource': resource,
                'rating': round(average, 1)
            })

    top_resources.sort(
        key=lambda x: x['rating'],
        reverse=True
    )

    return render(
        request,
        'learning/top_rated_resources.html',
        {
            'top_resources': top_resources
        }
    )

def add_comment(request, resource_id):
    resource = Resource.objects.get(
        id=resource_id
    )
    if request.method == "POST":

        Comment.objects.create(
            user_name=request.session.get(
                'user_name'
            ),
            resource=resource,
            comment=request.POST.get(
                'comment'
            )
        )
        return redirect(
            f'/resource/{resource_id}/'
        )

def view_resource(request, resource_id):

    resource = Resource.objects.get(
        id=resource_id
    )

    resource.views += 1

    resource.save()

    return redirect(
        resource.resource_file.url
    )

def resource_detail(request, resource_id):

    resource = Resource.objects.get(
        id=resource_id
    )

    average_rating = Rating.objects.filter(
        resource=resource
    ).aggregate(
        Avg('rating')
    )['rating__avg']

    comments = Comment.objects.filter(
        resource=resource
    )

    return render(
        request,
        'learning/resource_detail.html',
        {
            'resource': resource,
            'average_rating': average_rating,
            'comments': comments
        }
    )

def most_viewed_resources(required):

    resources = Resource.objects.filter(
        status='approved'
    ).order_by('-views')[:10]
    return render(
        required,
        'learning/most_viewed_resources.html',
        {
            'resources': resources
        }
    )
from .models import User, Resource