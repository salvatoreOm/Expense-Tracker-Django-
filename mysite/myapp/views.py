from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.db.models import Sum
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
import datetime
from .forms import ExpenseForm
from .models import Expense
from .registration_forms import SignUpForm


# Create your views here.
@login_required
def index(request):
    if request.method == 'POST':
        expense_form = ExpenseForm(request.POST)
        if expense_form.is_valid():
            expense = expense_form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('index') 
    else:
        expense_form = ExpenseForm()

    # Filter expenses by current user
    expenses = Expense.objects.filter(user=request.user)
    total_expenses = expenses.aggregate(Sum('amount'))

    # Logic to calculate 365 days expenses
    last_year = datetime.date.today() - datetime.timedelta(days=365)
    data = expenses.filter(date__gt=last_year)
    yearly_sum = data.aggregate(Sum('amount'))

    # Logic to calculate 30 days expenses
    last_month = datetime.date.today() - datetime.timedelta(days=30)
    data = expenses.filter(date__gt=last_month)
    monthly_sum = data.aggregate(Sum('amount'))

    # Logic to calculate 7 days expenses
    last_week = datetime.date.today() - datetime.timedelta(days=7)
    data = expenses.filter(date__gt=last_week)
    weekly_sum = data.aggregate(Sum('amount'))

    daily_sum = expenses.filter(date=datetime.date.today()).aggregate(Sum('amount'))

    daily_sums = list(expenses.filter(date__gt=last_month).values('date').order_by('date').annotate(sum=Sum('amount')))
    categorical_sums = list(expenses.values('category').order_by('category').annotate(category_sum=Sum('amount')))
    
    return render(request,'myapp/index.html',{
        'expense_form':expense_form,
        'expenses':expenses,
        'total_expenses':total_expenses,
        'yearly_sum':yearly_sum,
        'monthly_sum':monthly_sum,
        'weekly_sum':weekly_sum,
        'daily_sum':daily_sum,
        'daily_sums':daily_sums,
        'categorical_sums':categorical_sums,
    })

@login_required
def edit(request, id):
    # Get expense and verify ownership
    expense = Expense.objects.get(id=id, user=request.user)
    expense_form = ExpenseForm(instance=expense)
    if request.method == "POST":
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            return redirect('index')
            
    # Filter expenses by current user
    expenses = Expense.objects.filter(user=request.user)
    total_expenses = expenses.aggregate(Sum('amount'))
    
    # Logic to calculate 365 days expenses
    last_year = datetime.date.today() - datetime.timedelta(days=365)
    data = expenses.filter(date__gt=last_year)
    yearly_sum = data.aggregate(Sum('amount'))

    # Logic to calculate 30 days expenses
    last_month = datetime.date.today() - datetime.timedelta(days=30)
    data = expenses.filter(date__gt=last_month)
    monthly_sum = data.aggregate(Sum('amount'))

    # Logic to calculate 7 days expenses
    last_week = datetime.date.today() - datetime.timedelta(days=7)
    data = expenses.filter(date__gt=last_week)
    weekly_sum = data.aggregate(Sum('amount'))

    daily_sum = expenses.filter(date=datetime.date.today()).aggregate(Sum('amount'))

    daily_sums = list(expenses.filter(date__gt=last_month).values('date').order_by('date').annotate(sum=Sum('amount')))
    categorical_sums = list(expenses.values('category').order_by('category').annotate(category_sum=Sum('amount')))
    
    return render(request, 'myapp/index.html', {
        'expense_form': expense_form,
        'expenses': expenses,
        'total_expenses': total_expenses,
        'yearly_sum':yearly_sum,
        'monthly_sum':monthly_sum,
        'weekly_sum':weekly_sum,
        'daily_sum':daily_sum,
        'daily_sums':daily_sums,
        'categorical_sums':categorical_sums,
    })

@login_required
def delete(request, id):
    if request.method == 'POST' or request.method == 'GET':
        # Only delete if expense belongs to current user
        expense = Expense.objects.get(id=id, user=request.user)
        expense.delete()
        return JsonResponse({'message': 'Expense deleted'})


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('index')
    
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = SignUpForm()
    
    return render(request, 'myapp/signup.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('index')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = AuthenticationForm()
    
    return render(request, 'myapp/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')
