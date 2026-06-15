import threading
import time
import random
import tkinter as tk
from pickle import GLOBAL
from tkinter import messagebox
from tkinter import font as tkFont
import webbrowser
import sys
Ekran=tk.Tk()
Ekran.geometry("500x550")
Ekran.title("Adam Asmaca 2.0")
custom_font = tkFont.Font(family="Arial", size=25)
custom_font2 = tkFont.Font(family="Arial", size=15)
custom_font3 = tkFont.Font(family="Arial", size=10)
custom_font4 = tkFont.Font(family="Arial", size=12)
theend=7
sayac1=91
Ovyes = False
baslangic = time.time()
yapılantahmin = ""
yapılamayantahmin=""
Harfler="abcçdefgğhiıjklmnoöprsştuüvyz "
Liste=[
    "Ahiret", "Ayet", "Kuran ı Kerim", "Bedir", "Besmele",
    "Cami", "Cebrail", "Cennet", "Cehennem", "Cuma",
    "Dua", "Ezan", "Farz", "Fatiha", "Fıkıh",
    "Hadis", "Hac", "Hicret", "İbadet", "İhlas",
    "İmam", "İman", "İslam", "İsrafil", "Kabe",
    "Kader", "Kandil", "Kıyamet", "Kurban", "Melek",
    "Mescid i Aksa", "Mihrap", "Mikail", "Minare", "Minber",
    "Müezzin", "Mümin", "Müslüman", "Oruç", "Peygamber",
    "Ramazan", "Rüku", "Sadaka", "Sahabe", "Secde",
    "Sevap", "Sure", "Sünnet", "Tevekkül", "Zekat"
]
adam1= ["""
   +---+
   |   |
       |
       |
       |
       |
--------""", """
   +---+
   |   |
   O   |
       |
       |
       |
--------""", """
   +---+
   |   |
   O   |
   |   |
       |
       |
--------""", """
   +---+
   |   |
   O   |
  /|   |
       |
       |
--------""", """
   +---+
   |   |
   O   |
  /|\\  |
       |
       |
--------""", """
   +---+
   |   |
   O   |
  /|\\  |
  /    |
       |
--------""", """
   +---+
   |   |
   O   |
  /|\\  |
  / \\  |
       |
--------"""]

Oyunyazi1 = tk.Label(Ekran, text="str(int(sayac1))", font=custom_font)
Oyunyazi1.pack_forget()
Oyunyazi2 = tk.Label(Ekran)
Oyunyazi3 = tk.Label(Ekran)
def anamenu():
    global Anmyazi1, Anmbuton1, Anmbuton2, Anmbuton3, Anmbuton4
    Anmyazi1 = tk.Label(Ekran, text= "Adam Asmaca 2.0",font= custom_font)
    Anmyazi1.pack(pady=100, padx=10)
    Anmbuton1 = tk.Button(Ekran, text="Oyunu Başlat",command=Start,font= custom_font2)
    Anmbuton1.pack(pady= 10 , padx=10)
    Anmbuton2 = tk.Button(Ekran, text="Oyundan Çık", command=kapat, font=custom_font2)
    Anmbuton2.pack(pady=10, padx=10)
    Anmbuton3 = tk.Button(Ekran, text="Github Sayfası",command=Bruh, font= custom_font2)
    Anmbuton3.pack(pady=10, padx=10)
    Anmbuton4 = tk.Button(Ekran, text="Hakkında",command=Hakkında ,font=custom_font2)
    Anmbuton4.pack(pady=10, padx=10)
def kapat():
    time.sleep(1)
    exit()
def Bruh():
    webbrowser.open_new_tab("https://www.youtube.com/")
def Hakkında():
    global Anmyazi1 , Anmbuton1 , Anmbuton2,Anmbuton3 ,Anmbuton4,HAKyazi1 ,HAKbuton1
    Anmyazi1.pack_forget()
    Anmbuton1.pack_forget()
    Anmbuton2.pack_forget()
    Anmbuton3.pack_forget()
    Anmbuton4.pack_forget()
    HAKyazi1 = tk.Label(Ekran, text="Bu Projenin geliştiricisi\n ve Sahibi Krms13'dür\n Kaynak Kodu Github da Bulunmaktadır.", font=custom_font2)
    HAKyazi1.pack(pady=10, padx=10)
    HAKbuton1 = tk.Button(Ekran, text="Geri Dön", command=DEŞİ, font=custom_font2)
    HAKbuton1.pack(pady=10, padx=10)
def DEŞİ():
    global Anmyazi1, Anmbuton1, Anmbuton2, Anmbuton3, Anmbuton4, HAKyazi1, HAKbuton1
    Anmyazi1.pack(pady=100, padx=10)
    Anmbuton1.pack(pady= 10 , padx=10)
    Anmbuton2.pack(pady= 10 , padx=10)
    Anmbuton3.pack(pady= 10 , padx=10)
    Anmbuton4.pack(pady= 10 , padx=10)
    HAKyazi1.destroy()
    HAKbuton1.destroy()
def Start():
    global Oyunyazi1,kelime,Liste
    kelime = random.choice(Liste).lower()
    Game()
def Game():
    global sayac1,sayac2,Anmyazi1, Anmbuton1, Anmbuton2, Anmbuton3, Anmbuton4,Oyunyazi1,kelime,harfler,Oyungiris1,dogrukelime,yapılantahmin,Oyunyazi2,Oyunyazi3,Oyunyazi4,Oyunbuton1,Oyunyazi5,Oyunbuton2
    Sayac()
    Anmyazi1.destroy()
    Anmbuton1.destroy()
    Anmbuton2.destroy()
    Anmbuton3.destroy()
    Anmbuton4.destroy()
    dogrukelime = ""
    for i in kelime:
        if i in yapılantahmin:
            dogrukelime += i
        else:
            dogrukelime += "_"
    Oyunyazi2= tk.Label(text=" ".join(dogrukelime), font=custom_font2)
    Oyunyazi2.pack(pady=10, padx=100)
    Oyunyazi3= tk.Label(Ekran, text=adam1[7 - theend], font=custom_font4)
    Oyunyazi3.pack(pady=10, padx=100)
    Oyungiris1=tk.Entry(Ekran, font=custom_font2)
    Oyungiris1.pack(pady=10, padx=5)
    Oyunbuton1=tk.Button(Ekran,text="Kontrol(Harf)",font=custom_font2, command=Control)
    Oyunbuton1.pack(pady=10, padx=100)
    Oyunbuton2 = tk.Button(Ekran, text="Kontrol(Kelime)", font=custom_font2, command=Kelime_Control)
    Oyunbuton2.pack(pady=10, padx=100)
def Sayac():
    global sayac1,sayac2,Oyunyazi1,Ovyes

    Oyunyazi1.configure(text=str(sayac1), font=custom_font)
    Oyunyazi1.pack(pady=10, padx=10)
    sayac1 = sayac1 - 1
    if sayac1 <= 0:
        Over()
        return
    Ekran.after(1000, Sayac)


def Over():
    try:
        global Ovyes
        Ovyes= True
        messagebox.showinfo("Kaybettiniz","Üzgünüz Oyunu Kaybetiniz")

    finally:
        if messagebox.askyesno(message="Yeni Oyun İster Misiniz?", title="Soru"):
            Reset2()
        else:
            Reset1()
def Control():
    global sayac1,sayac2,Oyunyazi1,theend, Oyunyazi2,Oyunyazi3,Oyunyazi4,yapılantahmin,Oyungiris1,Oyunbuton1,Oyunyazi1,dogrukelime,Ovyes,yapılamayantahmin,yanlıskelime
    yanit1=str(Oyungiris1.get())
    if yanit1 not in Harfler or len(yanit1) != 1:


        UyYazi1 = tk.Label(Ekran ,text="geçerli "
                                       "bir harf giriniz!", font=custom_font3,bg="red")
        UyYazi1.pack(pady=10, padx=100)
        Ekran.after(1000, UyYazi1.destroy)

    elif yanit1 in yapılantahmin or yanit1 in yapılamayantahmin:

        UyYazi2 = tk.Label(Ekran, text="Bu harfi zaten tahmin ettiniz!", font=custom_font,bg="red")
        UyYazi2.pack(pady=10, padx=100)
        Ekran.after(1000, UyYazi2.destroy)
    else:



        if yanit1 in kelime:
            yapılantahmin += yanit1


            UyYazi2 = tk.Label(Ekran, text="Doğru!", font=custom_font,bg="green")

            UyYazi2.pack(pady=10, padx=100)

            dogrukelime = ""
            for i in kelime:
                if i in yapılantahmin:
                    dogrukelime += i
                else:
                    dogrukelime += "_"
            Oyunyazi2.configure(text=" ".join(dogrukelime), font=custom_font2)
            Oyunyazi2.pack(pady=10, padx=100)
            Oyunyazi3.configure(text=adam1[7 - theend], font=custom_font2)
            Oyunyazi3.pack(pady=10, padx=100)
            Ekran.after(1000, UyYazi2.destroy)
            Vic()
        else:
            theend = theend - 1
            if theend == 0:
                Over()
                return
            yapılamayantahmin+= yanit1
            print(yapılamayantahmin)


        UyYazi2 = tk.Label(Ekran, text="Yanlış!", font=custom_font,bg="red")
        UyYazi2.pack(pady=10, padx=100)
        Oyunyazi2.configure(text=" ".join(dogrukelime), font=custom_font2)
        Oyunyazi2.pack(pady=10, padx=100)
        Oyunyazi3.configure(text=adam1[7 - theend], font=custom_font2)
        Oyunyazi3.pack(pady=10, padx=100)
        Ekran.after(1000, UyYazi2.destroy)
def Vic():
    if dogrukelime == kelime:
        messagebox.showinfo(message="Tebrikler", title="Tebrikler Oyunu Kazandınız")
        if messagebox.askyesno(message="Soru", title="Yeni Oyun İster Misiniz?"):
            Reset2()
        else:
            Reset1()

def Reset1():
    global sayac1, sayac2, Oyunyazi1, theend, Oyunyazi2, Oyunyazi3, Oyunyazi4, yapılantahmin, Oyungiris1, Oyunbuton1, Oyunyazi1, dogrukelime,Oyunyazi5,Oyunbuton2
    Oyunyazi1.pack_forget()
    Oyunyazi2.pack_forget()
    Oyunyazi3.pack_forget()

    Oyungiris1.pack_forget()
    Oyunbuton1.pack_forget()
    Oyunbuton2.pack_forget()
    sayac1 = 91
    sayac2 = ""
    yapılantahmin = ""
    dogrukelime = ""
    theend = 7
    anamenu()
def Reset2():
    global sayac1, sayac2, Oyunyazi1, theend, Oyunyazi2, Oyunyazi3, Oyunyazi4, yapılantahmin, Oyungiris1, Oyunbuton1, Oyunyazi1, dogrukelime,Oyunyazi5,Oyunbuton2
    Oyunyazi1.pack_forget()
    Oyunyazi2.pack_forget()
    Oyunyazi3.pack_forget()
    Oyunbuton2.pack_forget()
    Oyungiris1.pack_forget()
    Oyunbuton1.pack_forget()
    sayac1 = 91
    sayac2 = ""
    yapılantahmin = ""
    theend = 7
    dogrukelime = ""
    Start()
def Kelime_Control():
    global theend , yanit2 ,Harfler , kelime
    yanit2 = str(Oyungiris1.get()).lower()
    if not yanit2 in Harfler:
        UyYazi1 = tk.Label(Ekran, text="geçerli "
                                       "bir harf giriniz!", font=custom_font3, bg="red")
        UyYazi1.pack(pady=10, padx=100)
        Ekran.after(1000, UyYazi1.destroy)
    elif yanit2 == kelime:
        Vic()
    else:
        theend = theend - 1
        if theend == 0:
            Over()
anamenu()
Ekran.mainloop()