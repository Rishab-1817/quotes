import random
from django.shortcuts import render

QUOTES = [
    'The only limit to our realization of tomorrow is our doubts of today. - Franklin D. Roosevelt',
    'Life is what happens when you’re busy making other plans. - John Lennon',
    'Do not wait to strike till the iron is hot; but make it hot by striking. - William Butler Yeats',
    'Success is not the key to happiness. Happiness is the key to success. - Albert Schweitzer',
    'The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt',
]

def random_quote_view(request):
    quote = random.choice(QUOTES)
    return render(request, 'quotes/index.html', {'quote': quote})
