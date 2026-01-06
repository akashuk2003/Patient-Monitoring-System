from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import VitalRecord
from accounts.models import User

@login_required
def dashboard(request):
    if request.user.role == 'DR':
        # Doctor view: See all patients
        patients = User.objects.filter(role='PT')
        return render(request, 'monitoring/doctor_dash.html', {'patients': patients})
    
    # Patient view: See own history
    vitals = VitalRecord.objects.filter(patient=request.user).order_by('-timestamp')
    
    # Chart Data (last 7 entries)
    chart_data = vitals[:7][::-1]
    labels = [v.timestamp.strftime("%b %d %H:%M") for v in chart_data]
    hr_values = [v.heart_rate for v in chart_data]
    spo2_values = [v.spo2 for v in chart_data]

    return render(request, 'monitoring/patient_dash.html', {
        'vitals': vitals,
        'labels': labels,
        'hr_values': hr_values,
        'spo2_values': spo2_values,
    })

@login_required
def add_vitals(request):
    if request.method == "POST":
        VitalRecord.objects.create(
            patient=request.user,
            heart_rate=request.POST['hr'],
            bp_systolic=request.POST['sys'],
            bp_diastolic=request.POST['dia'],
            temperature=request.POST['temp'],
            spo2=request.POST['spo2']
        )
        return redirect('dashboard')
    return render(request, 'monitoring/add_vitals.html')

@login_required
def view_patient_detail(request, pk):
    # Only doctors should access this
    if request.user.role != 'DR':
        return redirect('dashboard')
    
    patient = get_object_or_404(User, pk=pk)
    vitals = VitalRecord.objects.filter(patient=patient).order_by('-timestamp')
    
    # Prepare data for the Doctor's detailed chart (Last 10 records)
    chart_vitals = vitals[:10][::-1]
    labels = [v.timestamp.strftime("%d %b %H:%M") for v in chart_vitals]
    hr_data = [v.heart_rate for v in chart_vitals]
    temp_data = [v.temperature for v in chart_vitals]
    spo2_data = [v.spo2 for v in chart_vitals]

    context = {
        'patient': patient,
        'vitals': vitals,
        'labels': labels,
        'hr_data': hr_data,
        'temp_data': temp_data,
        'spo2_data': spo2_data,
    }
    return render(request, 'monitoring/patient_detail.html', context)