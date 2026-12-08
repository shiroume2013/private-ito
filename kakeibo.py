def 合計金額():
    合計=0
    for 支出 in 支出リスト:
        合計=合計+支出["値段"]
    return 合計

支出リスト=[]

while True:
    名前=input("何を買いましたか？(終わりで終了)")
    if 名前=="終わり":
        break
    金額=int(input("いくらですか？"))
    支出リスト.append({"名前":名前,"値段":金額})

for 支出 in 支出リスト:
    print(f"{支出['名前']}は{支出['値段']}円です")

print(f"全部で{合計金額()}円です")

with open("家計メモ.txt","w",encoding="utf-8")as f:
    for 支出 in 支出リスト:
        f.write(f"{支出['名前']}{支出['値段']}円\n")

with open("家計メモ.txt","r",encoding="utf-8")as f:
    print(f.read())