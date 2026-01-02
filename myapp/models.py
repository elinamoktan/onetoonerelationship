from django.db import models
from django.contrib.auth.models import User


# Profile Model - demonstrates different on_delete options
class Profile(models.Model):
    # CASCADE: When User is deleted, Profile is also deleted
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # PROTECT: Prevents User deletion if Profile exists
    # user = models.OneToOneField(User, on_delete=models.PROTECT)
    
    # CASCADE with limit_choices: Restricts to staff users only
    # user = models.OneToOneField(User, on_delete=models.CASCADE,
    #                            limit_choices_to={'is_staff': True})
    
    # DO_NOTHING: Does nothing when User is deleted (can cause database issues)
    # user = models.OneToOneField(User, on_delete=models.DO_NOTHING)
    
    name = models.CharField(max_length=255)
    city = models.CharField(max_length=255)

    def __str__(self):
        return f"Profile: {self.name}"
  

# Page Model - represents a page created by a user
class Page(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    page_name = models.CharField(max_length=255)

    def __str__(self):
        return f"Page: {self.page_name}"


# Like Model - represents likes on a page
class Like(models.Model):
    # CASCADE: When Page is deleted, all its Likes are deleted
    # page = models.OneToOneField(Page, on_delete=models.CASCADE)
    
    # CASCADE with parent_link: Used for multi-table inheritance
    page = models.OneToOneField(Page, on_delete=models.CASCADE, 
    )
    
    likes = models.IntegerField()

    def __str__(self):
        return f"Likes for {self.page.page_name}: {self.likes}"