#Hesap makinesi
from kivy.clock import Clock
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.anchorlayout import AnchorLayout
from kivy.metrics import dp
from kivy.graphics import Color, Rectangle
from kivy.core.window import Window
from kivy.core.audio import SoundLoader
from kivy.uix.screenmanager import ScreenManager,Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.popup import Popup
import datetime
import time
import math
import sys


class HesapEkrani(Screen):
   gecmis=[]
   def __init__(self,**kwargs):
       super().__init__(**kwargs)
       self.tik_sesi = SoundLoader.load("tik.mp3")
       self.muzik = SoundLoader.load("muzik.mp3")
       self.ilk_sayi="0"
       self.islem=" "
       self.ikinci_sayi=False
       
       ekran=BoxLayout(orientation="vertical") 
       
       self.etiket=Label(text="0",font_size="20sp",size_hint=(1,0.40),color=(1,1,1,1))
       self.etiket.bind(size=self.etiket.setter("text_size"))
       self.etiket.halign = "center"
       self.etiket.valign = "middle"
       self.etiket.padding = (dp(12), 0)
       self.etiket.bind(text=lambda l, t: setattr(l, "font_size", "14sp" if len(t) > 40 else "20sp"))
       
       yatay1=BoxLayout(orientation="horizontal",size_hint=(1,0.10))
       
       butonus=Button(text="^",font_size="20sp",color=(1,1,1,1))
       butonus.bind(on_press=self.us)
       
       butonc=Button(text="C",font_size="20sp")
       butonc.bind(on_press=self.silme)
       
       butongeri=Button(text="del",font_size="20sp")
       butongeri.bind(on_press=self.geri)
       
       butonfaktoriyel=Button(text="!n",font_size="20sp")
       butonfaktoriyel.bind(on_press=self.faktoriyel)
       
       butondegisim=Button(text="+/-",font_size="20sp")
       butondegisim.bind(on_press=self.degisim)
       
       
       
       yatay1.add_widget(butonc)
       yatay1.add_widget(butonus)
       yatay1.add_widget(butondegisim)
       yatay1.add_widget(butonfaktoriyel)
       yatay1.add_widget(butongeri)
       
       yatay2=BoxLayout(orientation="horizontal",size_hint=(1,0.10))
       
       buton1=Button(text="1",font_size="20sp")
       buton1.bind(on_press=self.Bir)
       
       buton2=Button(text="2",font_size="20sp")
       buton2.bind(on_press=self.İki)
       
       buton3=Button(text="3",font_size="20sp")
       buton3.bind(on_press=self.Uc)
       
       butontoplama=Button(text="+",font_size="20sp")
       butontoplama.bind(on_press=self.toplama)
       
       butonmutlakdeger=Button(text="|x|",font_size="20sp")
       butonmutlakdeger.bind(on_press=self.mutlakdeger)
       
       yatay2.add_widget(buton1)
       yatay2.add_widget(buton2)
       yatay2.add_widget(buton3)
       yatay2.add_widget(butontoplama)
       yatay2.add_widget(butonmutlakdeger)
       
       yatay3=BoxLayout(orientation="horizontal",size_hint=(1,0.10))
       
       buton4=Button(text="4",font_size="20sp")
       buton4.bind(on_press=self.Dort)
       
       buton5=Button(text="5",font_size="20sp")
       buton5.bind(on_press=self.Bes)
       
       buton6=Button(text="6",font_size="20sp")
       buton6.bind(on_press=self.Alti)
       
       butoncikarma=Button(text="-",font_size="30sp")
       butoncikarma.bind(on_press=self.cikarma)
       
       butonpi=Button(text="π",font_size="20sp")
       butonpi.bind(on_press=self.pi)
       
       
       yatay3.add_widget(buton4)
       yatay3.add_widget(buton5)
       yatay3.add_widget(buton6)
       yatay3.add_widget(butoncikarma)
       yatay3.add_widget(butonpi)

       
       yatay4=BoxLayout(orientation="horizontal",size_hint=(1,0.10))
       
       buton7=Button(text="7",font_size="20sp")
       buton7.bind(on_press=self.Yedi)
       
       buton8=Button(text="8",font_size="20sp")
       buton8.bind(on_press=self.Sekiz)
       
       buton9=Button(text="9",font_size="20sp")
       buton9.bind(on_press=self.Dokuz)
       
       butoncarpma=Button(text="x",font_size="20sp")
       butoncarpma.bind(on_press=self.carpma)
         
       butonkok=Button(text="√",font_size="20sp")
       butonkok.bind(on_press=self.kok)
       
       
       yatay4.add_widget(buton7)
       yatay4.add_widget(buton8)
       yatay4.add_widget(buton9)
       yatay4.add_widget(butoncarpma)
       yatay4.add_widget(butonkok)
       
       yatay5=BoxLayout(orientation="horizontal",size_hint=(1,0.10))
       
       butonvirgul=Button(text=",",font_size="27sp")
       butonvirgul.bind(on_press=self.virgul)
       
       buton0=Button(text="0",font_size="20sp")
       buton0.bind(on_press=self.Sifir)
       
       butonesittir=Button(text="=",font_size="20sp")
       butonesittir.bind(on_press=self.esittir)
       
       butonyuzde=Button(text="%",font_size="20sp")
       butonyuzde.bind(on_press=self.yuzde)
       
       
       butonbolme=Button(text="÷",font_size="20sp")
       butonbolme.bind(on_press=self.bolme)
       
       
       yatay5.add_widget(butonvirgul)
       yatay5.add_widget(buton0)
       yatay5.add_widget(butonesittir)
       yatay5.add_widget(butonbolme)
       yatay5.add_widget(butonyuzde)
       
       

      
       
       ekran.add_widget(self.etiket)
       ekran.add_widget(yatay1)
       ekran.add_widget(yatay2)
       ekran.add_widget(yatay3)
       ekran.add_widget(yatay4)
       ekran.add_widget(yatay5)
       
       ekran2=FloatLayout()
       
       self.sag_ust_buton = Button(text="Geçmiş",  font_size="20sp",size_hint=(0.18, 0.07),pos_hint={"right": 0.99, "top": 0.99},background_color=(0.05,0.05,0.05,1),background_normal="")
       
       self.sag_ust_buton.bind(on_press=self.ustbuton)
       
       self.sol_ust_buton = Button(text="Ayarlar", font_size="20sp", size_hint=(0.18, 0.07), pos_hint={"left": 0.99, "top": 0.99}, background_normal="",background_color=(0.05,0.05,0.05,1))
       
       self.sol_ust_buton.bind(on_press=self.solbuton)
       
       ekran2.add_widget(ekran)
       ekran2.add_widget(self.sag_ust_buton)
       ekran2.add_widget(self.sol_ust_buton)
       self.add_widget(ekran2)
       
       
         
   def ara_hesapla(self):
        try:
             suanki = float(self.etiket.text)
             
        except ValueError:
              return False
              
        if self.islem == "+" and not self.ikinci_sayi:
            self.ilk_sayi = float(self.ilk_sayi) + suanki
        elif self.islem == "-" and not self.ikinci_sayi:
            self.ilk_sayi = float(self.ilk_sayi) - suanki
        elif self.islem == "*" and not self.ikinci_sayi:
            self.ilk_sayi = float(self.ilk_sayi) * suanki
        elif self.islem == "%" and not self.ikinci_sayi:
            self.ilk_sayi = float(self.ilk_sayi) * (suanki / 100)
                
        elif self.islem == "/" and not self.ikinci_sayi:
            if suanki == 0:
                self.etiket.text = "Hata"
                self.ilk_sayi = 0
                self.islem = ""
                self.ikinci_sayi = True
                return False
            self.ilk_sayi = float(self.ilk_sayi) / suanki
            
        elif self.islem=="**" and not self.ikinci_sayi:
            try:
                self.ilk_sayi = float(self.ilk_sayi) ** suanki
            except (OverflowError,ZeroDivisionError):
                self.etiket.text = "Get qarnivi qasi ala"
                self.ilk_sayi = 0
                self.islem = ""
                self.ikinci_sayi = True
                return False
        else:
            self.ilk_sayi = suanki

        self.etiket.text = str(self.ilk_sayi)
        return True
        
            
   def kapat(dt,gecen_sure):
    app = App.get_running_app()
    if app:
        app.stop()
    sys.exit()
    
   def tik_cal(self):
     app = App.get_running_app()
     if app.arka_plan_renk == (1, 1, 1, 1):
         self.etiket.color = (0.05, 0.05, 0.05, 1)
     else:
         self.etiket.color = (1, 1, 1, 1)
         
     if getattr(app, "ses_acik", False) and getattr(app, "tik_sesi", None):
        app.tik_sesi.stop()
        app.tik_sesi.play()
        
   def on_pre_enter(self, *args):
        app = App.get_running_app()
        if app and hasattr(app, "arka_plan_renk"):
            self.sol_ust_buton.background_color = app.arka_plan_renk
            self.sag_ust_buton.background_color = app.arka_plan_renk
               
        
    
   def ustbuton(self, buton):
        self.tik_cal()
        if not self.gecmis:
            self.etiket.text = "Geçmiş boş"
        else:
            son_islemler = self.gecmis[-2:]
            self.etiket.text = "\n\n".join(str(x) for x in son_islemler)
            self.etiket.color=(0.75,0.75,0.75,1)
        self.ikinci_sayi = True
        
   def solbuton(self,buton):
        self.tik_cal()
        self.manager.current="ayarlar"
       

       
   def Bir(self,buton):
        self.tik_cal()
        if self.ikinci_sayi:
            self.etiket.text = "1"
            self.ikinci_sayi = False
        elif self.etiket.text == "0":
            self.etiket.text = "1"
        else:
            self.etiket.text += "1"
            
         
   def İki(self,buton):
        self.tik_cal()
        if self.ikinci_sayi:
            self.etiket.text = "2"
            self.ikinci_sayi = False
        elif self.etiket.text == "0":
            self.etiket.text = "2"
        else:
            self.etiket.text += "2"
            
    
   def Uc(self,buton):
        self.tik_cal()
        if self.ikinci_sayi:
            self.etiket.text = "3"
            self.ikinci_sayi = False
        elif self.etiket.text == "0":
            self.etiket.text = "3"
        else:
            self.etiket.text += "3"
            
     
   def Dort(self,buton):
        self.tik_cal()
        if self.ikinci_sayi:
            self.etiket.text = "4"
            self.ikinci_sayi = False
        elif self.etiket.text == "0":
            self.etiket.text = "4"
        else:
            self.etiket.text += "4"
            
     
           
   def Bes(self,buton):
        self.tik_cal()
        if self.ikinci_sayi:
            self.etiket.text = "5"
            self.ikinci_sayi = False
        elif self.etiket.text == "0":
            self.etiket.text = "5"
        else:
            self.etiket.text += "5"
            
           
   def Alti(self,buton):
        self.tik_cal()
        if self.ikinci_sayi:
            self.etiket.text = "6"
            self.ikinci_sayi = False
        elif self.etiket.text == "0":
            self.etiket.text = "6"
        else:
            self.etiket.text += "6"
            
           
   def Yedi(self,buton):
        self.tik_cal()
        if self.ikinci_sayi:
            self.etiket.text = "7"
            self.ikinci_sayi = False
        elif self.etiket.text == "0":
            self.etiket.text = "7"
        else:
            self.etiket.text += "7"
            
           
   def Sekiz(self,buton):
        self.tik_cal()
        if self.ikinci_sayi:
            self.etiket.text = "8"
            self.ikinci_sayi = False
        elif self.etiket.text == "0":
            self.etiket.text = "8"
        else:
            self.etiket.text += "8"
            
          
   def Dokuz(self,buton):
        self.tik_cal()
        if self.ikinci_sayi:
            self.etiket.text = "9"
            self.ikinci_sayi = False
        elif self.etiket.text == "0":
            self.etiket.text = "9"
        else:
            self.etiket.text += "9"
            
   def Sifir(self, buton):
        self.tik_cal()
        if self.ikinci_sayi:
            self.etiket.text = "0"
            self.ikinci_sayi = False
        elif self.etiket.text != "0":
            self.etiket.text += "0"
            
   def toplama(self, buton):
        self.tik_cal()
        if self.ara_hesapla():
            self.islem = "+"
            self.ikinci_sayi = True

   def cikarma(self, buton):
        self.tik_cal()
        if self.ara_hesapla():
            self.islem = "-"
            self.ikinci_sayi = True

   def carpma(self, buton):
        self.tik_cal()
        if self.ara_hesapla():
            self.islem = "*"
            self.ikinci_sayi = True

   def bolme(self, buton):
        self.tik_cal()
        if self.ara_hesapla():
            self.islem = "/"
            self.ikinci_sayi = True
            
   def us(self,buton):
       self.tik_cal()
       if self.ara_hesapla():
           self.islem="**"
           self.ikinci_sayi=True
           
   def pi(self,buton):
       self.tik_cal()
       self.etiket.text=str(math.pi)
       self.ikinci_sayi=True    
           
   def kok(self, buton):
        self.tik_cal()
        try:
            sayi = float(self.etiket.text)
        except ValueError:
            self.etiket.text = "0"
            self.ilk_sayi = 0
            self.islem = ""
            self.ikinci_sayi = False
            return

        if sayi < 0:
            self.etiket.text = "Hata"
            self.ilk_sayi = 0
            self.islem = ""
            self.ikinci_sayi = True
            return

        sonuc = sayi ** 0.5
        self.etiket.text = str(sonuc)
        self.gecmis.append(f"√{sayi}={sonuc}")
        self.ikinci_sayi = True
         
        
   def yuzde(self, buton):
        self.tik_cal()
        if self.ara_hesapla():
            self.islem = "%"
            self.ikinci_sayi = True
                   
   def mutlakdeger(self,buton):
        self.tik_cal()
        try:
            sayi = float(self.etiket.text)
        except ValueError:
            return
        sonuc = abs(sayi)
        self.etiket.text = str(sonuc)
        self.gecmis.append(f"|{sayi}|={sonuc}")
        self.ikinci_sayi = True

            
   def degisim(self, buton):
        self.tik_cal()
        if self.etiket.text in ("0", "Hata"):
            return
        if self.etiket.text.startswith("-"):
            self.etiket.text = self.etiket.text[1:]
        else:
            self.etiket.text = "-" + self.etiket.text

   
   def faktoriyel(self, buton):
        self.tik_cal()
        if self.etiket.text == "Hata":
            return
        try:
            sayi = float(self.etiket.text)
            if sayi < 0 or not sayi.is_integer():
                self.etiket.text = "Hata"
                self.ilk_sayi = 0
                self.islem = ""
                self.ikinci_sayi = True
                return
            elif sayi>1500:
                self.etiket.font_size="Getsin Dedön Hesaplasin Onu"
                self.ikinci_sayi=True
                return      

            sonuc = math.factorial(int(sayi))
            if sonuc>=100**50:
                self.etiket.font_size="5sp"    
            else:
                self.etiket.font_size="20sp"   
                 
            self.etiket.text =str(sonuc)
            self.gecmis.append(f"{int(sayi)}!={sonuc}")
            self.ilk_sayi = sonuc
            self.ikinci_sayi = True
            
        except ValueError:
            self.etiket.font_size="20sp"
            self.etiket.text = "Getsin Dedön hesaplasin onu"
            self.ilk_sayi = 0
            self.islem = ""
            self.ikinci_sayi = True
        
   def geri(self, buton):
        self.tik_cal()
        if self.ikinci_sayi:
            return
        if len(self.etiket.text) <= 1:
            self.etiket.text = "0"
        else:
            yeni_metin = self.etiket.text[:-1]
            self.etiket.text = "0" if yeni_metin == "-"     else yeni_metin
            
   def virgul(self,buton):
        self.tik_cal()
        if self.ikinci_sayi:
            self.etiket.text="0."                            
            self.ikinci_sayi=False  
        elif "." not in self.etiket.text:
            self.etiket.text+="."                      
       
   def silme(self,buton):
       self.tik_cal()
       self.etiket.font_size="20sp"
       self.etiket.text="0"
       self.ilk_sayi= 0
       self.islem=" "
       self.ikinci_sayi=False
       
   def esittir(self, buton):
        self.tik_cal()
        if self.islem in ("", " "):
            return
        try:
            ilk = float(self.ilk_sayi)
            ikinci = float(self.etiket.text)
        except (ValueError,OverflowError):
            return

        islem = self.islem

        if islem == "+":
            sonuc = ilk + ikinci
        elif islem == "-":
            sonuc = ilk - ikinci
        elif islem == "*":
            sonuc = ilk * ikinci
        elif islem == "%":
            sonuc = ilk * (ikinci / 100)
 
        elif islem == "/":
            if ikinci == 0:
                self.etiket.text = "Hata"
                self.ilk_sayi = 0
                self.islem = ""
                self.ikinci_sayi = True
                return
            sonuc = ilk / ikinci
  
        elif islem == "**":
            try:
                sonuc = ilk ** ikinci
            except OverflowError:
                self.etiket.text = "Dur hoppan ala"
                self.ilk_sayi = 0
                self.islem = ""
                self.ikinci_sayi = True
                return      
        else:
            return

        self.gecmis.append(f"{ilk}{islem}{ikinci}={sonuc}")
        self.ilk_sayi = sonuc
        self.islem = ""
        self.ikinci_sayi = True

        if len(self.gecmis) == 5:
            self.etiket.text = "Bezdirdine uje"
        elif sonuc == 1 and islem != "%":
            self.etiket.text = "Cavab 1 dide xiyar bunuda bilmirsen?"
        else:
            self.etiket.text = str(sonuc)
              
class AyarlarEkrani(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        pencere = BoxLayout(orientation="vertical", padding=20, spacing=15)
        
        yazi = Label(text="Ayarlar", font_size="26sp", size_hint=(1, 0.15))
        pencere.add_widget(yazi)
        
        muzik = Button(text="Music: Off", size_hint=(1, 0.15))
        muzik.bind(on_press=self.music)
        pencere.add_widget(muzik)
        
        dokunma_sesi = Button(text="SFX: On", size_hint=(1, 0.15))
        dokunma_sesi.bind(on_press=self.sfx)
        pencere.add_widget(dokunma_sesi)
        
        cikis = Button(text="Exit", size_hint=(1, 0.15))
        cikis.bind(on_press=self.exit)
        pencere.add_widget(cikis)
        
        renk = BoxLayout(orientation="horizontal", spacing=10, size_hint=(1, 0.15))
        
        siyah_buton = Button(text="Siyah")
        siyah_buton.bind(on_press=lambda b: self.renk_sec((0.05, 0.05, 0.05, 1)))
        
        siyah_buton.bind(on_press=lambda b: setattr(self.manager.get_screen("hesap").etiket, "color", (1,1,1,1)))
        
        siyah_buton.bind(on_press=lambda b: setattr(yazi,"color",(1,1,1,1)))
        
        siyah_buton.bind(on_press=lambda b: setattr(self.manager.get_screen("hesap").sag_ust_buton,"color",(1,1,1,1)))
        
        siyah_buton.bind(on_press=lambda b: setattr(self.manager.get_screen("hesap").sol_ust_buton,"color",(1,1,1,1)))
        

        gri_buton=Button(text="Gri")
        gri_buton.bind(on_press=lambda b: self.renk_sec((0.22, 0.22, 0.22, 1)))
        
        gri_buton.bind(on_press=lambda b: setattr(self.manager.get_screen("hesap").etiket, "color", (1,1,1,1)))
        
        gri_buton.bind(on_press=lambda b: setattr(yazi,"color",(1,1,1,1)))
        
        gri_buton.bind(on_press=lambda b: setattr(self.manager.get_screen("hesap").sag_ust_buton,"color",(1,1,1,1)))
        
        gri_buton.bind(on_press=lambda b: setattr(self.manager.get_screen("hesap").sol_ust_buton,"color",(1,1,1,1)))
        

        beyaz_buton = Button(text="Beyaz")
        beyaz_buton.bind(on_press=lambda b: self.renk_sec((1, 1, 1, 1)))
        beyaz_buton.bind(on_press=lambda b: setattr(self.manager.get_screen("hesap").etiket, "color", (0.05, 0.05, 0.05, 1)))
        
        beyaz_buton.bind(on_press=lambda b: setattr(yazi,"color",(0.05,0.05,0.05,1)))
        
        beyaz_buton.bind(on_press=lambda b: setattr(self.manager.get_screen("hesap").sag_ust_buton,"color",(0.05,0.05,0.05,1)))
        
        beyaz_buton.bind(on_press=lambda b: setattr(self.manager.get_screen("hesap").sol_ust_buton,"color",(0.05,0.05,0.05,1)))
        
          
        kucuk_ekran=BoxLayout(orientation="vertical",spacing=10,padding=10)
        kucuk_ekran.add_widget(beyaz_buton)
        kucuk_ekran.add_widget(siyah_buton)
        kucuk_ekran.add_widget(gri_buton)
        pencere3 = Popup(title="Background Color", content=kucuk_ekran, size_hint=(0.8, 0.5))

        beyaz_buton.bind(on_press=pencere3.dismiss)
        siyah_buton.bind(on_press=pencere3.dismiss)
        gri_buton.bind(on_press=pencere3.dismiss)

        renk_buton = Button(text="Background Color", size_hint=(1, 0.15))
        renk_buton.bind(on_press=pencere3.open)

        pencere.add_widget(renk_buton)
        self.add_widget(pencere)

    def renk_sec(self, rgba):
        app = App.get_running_app()
        app.arka_plan_renk = rgba
        Window.clearcolor = rgba
        
        
        if self.manager and self.manager.has_screen("hesap"):
            hesap_ekrani = self.manager.get_screen("hesap")
            hesap_ekrani.sol_ust_buton.background_color = rgba
            hesap_ekrani.sag_ust_buton.background_color = rgba

    def exit(self, buton):
        self.manager.current = "hesap"

    def music(self, buton):
        app = App.get_running_app()
        app.muzik_acik = not app.muzik_acik
        buton.text = "Music: On" if app.muzik_acik else "Music: Off"

        if app.muzik:
            if app.muzik_acik:
                app.muzik.loop = True
                app.muzik.play()
            else:
                app.muzik.stop()

    def sfx(self, buton):
        app = App.get_running_app()
        app.ses_acik = not app.ses_acik
        buton.text = "SFX: On" if app.ses_acik else "SFX: Off"

                

class HesapMakinesiApp(App):
    ses_acik=True
    muzik_acik=False
    arka_plan_renk = (0.05, 0.05, 0.05, 1)
    
    def build(self):
        Window.clearcolor=self.arka_plan_renk
        self.tik_sesi=SoundLoader.load("ding.mp3" )
        self.muzik=SoundLoader.load("arkaplan.mp3")
        
        sm = ScreenManager()
        sm.add_widget(HesapEkrani(name="hesap"))
        sm.add_widget(AyarlarEkrani(name="ayarlar"))
        return sm
        
HesapMakinesiApp().run()            
