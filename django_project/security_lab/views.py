from django.shortcuts import render
from .models import IDSLog

def home(request):
    return render(request, 'security_lab/home.html')

def ids(request):
    result = None

    if request.method == 'POST':
        pps = int(request.POST['pps'])
        rps = int(request.POST['rps'])
        pkt_size = int(request.POST['pkt_size'])

        if pps > 100000 or rps > 10000:
            result = "DDoS Attack"
        else:
            result = "Normal Traffic"

        # ⭐ 存入 IDS Log
        IDSLog.objects.create(
            pps=pps,
            rps=rps,
            pkt_size=pkt_size,
            result=result
        )

    return render(request, 'security_lab/ids.html', {
        'result': result
    })
