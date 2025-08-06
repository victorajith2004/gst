from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer, Invoice

# Login
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        if username == 'admin' and password == 'admin@123':
            request.session['user'] = username
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')


def user_logout(request):
    request.session.flush()
    return redirect('login')


def dashboard(request):
    if 'user' not in request.session:
        return redirect('login')
    return render(request, 'dashboard.html')


# Customers
# app/views.py

from django.shortcuts import render, redirect
from .models import Customer

def create_customer(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        Customer.objects.create(
            name=name,
            email=email,
            phone=phone,
            address=address
        )
        return redirect('create_customer')  # Refresh page after adding

    customers = Customer.objects.all()
    return render(request, 'create_customer.html', {'customers': customers})


# Remove separate customer_list view and point URL to create_customer
# Or keep this if needed but redirect to the create_customer page
def customer_list(request):
    return redirect('create_customer')

def update_customer(request, pk):
    if 'user' not in request.session:
        return redirect('login')
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer.name = request.POST['name']
        customer.email = request.POST['email']
        customer.phone = request.POST['phone']
        customer.address = request.POST['address']
        customer.save()
        return redirect('customers')
    return render(request, 'update_customer.html', {'customer': customer})


def delete_customer(request, pk):
    if 'user' not in request.session:
        return redirect('login')
    customer = get_object_or_404(Customer, pk=pk)
    customer.delete()
    return redirect('customers')


# Invoices

def create_invoice(request):
    customers = Customer.objects.all()
    invoices = Invoice.objects.all()

    if request.method == "POST":
        customer_id = request.POST.get('customer')
        item = request.POST.get('item')
        quantity = int(request.POST.get('quantity', 1))
        price = float(request.POST.get('price', 0))
        tax = float(request.POST.get('tax', 0))

        total = (quantity * price) + tax

        customer = Customer.objects.get(id=customer_id)

        Invoice.objects.create(
            customer=customer,
            item=item,
            quantity=quantity,
            price=price,
            tax=tax,
            total=total
        )
        return redirect('create_invoice')

    return render(request, 'create_invoice.html', {
        'customers': customers,
        'invoices': invoices
    })

# Optional: Redirect /invoices/ to the create_invoice page
def invoice_list(request):
    return redirect('create_invoice')

def update_invoice(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    if request.method == 'POST':
        invoice.customer_id = request.POST.get('customer')
        invoice.item = request.POST.get('item', invoice.item)
        invoice.quantity = request.POST.get('quantity', invoice.quantity)
        invoice.price = request.POST.get('price', invoice.price)
        invoice.tax = request.POST.get('tax', invoice.tax)

        # Calculate total
        total_price = float(invoice.price) * int(invoice.quantity)
        tax_amount = total_price * (float(invoice.tax) / 100)
        invoice.total = total_price + tax_amount

        invoice.save()
        return redirect('invoices')

    customers = Customer.objects.all()
    return render(request, 'update_invoice.html', {'invoice': invoice, 'customers': customers})

def delete_invoice(request, pk):
    if 'user' not in request.session:
        return redirect('login')
    invoice = get_object_or_404(Invoice, pk=pk)
    invoice.delete()
    return redirect('invoices')
