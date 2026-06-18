from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import models
import json
from .models import EmotionLog


@csrf_exempt
def receive_inference(request):
    """API endpoint untuk menerima data inference dari PC inference."""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            nama_mhs = data.get('nama', 'Unknown')
            emosi_mhs = data.get('emosi', 'Normal')

            log = EmotionLog.objects.create(nama=nama_mhs, emosi=emosi_mhs)
            return JsonResponse({'status': 'success', 'message': 'Data saved!'}, status=201)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)


def logs_api(request):
    """API endpoint untuk polling data log terbaru (JSON)."""
    logs = EmotionLog.objects.all().order_by('-waktu')[:50]
    data = [
        {
            'id': log.id,
            'nama': log.nama,
            'emosi': log.emosi,
            'waktu': log.waktu.strftime('%H:%M:%S'),
        }
        for log in logs
    ]
    total_deteksi = EmotionLog.objects.count()
    fokus_count = EmotionLog.objects.filter(emosi__iexact='Fokus').count()
    return JsonResponse({
        'logs': data,
        'stats': {
            'total_deteksi': total_deteksi,
            'fokus_count': fokus_count,
        }
    })


def dashboard_view(request):
    """Halaman utama / start page."""
    return render(request, 'smartclassroom/dashboard.html')


def recognition_view(request):
    """Halaman recognition — video feed dengan anotasi identitas wajah."""
    return render(request, 'smartclassroom/recognition.html')


def emotion_view(request):
    """Halaman emotion — video feed dengan anotasi emosi."""
    return render(request, 'smartclassroom/emotion.html')


def result_view(request):
    """Halaman result — dashboard analitik."""
    logs = EmotionLog.objects.all().order_by('-waktu')[:50]
    total_deteksi = EmotionLog.objects.count()
    fokus_count = EmotionLog.objects.filter(emosi__iexact='Fokus').count()

    # Emotion breakdown by category
    emotion_data = EmotionLog.objects.values('emosi').annotate(
        count=models.Count('id')
    ).order_by('-count')
    emotion_breakdown = {item['emosi']: item['count'] for item in emotion_data}

    context = {
        'logs': logs,
        'total_deteksi': total_deteksi,
        'fokus_count': fokus_count,
        'emotion_breakdown': emotion_breakdown,
    }
    return render(request, 'smartclassroom/result.html', context)
