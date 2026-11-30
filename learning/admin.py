from django.contrib import admin
from .models import User, Resource
from .models import Bookmark
from .models import Rating

admin.site.register(Rating)

admin.site.register(Bookmark)
admin.site.register(User)
admin.site.register(Resource)