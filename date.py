from datetime import date,time,timedelta,datetime
#d=date(2025,8,4)
#print(d)

#from datetime import date
#print(date.today())

#from datetime import date
#d=date.today()
#print(d)
#print(d.year)
#print(d.month)
#print(d.day)

# weekday(0-6) isoweekday(1-7)
#from datetime import date
#d=date.today()
#print(d.weekday())
#print(d.isoweekday())

#timeclass
#from datetime import time
#t=time(10,7,36)
#print(t)
#print(t.hour)
#print(t.minute)
#print(t.second)

#datetime class
#from datetime import date,time,datetime
#dt=datetime.today()
#print(dt)
#dt1=datetime(2025,8,4,3,23,50)
#print(dt1)

#datetime.now()
#from datetime import datetime
#now=datetime.now()
#print(now)

#access datetime attributes
#from datetime import datetime
#dt=datetime.now()
#print(dt.year,dt.month,dt.day)
#print(dt.hour,dt.minute,dt.second)

#date time formatting
#from datetime import datetime
#dt=datetime.now()
#print(dt.strftime("%Y-%m-%d %H:%M:%S"))

#srtptime()-parsing
#dt_str="1-12-2025"
#print(dt_str)
#dt=datetime.strptime(dt_str,"%d-%m-%Y")
#print(dt)

#timedifference
#from datetime import date,timedelta
#today=date.today()
#future=today+timedelta(days=10)
#print(future)

#timedifference b/w two dates
from datetime import date
d1=date(2025,1,1)
d2=date(2026,1,1)
diff=d2-d1
print(diff.days)
print(diff)