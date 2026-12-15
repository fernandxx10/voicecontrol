# -*- coding: utf-8 -*-
import speech_recognition as sr
import keyboard as kb
from google import generativeai as genai
import subprocess
import webbrowser
import sys

# verificador de chave da API
genai.configure(api_key="AIzaSyAhifD6gwTUy_t6vd0wjaZnBhoNyVkZIMA", transport='rest')       
# indicador de versao da Gemini AI
model = genai.GenerativeModel("gemini-2.0-flash-exp")

#abre app do pc pelo link do shell:AppsFolder
def abrir_aplicativo(nome):
    try:
        subprocess.Popen(["explorer.exe", f"shell:appsFolder\\{nome}"])
    except Exception as e:
        print(f"Erro ao abrir o aplicativo: {e}")
        

def multiploscomandos(comandos):

    if comandos[0:2] == "?g":
        url1 = f"https://www.google.com/search?q={comandos[2:]}"
        webbrowser.open(url1)
        
    if comandos[0:2] == "?y":
        url2 = f"https://www.youtube.com/results?search_query={comandos[2:]}"
        webbrowser.open(url2)

    else: 
        for i in range(0, len(comandos), 2):
            comando = comandos[i:i+2]
            match comando:
                case "NA":
                    print("NÂO TEM NADA DISSO")
                case "00":
                    sys.exit(0) 
                case "s0":
                    abrir_aplicativo("SpotifyAB.SpotifyMusic_zpdnekdrzrea0!Spotify")
                case "d0":
                    abrir_aplicativo("com.squirrel.Discord.Discord")
                case "r0":
                    abrir_aplicativo("steam://rungameid/2050650")
                case "v0":
                    abrir_aplicativo("poncle.VampireSurvivors_9pv5cyp4vwdsr!Game")
                case "w0":
                    abrir_aplicativo("5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App")
                case "x0":
                    abrir_aplicativo("Microsoft.GamingApp_8wekyb3d8bbwe!Microsoft.Xbox.App")
                case "o0":
                    abrir_aplicativo("Team17DigitalLimited.Overcooked2Win10_j5x4vj4y67jhc!App")
                case "g0":
                    abrir_aplicativo("steam://rungameid/3240220")
                case "c0":
                    abrir_aplicativo("Chrome")

try:
    
    while True:

        kb.wait('-')
    
        # obtain audio from the microphone
        r = sr.Recognizer()
        with sr.Microphone(device_index=1) as source:
            audio = r.listen(source)
        ordem = r.recognize_whisper(audio, language="portuguese")

        try:
            with open("commandlist.txt","+a") as file:
                file.write("\n" + ordem)
            with open("instructions.txt","r") as file:
                instructions = file.read()
            # gera a resposta com base no texto recebido
            response = model.generate_content(contents=[instructions,ordem])
            answer = response.text
            func = answer.strip()
            strfunc = f"{func}"
            with open("functioncalled.txt","+a") as file:
                file.write(answer)       
            multiploscomandos(strfunc)
                         
        except sr.UnknownValueError:
            print("FALA PORTUGUES ALIENIGENA FILHA DA PUTA")
        except sr.RequestError as e:
            print(f"Problema de request com o Whisper; {e}")
    
except KeyboardInterrupt:
    pass