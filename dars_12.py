trafik = float(input("oyiga necha GB internet ishlatasiz:"))

if trafik <1:
    print("sizga 'mini'traf mos keladi")
elif 1<=trafik<=5:
    print("sizga 'standart'tarf mos keladi")
else:
    print("sizga'unlimited'tarf mos keladi")
