from django.contrib import admin
from .models import User, Resource
from .models import Bookmark
from .models import Rating
from .models import Comment

admin.site.register(Rating)
admin.site.register(Comment)
admin.site.register(Bookmark)
admin.site.register(User)
admin.site.register(Resource)