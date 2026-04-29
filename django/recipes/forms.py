from django import forms
from .models import Recipe, Comment


class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['title', 'description', 'category', 'difficulty', 'cooking_time',
                  'servings', 'ingredients', 'steps', 'image', 'author_name']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': '요리에 대한 간단한 소개를 입력하세요'}),
            'ingredients': forms.Textarea(attrs={
                'rows': 6,
                'placeholder': '예:\n양파 1개\n마늘 3쪽\n간장 2큰술\n소금 약간'
            }),
            'steps': forms.Textarea(attrs={
                'rows': 8,
                'placeholder': '예:\n1. 양파를 잘게 썬다\n2. 팬에 기름을 두르고 중불로 가열한다\n3. 양파를 넣고 황금색이 될 때까지 볶는다'
            }),
            'title': forms.TextInput(attrs={'placeholder': '레시피 제목을 입력하세요'}),
            'author_name': forms.TextInput(attrs={'placeholder': '닉네임을 입력하세요'}),
            'cooking_time': forms.NumberInput(attrs={'min': 1}),
            'servings': forms.NumberInput(attrs={'min': 1}),
        }
        labels = {
            'title': '레시피 제목',
            'description': '간단 소개',
            'category': '카테고리',
            'difficulty': '난이도',
            'cooking_time': '조리 시간 (분)',
            'servings': '인분',
            'ingredients': '재료 목록',
            'steps': '조리 단계',
            'image': '음식 사진',
            'author_name': '작성자 닉네임',
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['author_name', 'content']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'placeholder': '댓글을 입력하세요'}),
            'author_name': forms.TextInput(attrs={'placeholder': '닉네임'}),
        }
        labels = {
            'author_name': '닉네임',
            'content': '댓글',
        }
