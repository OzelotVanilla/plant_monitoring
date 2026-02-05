# Code adopt from professor Morimoto.

# C4:7C:8D:6C:50:17 Flower care
import time
from btlewrap.bluepy import BluepyBackend
from miflora.miflora_poller import (
    MI_BATTERY,
    MI_CONDUCTIVITY,
    MI_LIGHT,
    MI_MOISTURE,
    MI_TEMPERATURE,
    MiFloraPoller,
)

poller = MiFloraPoller("C4:7C:8D:6C:50:17", BluepyBackend)
# CSV: Timestamp,Temperature,Moisture,Light,Conductivity,Battery
print(
    time.time(),
    poller.parameter_value(MI_TEMPERATURE),
	poller.parameter_value(MI_MOISTURE),
	poller.parameter_value(MI_LIGHT),
	poller.parameter_value(MI_CONDUCTIVITY),
	poller.parameter_value(MI_BATTERY),
    sep=","
)
