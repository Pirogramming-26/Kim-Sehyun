from django.conf import settings
from django.db import models
from devtools.models import DevTool


class Idea(models.Model):
    title = models.CharField('아이디어명', max_length=100)
    image = models.ImageField('대표 사진', upload_to='ideas/')
    content = models.TextField('아이디어 설명')
    interest = models.IntegerField('관심도', default=0)
    devtool = models.ForeignKey(
        DevTool,
        on_delete=models.CASCADE,
        related_name='ideas',
        verbose_name='예상 개발툴',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class IdeaStar(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='idea_stars',
    )
    idea = models.ForeignKey(
        Idea,
        on_delete=models.CASCADE,
        related_name='stars',
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'idea'],
                name='unique_user_idea_star',
            )
        ]

    def __str__(self):
        return f'{self.user} - {self.idea}'
