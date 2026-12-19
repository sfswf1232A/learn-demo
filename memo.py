def save_memo():
    content=input("写下你的备忘录：")
    #写到note.txt
    with open("note.txt","a",encoding="utf-8")as f:
        f.write(content+"\n")
        print("保存成功！")
def read_memo():
    print("\n========全部备忘录=========")
    with open("note.txt","r",encoding="utf-8")as f:
        print(f.read())
#主程序
while True:
    print("\n1.写备忘录 2.查看全部 3.退出")
    choice =input("请选择：")
    if choice=="1":
        save_memo()
    elif choice=="2":
        read_memo()
    elif choice=="3":
        print("结束")
        break