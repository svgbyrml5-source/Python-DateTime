import datetime
#1.datetime modulunu import et və cari tarix-vaxtı çap et.
print(datetime.datetime.now())

#2.datetime.now() ilə yalnız tarixi çap et (date()).
print(datetime.datetime.now().date())


#3.datetime.now() ilə yalnız saatı çap et (time()).
print(datetime.datetime.now().time())



#4.İndiki ilin dəyərini ayrıca çap et.
print(datetime.datetime.now().year)



#5.Ay və günü ayrıca dəyişənlərə mənimsət.
ay,gun=datetime.datetime.now().month,datetime.datetime.now().day
print(ay,gun)



#6.Müəyyən tarix yarat (2025, 5, 10).
tarix=datetime.datetime(2025,5,10)
print(tarix)



#7.Tarix və saat birlikdə yarat.
tarix_saat=datetime.datetime(2005,11,5,12,30)
print(tarix_saat)



#8.Saat, dəqiqə, saniyə daxil et.
zaman=datetime.datetime(2026,4,7,22,15,30)
print(zaman)



#9.Mikrosekund əlavə et.
mikro=datetime.datetime(2026,4,7,10,20,30,500000)
print(mikro)



#10.Yaradılmış datetime obyektinin tipini yoxla.
print(type(tarix))



#11.Tarixi “dd-mm-yyyy” formatında çap et.
print(tarix.strftime("%d-%m-%Y"))


#12.Ayın adını çap et (%B).
print(tarix.strftime("%B"))



#13.Həftənin gününü çap et.
print(tarix.strftime("%A"))


#14.Saatı 12 saatlıq formatda çap et.
print(tarix_saat.strftime("%I"))


#15.AM/PM ilə birlikdə saatı çap et.
print(tarix_saat.strftime("%I:%M %p"))



#16.String-dən datetime obyekt yarat.
obj=datetime.datetime.strptime("2026-04-07","%Y-%m-%d")
print(obj)



#17.“21 March 2024” formatını parse et.
obj2=datetime.datetime.strptime("21 March 2024","%d %B %Y")
print(obj2)



#18.Saat daxil olan string-i datetime-a çevir.
obj3=datetime.datetime.strptime("2026-04-07 22:45","%Y-%m-%d %H:%M")
print(obj3)


#19.Yanlış format ver — nə baş verir?
#datetime.datetime.strptime("07-04-2026","%Y/%m/%d")


#20.Fərqli formatlarla eyni tarixi parse et.
t1,t2=datetime.datetime.strptime("07/04/2026","%d/%m/%Y"),datetime.datetime.strptime("2026.04.07","%Y.%m.%d")
print(t1,t2)


#21.5 gün əlavə et.
print(datetime.datetime.now()+datetime.timedelta(days=5))



#22.10 gün çıx.
print(datetime.datetime.now()-datetime.timedelta(days=10))



#23.2 saat əlavə et.
print(datetime.datetime.now()+datetime.timedelta(hours=2))



#24.Tarixlər arasındakı fərqi tap.
ferq=datetime.datetime(2026,1,1)-datetime.datetime(2025,1,1)
print(ferq)


#25.Fərqi gün olaraq çap et.
print(ferq.days)



#26.İki tarixi müqayisə et (>, <).
print(datetime.datetime(2026,1,1)>datetime.datetime(2025,1,1))


#27.Hansı tarix daha yenidir?
print(max(datetime.datetime(2026,1,1),datetime.datetime(2025,1,1)))



#28.Tarixlərin bərabər olub olmadığını yoxla.
print(datetime.datetime(2026,1,1)==datetime.datetime(2026,1,1))



#29.Keçmiş və gələcək tarixi müqayisə et.
print(datetime.datetime(2027,1,1)>datetime.datetime.now())
