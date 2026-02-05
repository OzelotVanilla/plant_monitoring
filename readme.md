# Plant Monitoring Project (仮)

This repo is an art installation's code record/backup.

The `monitoring.py` will be runned every 30 minutes:

```crontab
*/30 * * * * /home/pi/plant_monitoring/python_venv/bin/python /home/pi/plant_monitoring/monitoring.py >> /home/pi/plant_monitoring/collected_data.csv
```

## Device used

* Raspberry Pi 3 Model A+
* Mi Flora