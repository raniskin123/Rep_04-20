from pathlib import Path
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, redirect
from django.utils.text import get_valid_filename
from .models import UploadedFile


def index(request):
    message = ''
    if request.method == 'POST' and request.FILES.get('f'):
        uploaded = request.FILES['f']
        # Исправление Path Traversal: оставляем только имя файла без директорий.
        safe_name = get_valid_filename(Path(uploaded.name).name)
        if not safe_name:
            message = 'Некорректное имя файла.'
        else:
            upload_dir = Path(settings.MEDIA_ROOT) / 'uploads'
            upload_dir.mkdir(parents=True, exist_ok=True)
            storage = FileSystemStorage(location=upload_dir)
            saved_name = storage.save(safe_name, uploaded)
            UploadedFile.objects.create(filename=saved_name)
            return redirect('index')

    return render(request, 'index.html', {
        'message': message,
        'files': UploadedFile.objects.order_by('-id'),
    })
