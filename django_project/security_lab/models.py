from django.db import models

class IDSLog(models.Model):
    pps = models.IntegerField(verbose_name="每秒封包數 (PPS)")
    rps = models.IntegerField(verbose_name="每秒請求數 (RPS)")
    pkt_size = models.IntegerField(verbose_name="平均封包大小 (Bytes)")
    result = models.CharField(max_length=50, verbose_name="偵測結果")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="偵測時間")

    def __str__(self):
        return f"{self.created_at} - {self.result}"
