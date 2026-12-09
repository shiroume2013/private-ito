with open("myfile.txt","w",encoding="utf-8")as f:
    f.write("明日の天気はどうだろう。はれ\n")

with open("myfile.txt","r",encoding="utf-8")as f:
    data=f.read()
    print(data)