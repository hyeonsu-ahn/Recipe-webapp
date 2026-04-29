from django.db import models


class Recipe(models.Model):
    CATEGORY_CHOICES = [
        ('korean', '한식'),
        ('chinese', '중식'),
        ('japanese', '일식'),
        ('western', '양식'),
        ('snack', '간식'),
        ('drink', '음료'),
        ('other', '기타'),
    ]
    DIFFICULTY_CHOICES = [
        ('easy', '쉬움'),
        ('medium', '보통'),
        ('hard', '어려움'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='medium')
    cooking_time = models.IntegerField(help_text='조리 시간 (분)')
    servings = models.IntegerField(help_text='인분')
    ingredients = models.TextField(help_text='재료 목록 (줄바꿈으로 구분)')
    steps = models.TextField(help_text='조리 단계 (줄바꿈으로 구분)')
    image = models.ImageField(upload_to='recipes/', blank=True, null=True)
    author_name = models.CharField(max_length=50)
    likes_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Comment(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='comments')
    author_name = models.CharField(max_length=50)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f'{self.author_name} - {self.recipe.title}'


class Like(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='likes')
    session_key = models.CharField(max_length=40)

    class Meta:
        unique_together = ('recipe', 'session_key')
